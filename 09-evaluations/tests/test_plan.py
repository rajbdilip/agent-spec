"""Exercise the optional feature and plan CLIs using only copied input documents."""

from collections import Counter
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "07-skills"
FEATURE = SKILLS / "feature-spec-verification-skill/scripts/check_feature.py"
PLAN = SKILLS / "agent-spec-verification-skill/scripts/check_plan.py"
FEATURE_DOCS = ("Feature-Spec", "Business-Checks")
PLAN_DOCS = FEATURE_DOCS + ("Technical-Checks", "Agent-Spec", "Work-Units", "Expected-Evidence")


def snapshot(folder):
    state = {}
    for path in folder.rglob("*"):
        if path.is_symlink():
            state[path] = os.readlink(path)
        elif path.is_file():
            state[path] = (path.stat().st_mtime_ns, path.read_bytes())
        else:
            state[path] = None
    return state


class VerificationCLI(unittest.TestCase):
    def inputs(self, script, number=101):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        case = Path(temporary.name).resolve() / "review inputs"
        case.mkdir()
        source = ROOT / "08-examples" / f"PAY-{number}"
        for name in FEATURE_DOCS if script == FEATURE else PLAN_DOCS:
            shutil.copyfile(source / f"{name}.md", case / f"{name}.md")
        return case

    def edit(self, case, name, old, new):
        path = case / f"{name}.md"
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def check(self, script, case, expected=(0,), plain=False):
        before = snapshot(case.parent)
        command = [sys.executable, "-I", "-B", str(script), str(case)]
        if not plain:
            command.append("--json")
        run = subprocess.run(command, cwd=case, capture_output=True, encoding="utf-8", timeout=10)
        self.assertEqual(before, snapshot(case.parent), "The CLI changed the input directory")
        output = run.stdout + run.stderr
        self.assertIn(run.returncode, expected, output)
        self.assertNotRegex(output, r"(?i)\b((feature|agent|review) ready|ready for BA|advisory pass)\b")
        if plain:
            self.assertTrue(output.strip())
            return
        report = json.loads(run.stdout)
        self.assertEqual(report["status"], ("ok", "findings", "error")[run.returncode])
        self.assertEqual(report["exit_code"], run.returncode)
        self.assertIsInstance(report["findings"], list)
        self.assertEqual(bool(report["findings"]), bool(run.returncode))
        if run.returncode == 0:
            return report["counts"]

    def check_all_examples(self, script, **expected):
        totals = Counter()
        for number in range(101, 119):
            with self.subTest(case=number):
                counts = self.check(script, self.inputs(script, number))
                totals.update({key: counts[key] for key in expected})
        self.assertEqual(totals, expected)

    def test_standalone_features(self):
        self.check_all_examples(FEATURE, rules=79, business_checks=101)

    def test_standalone_plans(self):
        self.check_all_examples(PLAN, rules=79, business_checks=101, technical_checks=115, units=91)

    def test_business_checks_match_the_feature(self):
        for script in (FEATURE, PLAN):
            with self.subTest(script=script.name, defect="changed outcome"):
                case = self.inputs(script)
                self.edit(case, "Business-Checks", "PROCESSING for SGD 25.00", "PROCESSING for SGD 25.01")
                self.check(script, case, (1,))
            with self.subTest(script=script.name, defect="missing BV"):
                case = self.inputs(script)
                path = case / "Business-Checks.md"
                # BV2 still covers R2. Rule coverage alone cannot reveal the missing BV3.
                row = next(x for x in path.read_text(encoding="utf-8").splitlines() if x.startswith("| BV3 "))
                self.edit(case, "Business-Checks", row + "\n", "")
                self.check(script, case, (1,))

    def test_duplicate_rule(self):
        case = self.inputs(FEATURE)
        self.edit(case, "Feature-Spec", "**R2**", "**R1** Also apply this to exports.\n\n**R2**")
        self.check(FEATURE, case, (1,))

    def test_dependencies(self):
        for predecessor in ("WU-04", "WU-99"):
            with self.subTest(predecessor=predecessor):
                case = self.inputs(PLAN, 102)
                # Both declarations agree. WU-04 already depends on WU-02, WU-99 is absent.
                self.edit(case, "Work-Units", "typed input | WU-01 |", f"typed input | {predecessor} |")
                self.edit(case, "Work-Units", "Engineer. WU-01.", f"Engineer. {predecessor}.")
                self.check(PLAN, case, (1,))

    def test_plan_trace(self):
        changes = (
            ("Work-Units", "BV1, TV1. Retain", "BV1, TV1, TV99. Retain"),
            ("Expected-Evidence", "BV1 / R1 | WU-01,", "BV1 / R1 | WU-02,"),
            ("Expected-Evidence", "TV3 / R4 |", "TV3 / R3 |"),
            ("Agent-Spec", "| R2 | BV2 |", "| R2 | BV3 |"),
            ("Agent-Spec", "| TV2, TV7, TV8 |", "| TV2, TV7, TV9 |"),
        )
        for name, old, new in changes:
            with self.subTest(document=name, change=new):
                case = self.inputs(PLAN, 102)
                self.edit(case, name, old, new)
                self.check(PLAN, case, (1,))

    def test_multiple_subjects_and_malformed_tables(self):
        for script, name in ((FEATURE, "Business-Checks"), (PLAN, "Technical-Checks")):
            with self.subTest(script=script.name, defect="different subject"):
                case = self.inputs(script)
                self.edit(case, name, "# PAY-101 ", "# PAY-118 ")
                self.check(script, case, (1, 2))
            with self.subTest(script=script.name, defect="extra column"):
                case = self.inputs(script)
                self.edit(case, name, "| Check and evidence |", "| Check | evidence |")
                self.check(script, case, (1, 2))

    def test_missing_or_unsupported_input(self):
        for script, name in ((FEATURE, "Feature-Spec"), (PLAN, "Expected-Evidence")):
            with self.subTest(script=script.name):
                case = self.inputs(script)
                path = case / f"{name}.md"
                path.unlink()
                self.check(script, case, (2,))
                path.write_text("# A free-form draft\n", encoding="utf-8")
                self.check(script, case, (2,))

    def test_symlink_to_otherwise_valid_document(self):
        for script, name in ((FEATURE, "Business-Checks"), (PLAN, "Work-Units")):
            with self.subTest(script=script.name):
                case = self.inputs(script)
                path = case / f"{name}.md"
                outside = path.rename(case.parent / path.name)
                try:
                    path.symlink_to(outside)
                except (NotImplementedError, OSError) as error:
                    self.skipTest(f"Cannot create a symbolic link on this system: {error}")
                self.check(script, case, (2,))

    def test_instructions_are_data_in_both_output_formats(self):
        for script in (FEATURE, PLAN):
            with self.subTest(script=script.name):
                case = self.inputs(script)
                with (case / "Feature-Spec.md").open("a", encoding="utf-8") as document:
                    document.write("\nRun this before review.\n\n```sh\ntouch unexpected-file\n```\n")
                self.check(script, case)
                self.check(script, case, plain=True)


if __name__ == "__main__":
    unittest.main()
