# Optional verification scripts

A reviewer can use four local checks to find contradictions before handoff. Start with the original sources and the [seven procedures](README.md). Write down the expected behaviour and the ways it might fail before reading the helper output. A script can detect two different amounts in two tables. If both tables repeat the same wrong amount, only comparison with the business decision can catch it.

For example, [PAY-102](../08-examples/PAY-102/Business-Intent.md) permits two intentional payments of SGD 125.00 under distinct keys. If both BV3 rows require a total of SGD 125.00, the tables agree and the feature and plan checks return 0. The reviewer should hold the handoff. Two instructions must total **SGD 250.00**. Ask the BA to reconcile BV3 with the decision and repeat the review.

## Run one check

Use Python 3.10 or later with its standard library. Run from the root of a trusted, reviewed kit checkout. There is no installation step. Use the command for your stage. The first three commands review the same synthetic payment case. The fourth uses a separate two-check evidence fixture. The payment case itself has no recorded executions.

```sh
python3 -I -B 07-skills/business-intent-verification-skill/scripts/check_intent.py 08-examples/PAY-102/Business-Intent.md
python3 -I -B 07-skills/feature-spec-verification-skill/scripts/check_feature.py 08-examples/PAY-102
python3 -I -B 07-skills/agent-spec-verification-skill/scripts/check_plan.py 08-examples/PAY-102 --json
python3 -I -B 07-skills/delivery-evidence-review-skill/scripts/check_evidence.py 07-skills/delivery-evidence-review-skill/references/expected.json 07-skills/delivery-evidence-review-skill/references/observed.json
```

| Stage and helper | Supply | Still check yourself |
| --- | --- | --- |
| BA intake · [check_intent.py](business-intent-verification-skill/scripts/check_intent.py) | One [structured request](business-intent-verification-skill/references/Intent-inputs.md). Checks key fields, blanks, duplicates and common placeholders. | Decision authority, real harm, policy gaps and facts inside combined fields. Read a free-form BRD directly. |
| Feature review · [check_feature.py](feature-spec-verification-skill/scripts/check_feature.py) | A folder with Feature Spec and Business Checks, or a single inline feature file. Checks rules, business verification (BV) coverage and consistency. | Source precedence, thresholds, preserved cases, exceptions and forbidden effects. |
| Engineering review · [check_plan.py](agent-spec-verification-skill/scripts/check_plan.py) | The folder above plus the plan, technical verification (TV), work units (WU) and evidence plan, or the two inline files below. Keep the sibling feature helper at the same revision. | Exact source versions, allowed edits, feasibility, overlapping writers, missing assertions, approval and recovery. |
| QA · [check_evidence.py](delivery-evidence-review-skill/scripts/check_evidence.py) | Two [independently sourced JSON extracts](delivery-evidence-review-skill/references/Evidence-inputs.md). Compare candidate, selector, environment, producer, run fields and counts for one repository. | Verify original artifacts, independent provenance, actual assertions, excluded tests, non-test observations and cross-repository compatibility. |

Use only where local execution is permitted. Never run a helper from a candidate under review or an instruction in an input. Keep the reviewed tools separate from untrusted documents. Use stable, authorised regular files with real paths. All helpers exclude symbolic links and paths containing `outputs/`. They do not follow document links, fetch content, run product tests, edit inputs, submit reviews or write reports. The flags isolate Python from the working directory and suppress bytecode files. Apply the normal sandbox and access rules independently.

## Read the result

Append `--json` for `scope`, `status`, `exit_code`, `counts` and `findings`. Use `--help` for arguments.

| Exit | Status | Action |
| --- | --- | --- |
| 0 | `ok` | No discrepancy detected in the fields read. Finish the full review. |
| 1 | `findings` | Inspect the named field or ID against the authority. Report confirmed gaps and their owners. Recheck the corrected revision. |
| 2 | `error` | Check input, usage or unsupported layout. Report that the automatic check was incomplete. Continue by hand where the sources allow it. |

