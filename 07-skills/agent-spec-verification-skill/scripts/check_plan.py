"""Compare feature, unit graph, verification rows and expected evidence."""

from graphlib import CycleError, TopologicalSorter
import json
from pathlib import Path
import re
import sys

# Only use the reviewed sibling skill, never Python modules from the case folder.
sys.dont_write_bytecode = True
skills = Path(__file__).resolve().parent.parent.parent
shared = skills / "feature-spec-verification-skill" / "scripts"
helper = shared / "check_feature.py"
if not helper.is_file() or any(p.is_symlink() for p in (shared.parent, shared, helper)):
    error = "Required sibling check_feature.py is missing or linked. Use manual review."
    if "--json" in sys.argv:
        print(json.dumps(dict(scope="Structure only.", status="error", exit_code=2,
                              counts={}, findings=[error])))
    else:
        print(error, file=sys.stderr)
    sys.exit(2)
sys.path.insert(0, str(shared))
from check_feature import CHECK, CHECKS, RULE, UNIT, Review, cli, placeholder, read_file

GRAPH = "ID|Lead or stream|Delivery target|Depends on"
TRACE = "Rule|Business cases|Technical cases|Units carrying rule"
EVIDENCE = "Check / rule|Unit focus|Required proof and observer"
INLINE = ("Unit and owner|Depends on and inputs|Rules, permitted paths and procedure|"
          "Deliverable and invariant|Checks and evidence destination")
EXITS = "Unit|Exit criterion|Stop condition|Checkpoint and restart check"
EXECUTION = "Check IDs|Suite and selector or specified addition|Environment and owner|Expected selection and assertions"
WORK = "Work-Units.md"
AGENT = "Agent-Spec.md"


