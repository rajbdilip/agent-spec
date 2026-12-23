# Optional evidence comparison

Use [check_evidence.py](../scripts/check_evidence.py) to catch gaps before [independent review](../SKILL.md). These two JSON files are optional extracts. The frozen plan and [evidence record](../../../06-verification/Evidence.md) remain authoritative. Without Python, compare the same fields by hand.

## Try the synthetic pair

From the kit root with Python 3.10 or later, run each example separately. Only the standard library is needed.

```sh
cd 07-skills/delivery-evidence-review-skill
python3 -I -B scripts/check_evidence.py references/expected.json references/observed.json
python3 -I -B scripts/check_evidence.py references/expected.json references/observed-bad.json --json
```

The first pair exits 0 with two matching records. In the [adverse example](observed-bad.json), the second result claims PASS on M7 instead of M8 and skips one test. Both findings appear at `observed.results[1]` and the command exits 1.

## Prepare the two inputs independently

Use the exact keys and nesting in the examples. Keep private extracts outside the public kit. Use one candidate per comparison.

- **[Expected](expected.json)** · Before reading results, take `candidate` from the approved revisions and independently confirmed target. Pin repository, feature, spec, graph, base, head, merge, dependencies and fixture. List every required test check in `checks` with a unique qualified `id`, exact `selector`, `environment`, trusted `producer` and positive `selected` count.
- **[Observed](observed.json)** · Take each row in `results` from the result index with its own complete candidate binding. Never fill gaps from the plan. Match the check fields exactly. Include run ID, actual observation, artifact reference, integrity record reference and recorded status. Any status other than `PASS` raises a finding. Keep every attempt and investigate duplicates.
- **Counts** · Use non-negative integers. Selected equals executed plus skipped. Executed equals passed plus failed, including errors as failures. Zero execution, failures and skips raise findings. All other leaf values are printable, case-sensitive strings with a letter or digit and no surrounding whitespace. A placeholder or missing-evidence marker such as `<missing>` or `NOT RUN` in a proof field raises a finding, even on a row marked PASS. Extra fields and duplicate keys are rejected.

## Interpret the result

Exit 0 means no structural findings, 1 flags discrepancies or incomplete rows, and 2 means invalid input format, usage or read error. With `--json`, inspect `scope`, `exit_code`, `status`, `counts` and `findings`. Row indexes start at zero. Fix a defective baseline at its source before comparing again.

Use two trusted local regular file paths, UTF-8 JSON, at most 1 MiB and 1,000 rows each. Symbolic links and `outputs/` paths are excluded. The helper reads only the supplied files. It never opens artifact references, runs tests or contacts services.

**Manual semantic review is required.** Verify the source, integrity, actual assertions, first failures, controls, observation windows and joined versions independently. Matching counts cannot expose a second admission hidden behind one receipt. Keep non-test evidence and multi-repository combinations in the full review.
