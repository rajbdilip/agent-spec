"""Synthetic controls for the optional delivery evidence helper."""

import copy
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[2] / "07-skills/delivery-evidence-review-skill"
SCRIPT = SKILL / "scripts/check_evidence.py"
EXAMPLES = SKILL / "references"
EXPECTED = EXAMPLES / "expected.json"
OBSERVED = EXAMPLES / "observed.json"
compare = runpy.run_path(str(SCRIPT))["compare"]


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(EXPECTED.read_bytes())
        self.actual = json.loads(OBSERVED.read_bytes())

    def run_cli(self, code, observed=OBSERVED, expected=EXPECTED):
        cmd = [sys.executable, "-I", "-B", str(SCRIPT), str(expected), str(observed), "--json"]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, code, result)
        self.assertEqual(result.stderr, "")
        self.assertNotIn("private-marker", result.stdout)
        report = json.loads(result.stdout)
        self.assertIn("Manual semantic review required", report["scope"])
        self.assertEqual(report["exit_code"], code)
        self.assertEqual(report["status"], ("ok", "findings", "error")[code])
        self.assertEqual(bool(report["findings"]), bool(code))
        return report

    def test_json_usage_error(self):
        result = subprocess.run([sys.executable, "-I", "-B", str(SCRIPT), "--json"],
                                capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stderr, "")
        report = json.loads(result.stdout)
        self.assertEqual(report["status"], "error")
        self.assertEqual(report["exit_code"], 2)
        self.assertEqual(report["counts"], {})
        self.assertIn("--help", str(report["findings"]))

    def test_documented_pair_and_mixed_candidate(self):
        self.assertEqual(self.run_cli(0)["counts"], {"checks": 2, "results": 2})
        bad = self.run_cli(1, EXAMPLES / "observed-bad.json")
        self.assertIn("observed.results[1].candidate.merge", str(bad["findings"]))
        self.assertIn("skipped", str(bad["findings"]))

    def test_order_independent_and_no_predicate_inference(self):
        self.actual["results"].reverse()
        # A person must still reject this contradictory observation.
        self.actual["results"][1]["actual"] = "Two admissions for one replay"
        self.assertEqual(compare(self.plan, self.actual), [])

    def test_no_duplicate_missing_or_extra_ids(self):
        rows = self.actual["results"]
        self.assertIn("duplicate result", str(compare(self.plan, {"results": rows * 2})))
        self.assertEqual(len(compare(self.plan, {"results": []})), 2)
        rows[0]["id"] = "private-marker"
        findings = str(compare(self.plan, self.actual))
        self.assertIn("missing result", findings)
        self.assertIn("unexpected result", findings)
        self.assertNotIn("private-marker", findings)

    def test_invalid_baselines(self):
        first = self.plan["checks"][0]
        for checks in ([], [first, first], [dict(first, selected=0)], [None]):
            with self.subTest(checks=checks):
                self.assertTrue(compare(dict(self.plan, checks=checks), self.actual))
        del self.plan["candidate"]["base"]
        self.assertIn("expected.candidate.base", str(compare(self.plan, self.actual)))

    def test_each_binding_and_test_scope(self):
        for field in self.plan["candidate"]:
            with self.subTest(field=field):
                actual = copy.deepcopy(self.actual)
                actual["results"][0]["candidate"][field] = "other"
                self.assertIn("candidate." + field, str(compare(self.plan, actual)))
        for field in ("producer", "selector", "environment"):
            with self.subTest(field=field):
                actual = copy.deepcopy(self.actual)
                actual["results"][1][field] = "other"
                self.assertIn(field, str(compare(self.plan, actual)))
        self.actual["results"][1].update(selected=1, executed=1, passed=1)
        self.assertIn("selected", str(compare(self.plan, self.actual)))

    def test_partial_records_and_placeholders(self):
        for field in self.actual["results"][0]:
            with self.subTest(field=field):
                actual = copy.deepcopy(self.actual)
                del actual["results"][0][field]
                self.assertIn("." + field, str(compare(self.plan, actual)))
        for bad in ("", " ", None, "TBD", "n/a", "unavailable", "---", "a\nb", [], {}, True):
            with self.subTest(bad=bad):
                self.actual["results"][0]["artifact"] = bad
                self.assertIn("artifact", str(compare(self.plan, self.actual)))

    def test_pass_needs_real_evidence_fields(self):
        fields = ("run", "actual", "artifact", "integrity")
        for field in fields:
            for marker in ("[TBD]", "<missing>", "NOT RUN", "null", "{{ Pending }}",
                           "`(n/a)`", "not_executed", "Not   Collected", "no evidence"):
                with self.subTest(field=field, marker=marker):
                    actual = copy.deepcopy(self.actual)
                    actual["results"][0][field] = marker
                    findings = compare(self.plan, actual)
                    self.assertIn(f"observed.results[0].{field}:", str(findings))
        with tempfile.TemporaryDirectory() as root:
            path = Path(root).resolve() / "incomplete.json"
            self.actual["results"][0].update(
                run="[TBD]", actual="NOT RUN", artifact="<missing>", integrity="null")
            path.write_text(json.dumps(self.actual), encoding="utf-8")
            findings = self.run_cli(1, path)["findings"]
            self.assertEqual(len(findings), len(fields))

    def test_false_passes_and_invalid_counts(self):
        for edits, message in (
            (dict(selected=0, executed=0, passed=0), "zero tests"),
            (dict(failed=1, passed=0), "failed"),
            (dict(passed=0), "inconsistent"),
            (dict(skipped=1), "skipped"),
            (dict(selected=True), "integer"),
            (dict(failed=False), "integer"),
            (dict(executed=1.0), "integer"),
            (dict(passed="1"), "integer"),
            (dict(skipped=-1), "integer"),
            (dict(extra="private-marker"), "unexpected field"),
        ):
            with self.subTest(edits=edits):
                actual = copy.deepcopy(self.actual)
                actual["results"][0].update(edits)
                self.assertIn(message, str(compare(self.plan, actual)))

    def test_nonpassing_status_survives_a_passing_retry(self):
        rows = self.actual["results"]
        for status in ("FAIL", "STALE", "BLOCKED", "NOT RUN", "pass"):
            with self.subTest(status=status):
                retry = {"results": [dict(rows[0], status=status), *rows]}
                result = str(compare(self.plan, retry))
                self.assertIn("status", result)
                self.assertIn("duplicate result", result)

    def test_refuse_bad_files_and_duplicate_keys(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root).resolve() / "private-marker.json"
            self.run_cli(2, path)
            self.run_cli(2, path.parent)
            for value in (b"{", b"\xff", b"[]", b'{"results":{}}', b'{"results":[NaN]}',
                          b"[" * 2000 + b"]" * 2000, b" " * 1_048_577):
                path.write_bytes(value)
                self.run_cli(2, path)
            path.write_bytes(b'{"results":[{"private-marker":0,"private-marker":1}]}')
            self.assertIn("duplicate JSON key", str(self.run_cli(2, path)))
            self.assertIn("expected:", str(self.run_cli(2, expected=path)))

    def test_read_only_and_no_data_echo(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root).resolve() / "private-marker.json"
            self.actual["results"][0].update(artifact="private-marker", id="private-marker")
            data = json.dumps(self.actual).encode()
            path.write_bytes(data)
            self.run_cli(1, path)
            self.assertEqual(path.read_bytes(), data)
            self.assertEqual(list(path.parent.iterdir()), [path])

    def test_excluded_paths(self):
        with tempfile.TemporaryDirectory() as root:
            parent = Path(root).resolve()
            excluded = parent / "outputs"
            excluded.mkdir()
            (excluded / OBSERVED.name).write_bytes(OBSERVED.read_bytes())
            self.assertIn("excluded", str(self.run_cli(2, excluded / OBSERVED.name)))
            alias = parent / "alias"
            try:
                alias.symlink_to(EXAMPLES, target_is_directory=True)
            except (NotImplementedError, OSError):
                self.skipTest("symlink creation unavailable")
            self.assertIn("symbolic links", str(self.run_cli(2, alias / OBSERVED.name)))


if __name__ == "__main__":
    unittest.main()
