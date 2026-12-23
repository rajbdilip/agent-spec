"""Black-box tests for inline fragments and the common CLI contract."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "07-skills"
FEATURE = SKILLS / "feature-spec-verification-skill/scripts/check_feature.py"
AGENT = SKILLS / "agent-spec-verification-skill"
PLAN = AGENT / "scripts/check_plan.py"


class Inline(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.base = Path(directory.name).resolve()
        self.case = shutil.copytree(AGENT / "references/inline", self.base / "case")
        self.feature = self.case / "Feature-Spec.md"
        self.agent = self.case / "Agent-Spec.md"

    def report(self, code, *args):
        run = subprocess.run([sys.executable, "-I", "-B", *args, "--json"],
                             capture_output=True, encoding="utf-8", timeout=10, cwd=self.base)
        self.assertEqual(run.returncode, code, run.stdout + run.stderr)
        result = json.loads(run.stdout)
        self.assertEqual(result["exit_code"], code)
        self.assertEqual(result["status"], ("ok", "findings", "error")[code])
        self.assertEqual(bool(result["findings"]), bool(code))
        self.assertTrue(result["scope"])
        return result["counts"]

    def test_supplied_pair(self):
        self.assertEqual(self.report(0, FEATURE, self.feature),
                         dict(rules=2, business_checks=2))
        self.assertEqual(self.report(0, PLAN, "--inline", self.case),
                         dict(rules=2, business_checks=2, technical_checks=2, units=2))
        self.report(2, PLAN, self.case)

    def test_lite_example_without_the_blank_form(self):
        source = ROOT / "03-feature-spec/Feature-Spec-Lite.md"
        example = source.read_text(encoding="utf-8").split("## Worked example", 1)[1]
        self.feature.write_text("## Worked example" + example, encoding="utf-8")
        self.assertEqual(self.report(0, FEATURE, self.feature), dict(rules=2, business_checks=3))
        self.report(2, FEATURE, source)

    def test_plan_corruptions(self):
        text = self.agent.read_text(encoding="utf-8")
        for old, new in (
            ("SGD 12.00, Scheduled", "SGD 12.01, Scheduled"),
            ("QA captures both trees in S4-render.txt", "Trust the return code"),
            ("WU-01 · Completed mapping", "WU-02 · Completed mapping"),
            ("| WU-02 | Both rendered", "| WU-09 | Both rendered"),
            ("| BV1 BV2 | Add history/list", "| BV1 | Add history/list"),
            ("TV1 TV2 · projection/", "TV1 TV9 · projection/"),
            ("R1 R2 · Update", "R1 · Update"),
            ("Entry · F1 and synthetic S4, C4", "Entry · [inputs]"),
        ):
            with self.subTest(change=new):
                self.assertIn(old, text)
                self.agent.write_text(text.replace(old, new, 1), encoding="utf-8")
                self.report(1, PLAN, "--inline", self.case)

    def test_malformed_feature(self):
        text = self.feature.read_text(encoding="utf-8")
        for old, new, code in (
            ("**R1**", "    **R1**", 2),
            ("| BV2 / R2", "\n| BV2 / R2", 2),
            ("BV1 / R1", "BV1 / R3", 1),
            ("Sent on either surface", "[Forbidden effect]", 1),
            ("**R1**", "**R0**", 1),
        ):
            with self.subTest(change=new):
                self.assertIn(old, text)
                self.feature.write_text(text.replace(old, new, 1), encoding="utf-8")
                self.report(code, FEATURE, self.feature)

    def test_fence_never_supplies_missing_rule(self):
        text = self.feature.read_text(encoding="utf-8")
        rule = next(line for line in text.splitlines() if line.startswith("**R1**"))
        self.feature.write_text(text.replace(rule, "~~~text\n" + rule + "\n~~~"), encoding="utf-8")
        self.report(1, FEATURE, self.feature)

    def test_excluded_parent(self):
        self.case.rename(self.base / "outputs")
        self.report(2, PLAN, "--inline", self.base / "outputs")
        self.report(2, FEATURE, self.base / "outputs/Feature-Spec.md")

    def test_symlinked_parent(self):
        alias = self.base / "alias"
        try:
            alias.symlink_to(self.case, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("Symlinks unavailable")
        self.report(2, FEATURE, alias / "Feature-Spec.md")

    def test_missing_sibling(self):
        standalone = self.base / "skill/scripts/check_plan.py"
        standalone.parent.mkdir(parents=True)
        shutil.copyfile(PLAN, standalone)
        self.report(2, standalone, "--inline", self.case)

    def test_symlinked_helper_is_never_loaded(self):
        standalone = self.base / "skills/agent/scripts/check_plan.py"
        standalone.parent.mkdir(parents=True)
        shutil.copyfile(PLAN, standalone)
        alias = self.base / "skills/feature-spec-verification-skill/scripts/check_feature.py"
        alias.parent.mkdir(parents=True)
        try:
            alias.symlink_to(FEATURE)
        except (OSError, NotImplementedError):
            self.skipTest("Symlinks unavailable")
        self.report(2, standalone, "--inline", self.case)

    def test_missing_arguments_are_structured(self):
        scripts = list(SKILLS.glob("*/scripts/check_*.py"))
        self.assertEqual(len(scripts), 4)
        for script in scripts:
            with self.subTest(script=script.name):
                self.report(2, script)


if __name__ == "__main__":
    unittest.main()
