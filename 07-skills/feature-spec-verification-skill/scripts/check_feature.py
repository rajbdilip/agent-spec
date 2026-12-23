"""Read only a feature's declared rules and business verification tables."""

import argparse
import json
from pathlib import Path
import re
import sys

CHECKS = "ID / rule|Given and action|Required result|Forbidden effect|Check and evidence"
PROJECTION = "Case / rule|Situation and action|Expected outcome|Prohibited result"
SCOPE = "Structure only. Manual semantic review required."
RULE = r"R[1-9][0-9]{0,7}"
UNIT = r"WU-(?:0[1-9]|[1-9][0-9]{1,7})"
CHECK = r"[BT]V[1-9][0-9]{0,7}[a-z]?"
LIMIT = 2 * 1024 * 1024


class Unsupported(Exception):
    """A required input cannot be read or does not use the documented profile."""


def placeholder(value):
    value = value.strip()
    return not value or value.upper() in {"TBD", "TODO", "TBC", "?", "...", "…", "-", "UNASSIGNED"} or (
        value.startswith("[") and value.endswith("]") and "](" not in value
    )


def read_file(path, label):
    try:
        path = Path.cwd() / path
        if any(part.casefold() == "outputs" for part in path.parts):
            raise Unsupported(f"{label}: outputs/ is excluded")
        if any(p.is_symlink() for p in (*reversed(path.parents), path)) or not path.is_file():
            raise Unsupported(f"{label}: expected a regular, non-symlink file")
        with path.open("rb") as stream:
            data = stream.read(LIMIT + 1)
        if len(data) > LIMIT or b"\x00" in data:
            raise Unsupported(f"{label}: oversized or non-text input")
        text = data.decode("utf-8-sig")
    except (OSError, UnicodeError) as error:
        raise Unsupported(f"{label}: cannot read UTF-8 input") from error

    # Ignore fenced code. Never resolve document links or interpret example content.
    result, fence = [], None
    for number, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        marker = re.match(r"^(?:\x60{3,}|~{3,})", stripped)
        if fence:
            if stripped == fence[0] * len(stripped) and len(stripped) >= len(fence):
                fence = None
            continue
        if stripped and re.match(r" {4}| {0,3}\t", line):
            raise Unsupported(f"{label}:{number}: indented blocks unsupported")
        if marker:
            fence = marker.group()
            continue
        if "<!--" in line or "-->" in line:
            raise Unsupported(f"{label}:{number}: HTML comments unsupported")
        # Keep row-like text from silently falling out of a table after a blank line.
        if re.match(r"^\|?\s*(?:[BT]V[0-9]|WU-[0-9]|R[0-9])", stripped) and "|" in stripped:
            if not stripped.startswith("|") or not result or not result[-1][1].startswith("|"):
                raise Unsupported(f"{label}:{number}: detached or malformed row")
        result.append((number, stripped))
    if fence or not result:
        raise Unsupported(f"{label}: empty input or unfinished code fence")
    return result


def cells(line):
    return [v.strip() for v in re.split(r"(?<!\\)\|", line[1:-1])]


