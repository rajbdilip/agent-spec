# Contributing to Agent Spec Kit

Start with [the maintenance guide](AGENTS.md). The kit consists of portable Markdown procedures, templates, worked examples, static diagrams and optional read-only checks. No build or agent installation is required to review the material.

## Propose a change

Describe the gap with a small fictional example. Explain the rule or decision involved, what the current guidance would allow and how a reviewer could tell whether the change helps. For large design changes, explain the trade-off before restructuring several parts of the kit.

Use a branch based on current main. Keep unrelated formatting and generated files out of the diff. Preserve stable rule IDs and the distinction between business behaviour, technical decisions and observed evidence.

| If you change | Review together |
|---|---|
| A rule or form | Full and Lite templates, authoring guidance, independent checks and at least one worked case |
| A skill | Inputs, stopping conditions, handoff, role boundaries and the affected [evaluation cases](09-evaluations/Suite.md) |
| A case | Rules, business and technical checks, work units, evidence plan and its four worked results in `outputs/` |
| A verification script | [Input contract and test command](07-skills/Verification-scripts.md), manual fallback, adverse cases and [test record](09-evaluations/Script-results.md) |
| A workflow | [Role table](01-operating-model/Roles.md), editable [sequences](01-operating-model/Workflow.md), image exports and entry points |

## Before opening a pull request

- Verify local links in a clean checkout. Check case-sensitive filenames, tables, image labels and the order of the walkthrough.
- For a procedural change, exercise a valid input, an adverse input and a neighbouring case. Keep the expected decision out of the participant's context. Disclose any exposed answers or missing controls.
- Describe what you checked, the results, any unresolved assumptions and what you did not run. Distinguish document reviews from software tests.
- Use only synthetic data and public references. Review filenames, image metadata, diffs, commit messages, and author and committer identities. Do not publish internal links, correspondence, customer records, secrets or proprietary material. Keep organisation-specific adaptations separate.
- Contribute only material you have the right to share under the [MIT License](LICENSE). Preserve required third-party notices and attribute external sources where used.

A concise pull request should identify the problem, affected files and rule IDs, the change, how it was checked and the decisions left for the reviewer. Never paste sensitive values into public issues or pull requests.
