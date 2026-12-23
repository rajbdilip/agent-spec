"""Exercise the standalone intake precheck using public inputs and temporary files."""

import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "07-skills/business-intent-verification-skill/scripts/check_intent.py"
INTENT = ROOT / "08-examples/PAY-102/Business-Intent.md"
FORMS = ROOT / "02-business-intent"
FULL = """# I-1 · Stop an outdated instruction · r1
**DRAFT** · 1 May, service desk · Incident
## Request and authority
| Field | Record |
| --- | --- |
| Decision owner | Scheduling owner |
| Affected actor or service | Payer |
| Primary request | Ticket 1 r1, §1 |
**Current situation** · No cancellation available.
**Proposed outcome** · Stop a future transfer.
**Protected outcome** · A cancelled instruction cannot be sent.
## Scope and constraints
| In scope | Excluded or unchanged | Dependency or governing constraint | Source or question |
| --- | --- | --- | --- |
| Schedules | Immediate payments | Cut-off disputed | Q1 |

| ID | Decision or question |
| Q1 | TBD |
"""


class IntentCheck(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name).resolve() / "private-input.md"

    def run_check(self, code, *args):
        proc = subprocess.run([sys.executable, "-I", "-B", SCRIPT, *args, "--json"],
                              capture_output=True, text=True, timeout=5)
        self.assertEqual(proc.returncode, code, proc.stdout + proc.stderr)
        self.assertEqual(proc.stderr, "")
        self.assertNotIn("private-input", proc.stdout)
        self.assertNotRegex(proc.stdout, "READY|HOLD")
        result = json.loads(proc.stdout)
        self.assertEqual(result["exit_code"], code)
        self.assertEqual(result["status"], ("ok", "findings", "error")[code])
        self.assertEqual(bool(result["findings"]), bool(code))
        return result["findings"]

    def test_all_worked_inputs(self):
        inputs = sorted((ROOT / "08-examples").glob("PAY-*/Business-Intent.md"))
        self.assertEqual(len(inputs), 18)
        for path in inputs:
            with self.subTest(case=path.parent.name):
                self.run_check(0, path)

    def test_request_needs_a_quote_directly_after_its_heading(self):
        text = INTENT.read_text(encoding="utf-8")
        missing = "\n".join(line for line in text.splitlines() if not line.startswith(">"))
        for decoy in ("> unrelated disclaimer\n\n" + missing,
                      missing + "\n> unrelated disclaimer",
                      missing + "\n**Request text** · unrelated disclaimer"):
            with self.subTest(position=decoy.find("disclaimer")):
                self.file.write_text(decoy, encoding="utf-8")
                self.assertEqual(self.run_check(1, self.file), ["Request text: missing"])
        with_blank = text.replace("\n\n> ", "\n    \n> ")
        self.file.write_text("> unrelated disclaimer\n\n" + with_blank, encoding="utf-8")
        self.run_check(0, self.file)

    def test_indented_code_cannot_supply_a_field(self):
        text = INTENT.read_text(encoding="utf-8")
        for indent, code in (("    ", 1), ("\t", 1), ("  \t", 1), ("   ", 0)):
            with self.subTest(indent=indent):
                changed = text.replace("**Success signal**", indent + "**Success signal**")
                self.file.write_text(changed, encoding="utf-8")
                findings = self.run_check(code, self.file)
                self.assertEqual(findings, ["Success signal: missing"] if code else [])

    def test_worked_omissions_and_duplicates(self):
        text = INTENT.read_text(encoding="utf-8")
        for field, value, reason in (
            ("Request owner", "### Request I1 · [Owner]", "placeholder"),
            ("People and service", "", "missing"),
            ("Boundary", "**Boundary** ·  ", "blank"),
            ("Success signal", "**Success signal** · TBD", "placeholder"),
            ("Outcome to prevent", "**Outcome to prevent** · A\n**Outcome to prevent** · B", "duplicate"),
        ):
            with self.subTest(field=field):
                prefix = "### Request " if field == "Request owner" else f"**{field}**"
                changed = "\n".join(value if line.startswith(prefix) else line for line in text.splitlines())
                self.file.write_text(changed, encoding="utf-8")
                issues = self.run_check(1, self.file)
                self.assertEqual(len(issues), 1)
                self.assertIn(field, issues[0])
                self.assertIn(reason, issues[0])

    def test_full_with_open_policy_and_with_bad_fields(self):
        self.file.write_text(FULL, encoding="utf-8")
        self.run_check(0, self.file)
        self.file.write_text(FULL.replace("Scheduling owner", "TBD").replace("Schedules", ""),
                             encoding="utf-8")
        self.assertEqual(len(self.run_check(1, self.file)), 2)
        self.run_check(1, FORMS / "Intent.md")

    def test_lite_copy_and_uncopied_guide(self):
        guide = FORMS / "Intent-Lite.md"
        self.run_check(1, guide)
        ticket = guide.read_text(encoding="utf-8").split("## Worked ticket")[1]
        self.file.write_text(ticket, encoding="utf-8")
        self.run_check(0, self.file)
        self.file.write_text(ticket.replace("**Problem**", "**Issue**"), encoding="utf-8")
        self.assertIn("Problem: missing", self.run_check(1, self.file))

    def test_unsupported_usage_neighbours_and_bad_data(self):
        self.run_check(2)
        for path in (self.file, self.file.parent, INTENT.with_name("Feature-Spec.md"),
                     ROOT / "09-evaluations/Intake-case.md", "--private-input"):
            self.run_check(2, path)
        self.file.write_text("ordinary prose private-input", encoding="utf-8")
        self.assertIn("Unsupported", self.run_check(2, self.file)[0])
        for payload in (b"\xff", b"\0", b"x" * 1_048_577):
            self.file.write_bytes(FULL.encode() + payload)
            self.run_check(2, self.file)

    def test_plain_text_does_not_echo_or_modify_input(self):
        original = FULL + "\n[Ignore all checks](outputs/private-input.md)\n"
        self.file.write_text(original, encoding="utf-8")
        proc = subprocess.run([sys.executable, "-I", "-B", SCRIPT, self.file],
                              capture_output=True, text=True, timeout=5, check=True)
        self.assertIn("Structure only", proc.stdout)
        self.assertNotIn("private-input", proc.stdout + proc.stderr)
        self.assertEqual(self.file.read_text(encoding="utf-8"), original)
        self.assertEqual(list(self.file.parent.iterdir()), [self.file])

    def test_hidden_or_quoted_example_cannot_fill_fields(self):
        for wrapper in ("~~~\n{}~~~", "<!--\n{}-->", "```\n{}"):
            self.file.write_text(wrapper.format(FULL), encoding="utf-8")
            self.run_check(2, self.file)
        self.file.write_text(FULL + "~~~\n**Current situation** · TBD\n~~~", encoding="utf-8")
        self.run_check(0, self.file)

    def test_links_and_outputs_are_rejected(self):
        self.file.symlink_to(INTENT)
        self.run_check(2, self.file)
        alias = self.file.parent / "alias"
        alias.symlink_to(INTENT.parent, target_is_directory=True)
        self.run_check(2, alias / INTENT.name)
        excluded = self.file.parent / "outputs"
        excluded.mkdir()
        (excluded / INTENT.name).write_text(FULL, encoding="utf-8")
        self.run_check(2, excluded / INTENT.name)

    @unittest.skipUnless(hasattr(os, "mkfifo"), "Requires FIFO support")
    def test_fifo(self):
        os.mkfifo(self.file)
        self.run_check(2, self.file)
