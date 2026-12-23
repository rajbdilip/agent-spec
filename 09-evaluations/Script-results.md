# Optional verification checks · 24 December 2026

These checks supplement the 2.0.0 documents on the main branch. They are separate from the [original 13 skill sessions](Results.md). Use the [commands, inputs and test instructions](../07-skills/Verification-scripts.md) to reproduce the checks.

## Regression results

The standard-library suite passed **44 of 44 test methods** on Python 3.12.16 and again on 3.13.5 on Linux, with no skips. Subcases, repeated interpreter runs and individual rows do not increase the test count.

| Area | Methods | Controls and planted defects |
| --- | --- | --- |
| Structured intake | 11 | All 18 worked inputs, filled Full and Lite forms, missing or repeated fields, unrelated quotes, placeholders, code blocks and unsupported records |
| Linked feature and plan | 10 | All 18 main cases at both stages, amount drift, missing BV, duplicate rule, cyclic and unknown prerequisites, inconsistent rule and evidence maps, read-only operation |
| Inline and common interface | 10 | Two-file excerpt, filled Lite feature, changed observer or amount, wrong exit, missing selector or proof, hidden rows, excluded paths, missing or linked sibling helper and JSON usage errors |
| Evidence extracts | 13 | Separate synthetic pair, changed candidate or selector, empty selection, failed or skipped execution, inconsistent counts, repeated attempts, missing proof, duplicate JSON keys and non-disclosure in diagnostics |

The worked inputs gave **54 successful structural checks** across intake, feature and plan. The 18 main plans cover 79 rule declarations, 101 business rows, 115 technical rows and 91 work units. The counts exclude child specifications and alternate workstream views. The three evidence JSON files are a separate synthetic exercise. The adverse pair reported a different merge candidate and one skipped test despite a PASS status.

## What failed during development

An independent review found that a stray quotation could supply the request, an indented code block could supply a field, a changed observer in an inherited BV row could pass, and missing-evidence markers could be accepted in PASS records. Each was reproduced and covered by a regression check. The corrected helpers also return a structured error on missing arguments with `--json`.

A fresh reader followed the documented commands for the linked and inline handoffs. The six positive invocations exited 0 and the adverse pair exited 1. As a boundary check, the reader changed BV3 in both PAY-102 tables to require a total of SGD 125.00 for two distinct SGD 125.00 payments. Both structural checks returned 0. The [source](../08-examples/PAY-102/Business-Intent.md) requires SGD 250.00. Independent review must catch this error and hold the handoff. The original inputs were unchanged.

## Limits

This was a tool test and a guided walkthrough. No new blinded comparison of human or agent decisions was conducted. No target application tests, deployments, artifact authentication or live integrations ran. Matching evidence fields cannot establish that the observations are true. The example delivery records remain unexecuted. Python 3.10 and 3.11, macOS and Windows were not exercised. Before adopting the checks, repeat the [manual and assisted comparison](Suite.md) on held-out cases in the intended environment.
