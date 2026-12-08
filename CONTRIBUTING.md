# Contributing

Thanks for helping improve launch-ready. Most contributions are one of: a new check, a
better stack pack, a fix to wording, or a report that the skill missed something.

## Reporting a miss or a false alarm

Open an issue with:
- the agent and model you used (e.g. Claude Code, Codex, Antigravity),
- the stack of the project (no private code needed),
- what the skill reported or missed, and what it should have done,
- the check ID involved, if you know it.

## Check IDs are permanent

Every check has an ID `[SSS.NN]`: section number and item number. Reports, saved project
files and other people's notes refer to these IDs, so:

- **Add** a new check at the end of its section with the next free number.
- **Never renumber** existing checks, and never reuse a number.
- **Retire** a check by keeping its line and starting the text with `RETIRED:` and the
  reason, e.g. `- [018.03] RETIRED: merged into 018.01.`
- **Reword** freely as long as the meaning stays the same; if the meaning changes, retire
  the old check and add a new one.
- When you add a check that belongs in the baseline or an add-on profile, add its ID to the
  tables in `SKILL.md`.

## Where things go

All skill files are in `skills/launch-ready/`; paths below are relative to it.

| Change | File |
|---|---|
| Workflow, modes, baseline, profiles, routing | `SKILL.md` (keep it under 500 lines) |
| Status, severity, evidence and safety rules | `references/audit-protocol.md` |
| Approval and fix rules | `references/fixing.md` |
| Checks for a phase | `references/phases/NN-*.md` |
| Mistakes specific to a framework or host | `references/stacks/<stack>.md` (add a row to the stack table in `SKILL.md`) |
| `curl` checks against a URL | `references/live-url-checks.md` (give both bash and PowerShell) |
| Output files | `references/templates/` |

Outside the skill folder: `examples/` shows the output format, `test/` holds the validator
and fixture projects, and `.claude-plugin/` holds the Claude Code plugin files. When you
release a new version, bump `version` in `.claude-plugin/plugin.json` and `CITATION.cff` and
add a matching `## x.y.z` entry to `CHANGELOG.md`.

## Writing style

- Write instructions for an agent that has never seen the project: concrete, ordered,
  testable.
- Name the check ID each pitfall or command belongs to.
- No tool-specific names (e.g. a specific agent's tool names); say "read the file", "run
  the build".
- Facts about third-party services change: link or name the official source, and avoid
  exact version numbers unless they matter.

## Before opening a pull request

Run the validator from the repository root (Python 3, no packages needed):

```bash
python test/validate_skill.py
```

It checks the `SKILL.md` frontmatter, that every referenced file and check ID exists, that
IDs are unique and numbered without gaps, that the plugin files match the skill, that every
link and heading anchor in the docs resolves, that JSON files parse, and that bash snippets
parse. The same check runs on every pull request.

If you changed how the skill behaves, run it on `test/fixtures/planted-problems` with your
agent (see [test/README.md](test/README.md)) and say in the pull request what it found and
missed.

## Conduct and security

Everyone taking part follows the [code of conduct](CODE_OF_CONDUCT.md). Report security
problems privately as described in [SECURITY.md](SECURITY.md), not in a public issue.
