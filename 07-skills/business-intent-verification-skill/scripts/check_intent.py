"""Check one structured intake for missing fields. See references/Intent-inputs.md."""

from collections import defaultdict
import json
import os
from pathlib import Path
import re
import stat
import sys

SCOPE = "Structure only. Manual semantic review required."
USAGE = "Usage: python3 -I -B check_intent.py Business-Intent.md [--json]"
MAX_BYTES = 1_048_576
WORKED_LABELS = ("Observed problem", "People and service", "Boundary", "Success signal",
                 "Outcome to prevent")
FULL_LABELS = ("Current situation", "Proposed outcome", "Protected outcome")
LITE_LABELS = ("Problem", "Outcome and measure", "Boundary", "Example and harm")
WORKED = ("Request ID", "Request owner", "Request text", *WORKED_LABELS)
FULL = ("Intent ID", "Revision", "Date and author", "Decision owner",
        "Affected actor or service", "Primary request", *FULL_LABELS, "In scope")
LITE = ("Intent ID", "Revision", "Owner, actor and source", *LITE_LABELS)


def read_intent(name):
    path = Path.cwd() / name
    if any(part.casefold() == "outputs" for part in path.parts):
        raise ValueError
    if any(parent.is_symlink() for parent in reversed(path.parents)):
        raise ValueError
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    with os.fdopen(os.open(path, flags), "rb") as source:
        if not stat.S_ISREG(os.fstat(source.fileno()).st_mode):
            raise ValueError
        data = source.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES or b"\0" in data:
        raise ValueError
    return data.decode("utf-8-sig")


def placeholder(value):
    value = value.strip(" *_`\t.")
    return not any(c.isalnum() for c in value) or re.fullmatch(
        r"\[[^\]]*\]|<[^>]*>|\{.*\}|tbd|tbc|todo|unknown|unassigned|pending|none|n/?a",
        value, re.IGNORECASE)


def check(text):
    fields = defaultdict(list)
    scope_rows = False
    request_pending = False
    fence = None
    for line in text.splitlines():
        if re.match(r" {4}| {0,3}\t", line) and not line.isspace():
            scope_rows = request_pending = False
            continue
        line = line.strip()
        if request_pending and line:
            request_pending = False
            if line.startswith(">"):
                fields["Request text"].append(line[1:])
        if fence:
            if len(line) >= len(fence) and not line.strip(fence[0]):
                fence = None
            continue
        if marker := re.match(r"`{3,}|~{3,}", line):
            fence = marker.group()
            scope_rows = False
            continue
        if "<!--" in line or "-->" in line:
            return 0, ["HTML comments unsupported. Review the original manually."]
        if not line.startswith("|"):
            scope_rows = False
        if line.startswith("### Request "):
            ident, _, owner = line.removeprefix("### Request ").partition("·")
            fields["Request ID"].append(ident)
            fields["Request owner"].append(owner)
            request_pending = True
        elif line.startswith("# ") and line.count("·") == 2:
            ident, _, revision = line[2:].split("·")
            fields["Intent ID"].append(ident)
            fields["Revision"].append(revision)
        elif line.startswith("|"):
            cells = [cell.strip() for cell in line[1:].removesuffix("|").split("|")]
            if cells[0] == "In scope":
                scope_rows = True
            elif scope_rows and not all(re.fullmatch(":?-{3,}:?", cell) for cell in cells):
                fields["In scope"].append(cells[0])
            elif cells[0] in ("Decision owner", "Affected actor or service", "Primary request"):
                fields[cells[0]].append(cells[1] if len(cells) == 2 else "")
        elif line.startswith("**"):
            label, sep, rest = line[2:].partition("**")
            if not sep or not rest.lstrip().startswith("·"):
                continue
            value = rest.lstrip()[1:].strip()
            if label.count("·") == 2:
                ident, revision, _ = label.split("·")
                fields["Intent ID"].append(ident)
                fields["Revision"].append(revision)
                fields["Owner, actor and source"].append(value)
            elif label == "DRAFT":
                fields["Date and author"].append(value.partition("·")[0])
            elif label in WORKED_LABELS + FULL_LABELS + LITE_LABELS:
                fields[label].append(value)

    # Require two distinctive labels. A single damaged field still gets a finding.
    formats = [required for required, anchors in (
        (WORKED, {"Observed problem", "People and service", "Outcome to prevent"}),
        (FULL, {"Decision owner", "Affected actor or service", "Proposed outcome"}),
        (LITE, {"Owner, actor and source", "Outcome and measure", "Example and harm"}),
    ) if len(fields.keys() & anchors) >= 2]
    if fence or len(formats) != 1:
        return 0, ["Unsupported or mixed intake format. Review the original manually."]
    required = formats[0]
    findings = []
    for label in required:
        values = fields[label]
        if not values:
            findings.append(f"{label}: missing")
        elif len(values) > 1 and label != "In scope":
            findings.append(f"{label}: duplicate")
        elif any(placeholder(value) for value in values):
            findings.append(f"{label}: blank or placeholder")
    return len(required), findings


def main(args):
    as_json = "--json" in args
    count = 0
    if args in (["-h"], ["--help"]):
        print(USAGE)
        return 0
    if as_json:
        args = [arg for arg in args if arg != "--json"]
    if len(args) != 1 or args[0].startswith("-"):
        code, findings = 2, [USAGE]
    else:
        try:
            count, findings = check(read_intent(args[0]))
            code = int(bool(findings)) if count else 2
        except (ValueError, OSError):
            code, findings = 2, ["Cannot read input. Check file type, path, size and UTF-8."]
    report = dict(scope=SCOPE, exit_code=code, status=("ok", "findings", "error")[code],
                  counts={"fields": count}, findings=findings)
    if as_json:
        print(json.dumps(report))
    else:
        print(SCOPE, report["status"].upper(), f"Fields checked: {count}", *findings, sep="\n")
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