class Plan(Review):
    def __init__(self):
        super().__init__()
        self.graph = {}
        self.proof = {}
        self.unit_rules = {}

    def add_unit(self, uid, deps, location):
        if not re.fullmatch(UNIT, uid):
            self.issue(location + ": invalid unit ID")
            return False
        if uid in self.graph:
            self.issue(f"{location}: duplicate {uid}")
        self.graph[uid] = (set() if deps == "Entry" else
                           self.identifiers(deps, UNIT, f"{location} {uid} dependencies"))
        return True

    def read_units(self, lines):
        index = {}
        for n, (uid, owner, target, deps) in self.table(lines, GRAPH, WORK):
            if self.add_unit(uid, deps, f"{WORK}:{n}"):
                index[uid] = owner, target
        headings = [i for i, (_, line) in enumerate(lines) if line.startswith("### ")]
        for start, stop in zip(headings, headings[1:] + [len(lines)]):
            number, heading = lines[start]
            if not heading.startswith("### WU-"):
                continue
            uid, _, title = heading[4:].partition(" · ")
            if uid not in index:
                self.issue(f"{WORK}:{number}: unknown or malformed unit heading")
                continue
            if uid in self.proof:
                self.issue(f"{WORK}:{number}: duplicate {uid} detail")
            owner, target = index[uid]
            if title != target:
                self.issue(f"{WORK}: {uid} target differs from index")

            def field(label):
                prefix = f"**{label}** · "
                values = [s[len(prefix):] for _, s in lines[start+1:stop] if s.startswith(prefix)]
                if len(values) != 1 or placeholder(values[0]):
                    self.issue(f"{WORK}: {uid} missing or duplicate {label}")
                    return ""
                return values[0]

            record = field("Owner and prerequisites")
            for label in ("Input and boundary", "Work and exit", "Stop and checkpoint"):
                field(label)
            prefix = owner + ". "
            dependencies, sep, rules = record.removeprefix(prefix).partition(". Rules ")
            if not record.startswith(prefix) or not sep:
                self.issue(f"{WORK}: {uid} owner or prerequisites differ from index")
            actual = (set() if dependencies == "Entry" else
                      self.identifiers(dependencies, UNIT, uid + " prerequisites"))
            self.compare(actual, self.graph[uid], uid + " prerequisites")
            self.unit_rules[uid] = self.identifiers(rules.removesuffix("."), RULE, uid + " rules")
            proof = field("Proof").split(".", 1)[0]
            self.proof[uid] = self.identifiers(proof, CHECK, uid + " proof")
        self.compare(self.proof, self.graph, WORK + " details")

    def validate_graph(self, checks, rules):
        self.counts["units"] = len(self.graph)
        earlier = set()
        for uid, dependencies in self.graph.items():
            for prev in sorted(dependencies - earlier):
                reason = "unknown" if prev not in self.graph else "out-of-order or self"
                self.issue(f"{uid}: {reason} dependency {prev}")
            earlier.add(uid)
        try:
            TopologicalSorter(self.graph).prepare()
        except CycleError as error:
            self.issue("Dependency cycle: " + " -> ".join(error.args[1][:20]))
        covered = set()
        for uid, keys in self.proof.items():
            covered.update(keys)
            assigned = self.unit_rules[uid]
            for rule in sorted(assigned - rules):
                self.issue(f"{uid}: undefined {rule}")
            for key in sorted(keys):
                if key not in checks:
                    self.issue(f"{uid}: undefined {key}")
                elif not checks[key][0] <= assigned:
                    self.issue(f"{uid}: rule coverage missing for {key}")
        self.compare(covered, checks, "Work unit proof coverage")

    def validate_trace(self, agent, rules, business, technical):
        seen = set()
        for n, (rid, bv, tv, units) in self.table(agent, TRACE, AGENT):
            if rid not in rules:
                self.issue(f"{AGENT}:{n}: undeclared rule")
                continue
            if rid in seen:
                self.issue(f"{AGENT}:{n}: duplicate {rid}")
            seen.add(rid)
            loc = f"{AGENT}:{n} {rid}"
            for text, collection in ((bv, business), (tv, technical)):
                expected = {k for k, row in collection.items() if rid in row[0]}
                self.compare(self.identifiers(text, CHECK, loc), expected, loc)
            expected = {u for u, ids in self.unit_rules.items() if rid in ids}
            self.compare(self.identifiers(units, UNIT, loc), expected, loc)
        self.compare(seen, rules, AGENT + " rule matrix")

    def validate_evidence(self, lines, rules, checks):
        label = "Expected-Evidence.md"
        mapped = self.checks(self.table(lines, EVIDENCE, label), "", label, rules)
        self.compare(mapped, checks, label)
        for key in sorted(mapped.keys() & checks.keys()):
            rule_ids, units, proof = mapped[key]
            loc = f"{label} {key}"
            if rule_ids != checks[key][0] or proof != checks[key][-1]:
                self.issue(f"{loc}: rule or proof differs from check")
            expected = {uid for uid, ids in self.proof.items() if key in ids}
            self.compare(self.identifiers(units, UNIT, loc), expected, loc)

    def inline_units(self, lines, checks):
        for n, row in self.table(lines, INLINE, AGENT):
            loc = f"{AGENT}:{n}"
            groups = [value.partition(" · ") for value in (row[0], row[1], row[2], row[4])]
            if any(not sep or placeholder(rest) for _, sep, rest in groups):
                self.issue(loc + ": each ID column needs a middle dot and filled details")
            uid, deps, rules, proof = (group[0] for group in groups)
            if self.add_unit(uid, deps, loc):
                self.unit_rules[uid] = self.identifiers(rules, RULE, loc)
                self.proof[uid] = self.identifiers(proof, CHECK, loc)
        exits = set()
        for n, row in self.table(lines, EXITS, AGENT):
            if row[0] not in self.graph or row[0] in exits:
                self.issue(f"{AGENT}:{n}: duplicate or unknown exit")
            else:
                exits.add(row[0])
        self.compare(exits, self.graph, "Unit exits")
        selected = set()
        for n, row in self.table(lines, EXECUTION, AGENT):
            selected.update(self.identifiers(row[0], CHECK, f"{AGENT}:{n}"))
        self.compare(selected, checks, "Execution table")

    def run(self, args):
        folder = args.source
        source = folder / "Feature-Spec.md" if args.inline else folder
        rules, business = self.feature(source, args.inline)
        if args.inline:
            agent = read_file(folder / AGENT, AGENT)
            inherited = self.checks(self.table(agent, CHECKS, AGENT, 0), "BV", AGENT, rules)
            self.compare(inherited, business, "Inherited BV")
            for key in sorted(inherited.keys() & business.keys()):
                if inherited[key] != business[key]:
                    self.issue(f"{AGENT}: {key} differs from feature contract")
            technical = self.checks(self.table(agent, CHECKS, AGENT, 1), "TV", AGENT, rules)
            self.inline_units(agent, business | technical)
        else:
            name = "Technical-Checks.md"
            rows = self.table(self.document(folder, name), CHECKS, name)
            technical = self.checks(rows, "TV", name, rules)
            self.read_units(self.document(folder, WORK))
            self.validate_trace(self.document(folder, AGENT), rules, business, technical)
            self.validate_evidence(self.document(folder, "Expected-Evidence.md"),
                                   rules, business | technical)
        self.counts["technical_checks"] = len(technical)
        self.validate_graph(business | technical, rules)


if __name__ == "__main__":
    plan = Plan()
    sys.exit(cli(plan, __doc__, plan.run, plan=True))
