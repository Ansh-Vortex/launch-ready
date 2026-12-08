# Tests

## Structure check (automatic)

```bash
python test/validate_skill.py
```

Python 3, no packages needed. It checks:
- `SKILL.md` frontmatter follows the Agent Skills format (name, description length).
- Every file the skill mentions exists.
- Every check ID is unique, under its own section, and numbered without gaps.
- Every check ID mentioned anywhere (skill, README, examples, fixtures) exists.
- `.claude-plugin/plugin.json` and `marketplace.json` are valid and match the skill name,
  and `CHANGELOG.md` has an entry for the plugin version.
- Every relative link, image and heading anchor in the docs resolves.
- Every JSON file parses.
- Every bash snippet parses.

It runs on every push and pull request through `.github/workflows/validate.yml`.

## Behavior check (manual, with an agent)

The structure check cannot tell whether an agent following the skill finds real problems.
For that, use the fixtures:

| Fixture | What it tests |
|---|---|
| [`fixtures/planted-problems/`](fixtures/planted-problems/) | Next.js + Supabase + Stripe site with 22 planted problems, 3 false-alarm traps and a NO_GO verdict. Instructions and the answer key are in its `EXPECTED.md`. |

Run it in each agent you support after changing the skill, and note in the pull request
which problems were found or missed. The fixture is intentionally broken and is not meant
to build or run.
