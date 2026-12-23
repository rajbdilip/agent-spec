# Optional intake field check

Use [check_intent.py](../scripts/check_intent.py) on one authorised local copy. From the kit root with Python 3.10+ and its standard library, run the following example. Omit `--json` for plain text.

```sh
python3 -I -B 07-skills/business-intent-verification-skill/scripts/check_intent.py 08-examples/PAY-102/Business-Intent.md --json
```

The helper reads a single regular UTF-8 file up to 1 MiB. It refuses symlinks and paths containing an `outputs` directory. It writes only to standard output, opens no linked documents and uses no network. Keep the file and its parent directories stable during the check.

## Supported records

Keep the printed labels and middle dots on one line per field. Use simple pipe tables without embedded pipes. The scan ignores fenced and indented code and declines HTML comments or unfinished fences. It flags missing fields, repeated singleton fields, blank values and a placeholder such as `[Owner]`.

| Input | Fields checked |
| --- | --- |
| [Worked intake](../../../08-examples/PAY-102/Business-Intent.md) | Request ID and owner, observed problem, people and service, boundary, success signal and outcome to prevent. The first nonblank line after the request heading must be the quoted request. |
| [Full form](../../../02-business-intent/Intent.md) | ID and revision in the title, date and author in the draft line, decision owner, affected actor or service, primary request, current situation, proposed and protected outcomes, and each in-scope entry |
| [Lite](../../../02-business-intent/Intent-Lite.md) | Copy just one ticket. The helper checks ID, revision, the combined owner, actor and source line, problem, outcome and measure, boundary, example and harm |

## Interpret the result

JSON gives `scope`, `exit_code`, `status`, `counts.fields` and `findings`. Exit **0** (`ok`) means no flagged fields. Exit **1** (`findings`) points to entries to inspect. Exit **2** (`error`) means usage, input or format prevented the check. Review prose, incidents, BRDs and other unsupported layouts directly. No conversion is required.

Always complete the [intake review](../SKILL.md). Check each combined field against the original, distinguish author from decision owner, and challenge the harm and scope. Open policy choices can remain with their owners. A field count gives no verdict or permission.