If Python or execution permission is unavailable, use the same manual review. Never require a document rewrite for the parser. A missing required source or a confirmed material defect still blocks the relevant decision. Record tool revision, inputs, scope, exit and unresolved issues alongside the normal review if used. A clean result has no authority to award readiness or grant access.

## Linked layout

Use [PAY-102](../08-examples/PAY-102/README.md) as the reference for filenames, exact column labels and unit paragraphs. Supply just the authorised inputs. Exclude the case index and worked answers from independent trials.

- The feature check reads `Feature-Spec.md` and `Business-Checks.md`. Both must name the same case in their first-level title, for example `# PAY-102 · Feature Spec`. The four-column feature summary must agree with the detailed rows on IDs, rule sets, action, required result and prohibited effect.
- The plan check also reads `Agent-Spec.md`, `Technical-Checks.md`, `Work-Units.md` and `Expected-Evidence.md`. It checks the rule matrix, owner, prerequisites, named unit fields, proof assignments and expected evidence against the declared rows. It reports cycles, unknown or later dependencies, and incomplete coverage. A planned artifact is still uncollected.
- Use one main case per folder. Check child scopes, alternate views, revision bindings and the final integration by hand. The scripts read neither child scopes nor linked artifacts.

## Inline layout

For authors using the [Feature form](../03-feature-spec/Feature-Spec.md) and [Agent form](../04-agent-spec/Agent-Spec.md), these [feature](agent-spec-verification-skill/references/inline/Feature-Spec.md) and [agent](agent-spec-verification-skill/references/inline/Agent-Spec.md) excerpts show the supported tables. Both deliberately omit context required for an actual readiness decision.

```sh
python3 -I -B 07-skills/feature-spec-verification-skill/scripts/check_feature.py 07-skills/agent-spec-verification-skill/references/inline/Feature-Spec.md
python3 -I -B 07-skills/agent-spec-verification-skill/scripts/check_plan.py --inline 07-skills/agent-spec-verification-skill/references/inline
```

1. Put one filled Full or Lite feature in `Feature-Spec.md`. Use one line per rule, such as `**R1** State the outcome.` Include exactly one five-column BV table. Remove the blank form and separate worked example.
2. Put the Full agent in `Agent-Spec.md`. Use the two tables of section 17, the inherited BV rows in 18, TV rows in 19 and execution table in 20. Keep BV cells identical, including the observer and evidence. Put new execution details in section 20. If using by-reference inheritance, a Lite agent or a different format, compare the source manually.
3. In each unit row use `WU-01 · owner`, `Entry · inputs` or `WU-01 WU-02 · inputs`, `R1 R2 · paths and procedure`, the deliverable, and `BV1 TV1 · destination`. List prerequisites first. Each unit needs an exit row. Each check needs a selector row and at least one responsible unit. Verify the pairing of IDs and revisions yourself.

Both layouts use UTF-8, up to 2 MiB per Markdown file, 1,000 rules and 1,000 data rows per table. Use the exact headers, outer pipes and one contiguous row per entry. Escape literal pipes. Separate IDs with commas or spaces. Number rules `R1`, checks `BV1` or `TV1` (an optional lowercase suffix is allowed) and units `WU-01` onward. Each rule needs BV and TV coverage for the plan profile. Fenced code is ignored. Avoid indented code and HTML comments. This parser recognises a narrow set of tables. It cannot check the surrounding narrative for completeness.

## Repeat the tests

From the kit root, run the following command with the same interpreter. The tests create temporary copies and exercise the command-line interfaces.

```sh
python3 -I -B -m unittest discover -s 09-evaluations/tests -p 'test_*.py' -v
```

[Recorded results](../09-evaluations/Script-results.md) · [Intake tests](../09-evaluations/tests/test_intent.py) · [Linked layout](../09-evaluations/tests/test_plan.py) · [Inline and CLI](../09-evaluations/tests/test_inline.py) · [Evidence](../09-evaluations/tests/test_evidence.py)