class Review:
    def __init__(self):
        self.findings = []
        self.counts = {}
        self.subject = None

    def issue(self, message):
        if len(self.findings) < 80:
            self.findings.append(message)
        elif len(self.findings) == 80:
            self.findings.append("More findings omitted. Correct the reported issues and rerun.")

    def document(self, folder, name):
        lines = read_file(folder / name, name)
        titles = [line[2:] for _, line in lines if line.startswith("# ")]
        title = name[:-3].replace("-", " ")
        if len(titles) != 1 or not titles[0].endswith(" · " + title):
            raise Unsupported(f"{name}: expected one case ID and document title")
        subject = titles[0].removesuffix(" · " + title)
        if placeholder(subject):
            self.issue(f"{name}: empty case ID")
        if self.subject is None:
            self.subject = subject
        elif self.subject != subject:
            self.issue(f"{name}: case ID differs from Feature-Spec.md")
        return lines

    def table(self, lines, header, label, occurrence=None):
        columns = header.split("|")
        starts = [i for i, (_, s) in enumerate(lines)
                  if s.startswith("|") and s.endswith("|") and cells(s) == columns]
        if len(starts) != (1 if occurrence is None else 2):
            raise Unsupported(f"{label}: missing or ambiguous {columns[0]} table")
        start = starts[occurrence or 0]
        rows = []
        for n, s in lines[start + 1:]:
            if not s.startswith("|"):
                break
            row = cells(s)
            if not s.endswith("|") or len(row) != len(columns):
                raise Unsupported(f"{label}:{n}: malformed table row")
            if len(rows) > 1000:
                raise Unsupported(f"{label}: table exceeds 1,000 data rows")
            rows.append((n, row))
        if not rows or not all(re.fullmatch(r":?-{3,}:?", c) for c in rows[0][1]):
            raise Unsupported(f"{label}: invalid table separator")
        if len(rows) == 1:
            self.issue(f"{label}: empty {columns[0]} table")
        for n, row in rows[1:]:
            for col, value in zip(columns, row):
                if placeholder(value):
                    self.issue(f"{label}:{n}: missing {col}")
        return rows[1:]

    def identifiers(self, text, pattern, location):
        if len(text) > 16384:
            raise Unsupported(f"{location}: oversized ID list")
        if not re.fullmatch(rf"{pattern}(?:(?:\s*,\s*|\s+){pattern})*", text):
            self.issue(f"{location}: malformed or missing ID list")
            return set()
        values = re.findall(pattern, text)
        if len(set(values)) != len(values):
            self.issue(f"{location}: duplicate ID in list")
        return set(values)

    def compare(self, actual, expected, label):
        for key in sorted(set(expected) - set(actual)):
            self.issue(f"{label}: missing {key}")
        for key in sorted(set(actual) - set(expected)):
            self.issue(f"{label}: unexpected {key}")

    def checks(self, rows, prefix, label, rules):
        result = {}
        for number, row in rows:
            key, _, raw = row[0].partition("/")
            key = key.strip()
            if not re.fullmatch(CHECK, key) or not key.startswith(prefix):
                self.issue(f"{label}:{number}: invalid check ID")
                continue
            if key in result:
                self.issue(f"{label}:{number}: duplicate {key}")
            refs = self.identifiers(raw.strip(), RULE, f"{label}:{number} {key}")
            for unknown in sorted(refs - rules):
                self.issue(f"{label}:{number}: {key} cites undefined {unknown}")
            result[key] = (refs, *row[1:])
        covered = {r for values in result.values() for r in values[0]}
        self.compare(covered, rules, label + " rule coverage")
        return result

    def feature(self, source, inline):
        name = "Feature-Spec.md"
        lines = read_file(source, name) if inline else self.document(source, name)
        rules = set()
        for n, line in lines:
            if not re.match(r"^(?:- )?\*\*R[0-9]", line):
                continue
            m = re.fullmatch(rf"(?:- )?\*\*({RULE})(?: · .+?)?\*\*\s*(.*)", line)
            if not m:
                self.issue(f"{name}:{n}: malformed rule")
                continue
            key, body = m.groups()
            if key in rules or placeholder(body):
                self.issue(f"{name}:{n}: duplicate or empty {key}")
            rules.add(key)
            if len(rules) > 1000:
                raise Unsupported(f"{name}: more than 1,000 rules")
        if not rules:
            raise Unsupported(f"{name}: no supported rule declarations")
        if inline:
            business = self.checks(self.table(lines, CHECKS, name), "BV", name, rules)
        else:
            summary = self.checks(self.table(lines, PROJECTION, name), "BV", name, rules)
            label = "Business-Checks.md"
            details = self.table(self.document(source, label), CHECKS, label)
            business = self.checks(details, "BV", label, rules)
            self.compare(business, summary, label)
            for key in sorted(summary.keys() & business.keys()):
                if business[key][:4] != summary[key]:
                    self.issue(f"{label}: {key} differs from the feature table")
        self.counts.update(rules=len(rules), business_checks=len(business))
        return rules, business


class Parser(argparse.ArgumentParser):
    def error(self, message):
        if "--json" in sys.argv:
            print(json.dumps(dict(scope=SCOPE, status="error", exit_code=2,
                                  counts={}, findings=["Invalid arguments. See --help."])))
            self.exit(2)
        super().error("invalid arguments, see --help")


def cli(review, description, execute, plan=False):
    parser = Parser(description=description, allow_abbrev=False)
    parser.add_argument("source", type=Path, help="Case folder" if plan else
                        "Case folder or a filled inline Feature Spec file")
    if plan:
        parser.add_argument("--inline", action="store_true",
                            help="Use the two filled inline forms in the folder")
    parser.add_argument("--json", action="store_true", help="Print a JSON report")
    args = parser.parse_args()
    try:
        if args.source.is_symlink() or (plan and not args.source.is_dir()):
            raise Unsupported("Expected the documented input, not a symlink")
        execute(args)
        code = 1 if review.findings else 0
    except Unsupported as error:
        review.issue(str(error))
        code = 2
    except OSError:
        review.issue("Unable to inspect input path.")
        code = 2
    status = ("ok", "findings", "error")[code]
    if args.json:
        print(json.dumps(dict(scope=SCOPE, status=status, exit_code=code,
                              counts=review.counts, findings=review.findings)))
    else:
        print(SCOPE, status.upper(), " ".join(f"{k}={v}" for k, v in review.counts.items()))
        for message in review.findings:
            print("-", message)
    return code


if __name__ == "__main__":
    review = Review()
    sys.exit(cli(review, __doc__, lambda a: review.feature(a.source, not a.source.is_dir())))
