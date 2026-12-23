"""Compare two local JSON projections. See references/Evidence-inputs.md."""

import argparse
import json
import sys
from pathlib import Path

SCOPE = "Structure only. Manual semantic review required."
MAX_BYTES = 1_048_576
CANDIDATE = ("repository", "feature", "spec", "graph", "base", "head", "merge",
             "dependencies", "fixture")
BINDINGS = ("selector", "environment", "producer")
COUNTS = ("selected", "executed", "passed", "failed", "skipped")
CHECK = ("id", *BINDINGS, "selected")
RESULT = (*CHECK, "candidate", "run", "actual", "artifact", "integrity", "status",
          "executed", "passed", "failed", "skipped")


class InputError(Exception):
    """Only fixed diagnostics and schema locations may be reported."""


class Parser(argparse.ArgumentParser):
    def error(self, message):
        if "--json" in sys.argv:
            print(json.dumps(dict(scope=SCOPE, status="error", exit_code=2, counts={},
                                  findings=["Invalid arguments. See --help."])))
            self.exit(2)
        super().error("invalid arguments, see --help")


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise InputError("duplicate JSON key")
        obj[key] = value
    return obj


def invalid_constant(_):
    raise InputError("invalid JSON number")


def read_input(path, role, collection, fields):
    try:
        path = Path.cwd() / path
        if any(part.casefold() == "outputs" for part in path.parts):
            raise InputError("outputs/ is excluded")
        if any(item.is_symlink() for item in (*reversed(path.parents), path)):
            raise InputError("symbolic links are unsupported")
        if not path.is_file():
            raise InputError("expected a readable, regular file")
        with path.open("rb") as source:
            data = source.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise InputError("file exceeds 1 MiB")
        doc = json.loads(data.decode("utf-8"), object_pairs_hook=unique_keys,
                         parse_constant=invalid_constant)
    except InputError as exc:
        raise InputError(f"{role}: {exc}") from None
    except OSError:
        raise InputError(f"{role}: cannot read file") from None
    except (ValueError, RecursionError):
        raise InputError(f"{role}: invalid UTF-8 JSON or excessive nesting") from None
    if not isinstance(doc, dict) or set(doc) != set(fields):
        raise InputError(f"{role}: expected exactly {', '.join(fields)}")
    if not isinstance(doc[collection], list) or len(doc[collection]) > 1000:
        raise InputError(f"{role}.{collection}: expected an array of up to 1000 rows")
    return doc


def valid_text(value):
    if not isinstance(value, str) or not value.isprintable() or value != value.strip():
        return False
    # Fold wrappers and separators only to identify markers. Compare original bindings.
    marker = "".join(char for char in value.casefold() if char.isalnum())
    return marker not in {
        "", "na", "tbd", "tbc", "todo", "unknown", "none", "null", "pending", "missing",
        "unavailable", "inaccessible", "redacted", "placeholder", "noevidence", "nodata",
        "notapplicable", "notavailable", "notprovided", "notcollected", "notrecorded",
        "notrun", "notexecuted", "skipped", "blocked", "unverified", "notverified",
    }


def validate(row, path, fields, findings):
    if not isinstance(row, dict):
        findings.append(f"{path}: expected an object")
        return False
    if row.keys() - set(fields):
        findings.append(f"{path}: unexpected field")
    for key in fields:
        value = row.get(key)
        if key == "candidate":
            validate(value, f"{path}.candidate", CANDIDATE, findings)
        elif key in COUNTS:
            if type(value) is not int or value < 0:
                findings.append(f"{path}.{key}: expected a non-negative integer")
        elif key == "status" and value in ("BLOCKED", "NOT RUN"):
            continue  # Legitimate non-passing statuses, reported below.
        elif not valid_text(value):
            findings.append(f"{path}.{key}: missing or invalid text")
    return "id" not in fields or valid_text(row.get("id"))


def compare(expected, observed):
    findings = []
    validate(expected["candidate"], "expected.candidate", CANDIDATE, findings)
    required = {}
    if not expected["checks"]:
        findings.append("expected.checks: empty manifest")
    for index, check in enumerate(expected["checks"]):
        path = f"expected.checks[{index}]"
        if not validate(check, path, CHECK, findings):
            continue
        if check.get("selected") == 0:
            findings.append(f"{path}.selected: expected a positive count")
        if check["id"] in required:
            findings.append(f"{path}.id: duplicate check ID")
        else:
            required[check["id"]] = (path, check)
    if findings:
        return findings  # Never compare results against a defective baseline.

    seen = set()
    for index, row in enumerate(observed["results"]):
        path = f"observed.results[{index}]"
        if not validate(row, path, RESULT, findings):
            continue
        key = row["id"]
        if key in seen:
            findings.append(f"{path}.id: duplicate result ID")
        seen.add(key)
        if key not in required:
            findings.append(f"{path}.id: unexpected result ID")
            continue
        source, check = required[key]
        candidate = row.get("candidate")
        if isinstance(candidate, dict):
            for field in CANDIDATE:
                if candidate.get(field) != expected["candidate"][field]:
                    findings.append(f"{path}.candidate.{field}: differs from expected.candidate")
        for field in (*BINDINGS, "selected"):
            if row.get(field) != check[field]:
                findings.append(f"{path}.{field}: differs from {source}")
        if row.get("status") != "PASS":
            findings.append(f"{path}.status: result is not PASS")
        if all(type(row.get(k)) is int and row[k] >= 0 for k in COUNTS):
            if not row["selected"] or not row["executed"]:
                findings.append(f"{path}: zero tests selected or executed")
            if row["failed"] or row["skipped"]:
                findings.append(f"{path}: failed or skipped tests")
            if (row["selected"] != row["executed"] + row["skipped"]
                    or row["executed"] != row["passed"] + row["failed"]):
                findings.append(f"{path}: inconsistent test counts")
    for key, (path, _) in required.items():
        if key not in seen:
            findings.append(f"{path}.id: missing result")
    return findings


def main():
    parser = Parser(prog="check_evidence.py", description=__doc__ + " " + SCOPE, allow_abbrev=False)
    parser.add_argument("expected", type=Path, help="Trusted candidate and check manifest")
    parser.add_argument("observed", type=Path, help="Received individual test results")
    parser.add_argument("--json", action="store_true", help="Print a JSON report")
    args = parser.parse_args()
    counts = {}
    try:
        expected = read_input(args.expected, "expected", "checks", ("candidate", "checks"))
        observed = read_input(args.observed, "observed", "results", ("results",))
        counts = {"checks": len(expected["checks"]), "results": len(observed["results"])}
        findings = compare(expected, observed)
        code = int(bool(findings))
    except InputError as exc:
        code, findings = 2, [str(exc)]
    if args.json:
        print(json.dumps({"scope": SCOPE, "exit_code": code,
                          "status": ("ok", "findings", "error")[code],
                          "counts": counts, "findings": findings}))
    else:
        print(SCOPE)
        print("\n".join(findings) if findings else "No structural findings.")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
