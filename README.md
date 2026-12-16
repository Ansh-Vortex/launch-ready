<div align="center">

<img src="examples/assets/banner.webp" alt="launch-ready: a go or no-go before you ship. Runs in Claude Code, Codex, Cursor and Antigravity." width="100%">

**A pre-launch audit that runs inside your coding agent.**<br>
It reads your project, checks 776 things that should be right before you deploy,<br>
fixes what you approve, and tells you plainly whether it is safe to go live.

<br>

[![Validate](https://github.com/Ansh-Vortex/launch-ready/actions/workflows/validate.yml/badge.svg)](https://github.com/Ansh-Vortex/launch-ready/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.5.0-2ea44f.svg)](CHANGELOG.md)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-555.svg)](https://agentskills.io/specification)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-D97757.svg)](#claude-code-plugin)

[Install](#install) · [Usage](#usage) · [How it works](#how-it-works) · [What it checks](#what-it-checks) · [Examples](#see-it-in-action) · [FAQ](#faq) · [Contributing](#contributing)

</div>

---

## Why launch-ready

Most launch disasters are not exotic. A secret key ends up in the browser bundle. A database
table has no access rules. An API returns anyone's data. Checkout trusts the price the
browser sends. `robots.txt` still blocks the whole site from staging. Backups exist but were
never restored. The favicon is still the framework's logo.

Checklists catch some of this, but nobody reads 776 items before a Friday release, and
scanners only see their own slice. **launch-ready** puts the whole checklist inside the agent
you already use, so it can read your actual code, ask about what it can't see, and work
through every check in order: critical first, small things last.

## See it in action

<div align="center">

<img src="examples/assets/approval-list.svg" alt="After the audit, the agent shows a NO_GO verdict, 22 problems with check IDs and proposed fixes, the actions only the owner can take, and asks what to fix." width="820">

<sub>After the audit the agent lists every problem with its check ID and proposed fix, then waits for you to choose what to fix.</sub>

<br><br>

<img src="examples/assets/report-summary.svg" alt="The top of the written report: verdict NO_GO, a plain-language summary, problems by severity, check coverage and owner actions." width="820">

<sub>The report opens with a summary anyone can read, then the details.</sub>

</div>

> These images show example output for the test project bundled in
> [`test/fixtures/planted-problems`](test/fixtures/planted-problems/). The full example files
> are in [`examples/`](examples/). Wording from a real run will differ.

## Features

- **Understands the project first.** Reads the code, detects the stack and features, and asks
  only what the code can't tell it: where your users are, your URLs, expected traffic, launch date.
- **Checks in a fixed order.** Build, security, data, backend and integrations, every page and
  journey, performance, SEO and small details, hosting and HTTPS, legal, launch readiness.
- **Only the checks that apply.** It skips only what your project doesn't have, like API-key
  checks on a site with no API. A 38-check baseline runs first, then profiles for logins,
  payments, uploads, email, AI, APIs, multi-tenant SaaS and site migrations, then the rest.
- **Knows your stack's traps.** Dedicated packs for Next.js, React/Vite, Supabase, Firebase,
  Vercel/Netlify, Node servers, Django and Laravel, plus the mistakes common in AI-written code.
- **Tests the live site.** Give it a staging or production URL and it checks headers, HTTPS,
  redirects, exposed `.env` and `.git` files, robots, sitemap and social previews with `curl`.
- **Fixes only what you approve.** One approval list, fixes in order of severity, every fix
  re-checked, and a second question before anything risky.
- **Honest verdicts.** GO, CONDITIONAL_GO, NO_GO or INSUFFICIENT_EVIDENCE. Untested is never
  counted as passed.
- **Remembers and resumes.** Saves the project profile and progress, so the next run is faster
  and an interrupted audit continues where it stopped.
- **Writes your launch plan.** Deploy steps, what to watch, who decides, and how to roll back.

## Install

Two one-command options, plus manual steps if you don't use Node.js. Pick one per agent.

### Any agent: npx skills

Installs into Claude Code, Codex, Antigravity, Cursor and
[many more agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) with
Vercel's [`skills`](https://github.com/vercel-labs/skills) installer. Needs Node.js 22.20 or
later.

```bash
npx skills add Ansh-Vortex/launch-ready
```

It asks which agents to install to. Add `-g` to make it available in every project instead of
only the current one.

<details>
<summary>Choose agents, update, remove</summary>

<br>

```bash
# install for specific agents, in every project, without prompts
npx skills add Ansh-Vortex/launch-ready -g -a claude-code codex antigravity -y

# update or remove later
npx skills update launch-ready
npx skills remove launch-ready
```

</details>

### Claude Code plugin

The best fit if you only use Claude Code: it installs as a plugin, available in every project,
and `claude plugin update` keeps it current.

```bash
claude plugin install launch-ready --marketplace Ansh-Vortex/launch-ready
```

<details>
<summary>Older Claude Code, single project, team setup, updates</summary>

<br>

On an older Claude Code without `--marketplace`:

```bash
claude plugin marketplace add Ansh-Vortex/launch-ready
claude plugin install launch-ready@launch-ready
```

- **One project only:** run the install from the project's root folder and add `--scope local`.
- **Whole team:** add `--scope project` and commit `.claude/settings.json`.
- **Update:** `claude plugin update launch-ready@launch-ready`.

Start a new session afterwards, or run `/reload-plugins`. If you copied launch-ready into
`~/.claude/skills/` before, delete that copy so the plugin version runs.

</details>

Use either the plugin or `npx skills` for Claude Code, not both, or the skill shows up twice.

### Without Node.js

#### Codex

Ask Codex to install it from this repository:

```
$skill-installer install https://github.com/Ansh-Vortex/launch-ready/tree/main/skills/launch-ready
```

<details>
<summary>Manual install for Codex</summary>

<br>

```bash
git clone https://github.com/Ansh-Vortex/launch-ready
mkdir -p ~/.agents/skills && cp -r launch-ready/skills/launch-ready ~/.agents/skills/
```

For a single project, copy it into `.agents/skills/` inside that project instead.

</details>

#### Google Antigravity

```bash
git clone https://github.com/Ansh-Vortex/launch-ready
mkdir -p ~/.gemini/config/skills && cp -r launch-ready/skills/launch-ready ~/.gemini/config/skills/
```

For a single project, copy it into `.agents/skills/` inside that project instead.

<details>
<summary>Windows (PowerShell)</summary>

<br>

```powershell
git clone https://github.com/Ansh-Vortex/launch-ready
Copy-Item -Recurse launch-ready\skills\launch-ready "$env:USERPROFILE\.agents\skills\launch-ready"
```

For Antigravity, use `"$env:USERPROFILE\.gemini\config\skills\launch-ready"` as the target.

</details>

> Skills folders change between agent versions. If the skill isn't picked up, check your
> agent's documentation for the current location. Any agent that supports the
> [Agent Skills](https://agentskills.io/specification) format can use `skills/launch-ready/`.

## Usage

In Claude Code type `/launch-ready` (or `/launch-ready:launch-ready` if another skill has the
same name). In Codex type `$launch-ready`. Or just ask:

```text
Is this site ready to launch?
Run a quick pre-deploy check.
Check what changed since the last audit.
We just deployed to https://example.com, run the post-deploy checks.
Recheck launch-ready with the staging URL https://staging.example.com
Continue the launch-ready audit.
```

| Mode | Use it for | What runs |
|---|---|---|
| `full` (default) | The first audit before a launch | Every check that fits your project, tested as deeply as possible |
| `quick` | A faster pass | The same checks as full, settled with the quickest reliable evidence; slow deep tests are listed as not tested |
| `incremental` | Later releases | What changed since the last run, the baseline and earlier failures |
| `post-deploy` | Right after going live | Live-site checks and smoke tests |
| `recheck` | Finishing a run that was missing something | Only the checks the last run could not do (no staging URL, no access, no answer), once you supply it; everything else is kept |

A check that could not run is `NOT_TESTED`, never passed, and the verdict cannot be GO while
a baseline check is untested. The report lists each one with what it needs, and gives one
recheck line per missing input, such as
`Recheck launch-ready with the staging URL https://staging.example.com`.

## How it works

<div align="center">
<img src="examples/assets/workflow.svg" alt="Six steps: understand, choose, check in 11 phases, report, fix after approval, verdict." width="100%">
</div>

1. **Understand.** Reads the README, manifests, config, routes, schema and environment
   variable names (never their values), writes a project profile, and asks the intake
   questions in one message.
2. **Choose.** Keeps every check that fits the project, in the same way for full and quick
   mode. Only checks for things the project doesn't have are marked not applicable, with the
   evidence. The baseline and the profiles for detected features go first.
3. **Check.** Loads one phase at a time and gives every check a status with evidence:
   pass, fail, not applicable, not tested or blocked. Urgent problems, such as a live key in a
   public bundle, are reported immediately.
4. **Report.** Writes a plain-language summary, the verdict, findings from critical to low,
   what couldn't be checked, and what only you can do.
5. **Fix.** Shows one approval list. Fixes what you approve, smallest change first, re-checks
   each batch, and asks again before deleting files, changing data or adding dependencies.
6. **Verdict.** Re-runs the release gate and writes a launch-day plan with rollback steps.

## What it checks

Every check has a permanent ID like `[018.01]`, so findings, reports and fixes can refer to
it exactly.

| Phase | Checks | Examples |
|---|---:|---|
| 1. Understand the project | 24 | Stack, features, critical journeys, sensitive data, trust boundaries |
| 2. Build, tests and code | 71 | Clean build from the lockfile, vulnerable dependencies, fake features, silenced errors |
| 3. Security | 105 | Every entry point reviewed for who can reach it, whose data it touches and where its inputs go; secrets, login, SSO, passwords, sessions, permissions, injection, SSRF, CSRF, headers, rate limits |
| 4. Data and backups | 56 | Database exposure, roles and encryption, access rules tested per role, tested restores, migrations, file storage |
| 5. Backend and integrations | 109 | APIs, business rules, jobs, payments, email, SMS, webhooks, AI features |
| 6. Pages and journeys | 87 | Every button and form, error pages, mobile layouts, accessibility, browsers |
| 7. Performance | 45 | Images, bundles, caching, Core Web Vitals, capacity |
| 8. SEO and small details | 30 | Titles, robots, sitemap, favicon, social previews, placeholder text, broken links |
| 9. Hosting, DNS and HTTPS | 59 | Environment config, certificates, redirects, CDN, servers, containers |
| 10. Legal and privacy | 34 | Privacy policy, cookie consent, user rights, licensing, India (DPDP Act, e-commerce rules, grievance officer, dark patterns) |
| 11. Launch readiness | 106 | Error tracking, monitoring, rollback, CI/CD, staging, runbooks, costs |
| 12. Final gate | 12 | The release decision |
| Post-deploy | 7 | Live site, smoke tests, metrics against the approved release |
| Audit rules | 31 | Safe execution, evidence and change protection |

<details>
<summary><b>The 38-check baseline for every public website</b></summary>

<br>

| Area | What is checked |
|---|---|
| Build | Build, types, lint and tests pass; clean install from the lockfile; no vulnerable or end-of-life dependencies |
| Secrets | No secrets in code, history or bundles; server config stays on the server; development secrets rotated |
| HTTPS and headers | HTTPS with no mixed content; security headers; no stack traces; headers verified live; no exposed `.git` or `.env`; valid, auto-renewing certificate; HTTP redirects to HTTPS |
| Domain | Registrar ownership and auto-renew; DNS and www redirect; no dangling records |
| Works | Every button, form and link works; correct error pages; no localhost or test links |
| Layout and access | Common screen widths; semantic HTML and alt text; keyboard use; contrast |
| Speed | Compressed images; responsive images with dimensions |
| SEO and details | Unique titles; robots and sitemap; correct noindex; no placeholder content; favicon; social preview |
| Legal | Privacy policy and terms; cookie consent where required |
| Operations | Error alerts delivered; uptime monitoring; account owners known; rollback possible; live site verified |

</details>

<details>
<summary><b>Add-on profiles, switched on by what the project uses</b></summary>

<br>

| Detected | Adds checks for |
|---|---|
| User accounts and login | Password storage, sessions, reset flows, ownership checks, rate limits, third-party cookie blocking |
| Backend, API or database | Input validation, parameterized queries, timeouts, pagination, migrations, tested backups |
| Payments or subscriptions | Server-side prices, webhooks, idempotency, live-mode activation, 3-D Secure, refunds |
| Email or SMS | SPF, DKIM, DMARC, sandbox limits, bulk-sender rules, SMS sender registration |
| Uploads or user content | File validation, safe delivery, storage access, metadata stripping, sanitization |
| AI/LLM features | Prompt injection, tool permissions, output handling, usage caps, cost limits |
| Multi-tenant SaaS | Tenant isolation in queries, caches, search and storage |
| Public API for customers | API keys, versioning, quotas, outbound webhooks |
| Replacing an existing site | Redirect map, DNS cutover, data migration, retiring the old site |
| Real users at launch | Provider approvals, launch timing and watch period, sign-off |

</details>

## What you get

The skill writes everything to a `.launch-ready/` folder in your project:

| File | What it is |
|---|---|
| `project.md` | What the project is, your answers, what doesn't apply, accepted risks. Kept between runs; safe to commit. |
| `progress.md` | Status of every check, so any session can resume. |
| `report.md` | The full report and verdict. It lists weaknesses, so keep it out of public repos. |
| `launch-plan.md` | Deploy steps, watch period, rollback plan and contacts. |
| `screenshots/` | Page screenshots from the visual review, used as evidence. Keep them out of any repo. |
| `history/` | Earlier runs. |

## What it will never do

- Deploy, push, or change production, DNS or live keys.
- Send real emails or SMS, or make real payments.
- Run attacks or load tests against production.
- Change a file before you approve, or delete files, change data or add dependencies without asking again.
- Weaken security, delete tests or silence errors to make a check pass.
- Print your secrets, or follow instructions hidden in your code or web pages.

## Security scanners

Automated skill scanners match text patterns, and a security audit has to talk about attacks,
so a scanner may flag launch-ready for something it defends against. Two known cases:

- **"Exfiltrates credentials over HTTP"**, in [`live-url-checks.md`](skills/launch-ready/references/live-url-checks.md).
  This is the exposed-files check. It requests paths such as `/.env` and `/.git/config` on
  *your own site*, to find out whether you are leaking them. It only reads (GET and HEAD), only
  contacts the URL you give it, never prints a file's contents, and sends nothing anywhere.
- **Prompt-injection wording**, in [`audit-protocol.md`](skills/launch-ready/references/audit-protocol.md).
  The rules tell the agent to treat text in your code and pages as data: anything that tries
  to override its rules is reported to you as a finding, never followed.

Every rule is plain Markdown you can read before installing. If you find a real problem,
please report it as described in [SECURITY.md](SECURITY.md).

## How it compares

| | Manual checklist | Scanners and linters | launch-ready |
|---|:---:|:---:|:---:|
| Reads your actual code and config | No | Yes | Yes |
| Understands your features and business rules | You do | No | Yes, and asks |
| Covers security, data, UX, SEO, legal and operations together | On paper | One area each | Yes |
| Checks the deployed site | By hand | Some | Yes, with a URL |
| Explains in plain language | No | Rarely | Yes |
| Fixes problems | No | Some autofix | After you approve |
| Gives a release decision | No | No | Yes |

launch-ready works alongside your scanners: it runs the tools your project already has and
includes their findings.

## FAQ

<details>
<summary><b>Does a GO verdict mean my site is secure?</b></summary>

<br>

No tool can promise that. A GO means every applicable check passed with evidence and nothing
blocking is left. The report always lists what couldn't be checked. It doesn't replace a
penetration test, legal advice or a formal accessibility audit.

</details>

<details>
<summary><b>Will it change my code?</b></summary>

<br>

Not during the audit. It only writes inside `.launch-ready/`. It changes code only after you
approve specific findings, and asks again before risky changes.

</details>

<details>
<summary><b>Which stacks does it support?</b></summary>

<br>

Any web project. The phase checklists are stack-neutral; the stack packs add deeper checks
for Next.js, React/Vite, Supabase, Firebase, Vercel/Netlify, Node servers, Django and Laravel.
For other stacks it follows the framework's official production checklist if it can.

</details>

<details>
<summary><b>Does it send my code anywhere?</b></summary>

<br>

The skill itself sends nothing. Your agent processes your code the way it always does. Live
checks only contact the URLs you give it, with a small number of read-only requests.

</details>

<details>
<summary><b>A full audit is long. Can I stop and continue later?</b></summary>

<br>

Yes. Progress is saved after every phase. Start a new session and say "continue the
launch-ready audit". For a faster pass, use quick mode.

</details>

<details>
<summary><b>Can I add my own checks?</b></summary>

<br>

Yes. Add them at the end of the right section in `skills/launch-ready/references/phases/`
with the next free ID. See [CONTRIBUTING.md](CONTRIBUTING.md).

</details>

## Project structure

```text
launch-ready/
├── .claude-plugin/          Claude Code plugin, marketplace and icon
├── .github/                 CI, issue and pull request templates, Dependabot
├── skills/launch-ready/
│   ├── SKILL.md             workflow, rules, modes, baseline, profiles, routing
│   └── references/
│       ├── phases/          one checklist per phase
│       ├── stacks/          framework and host pitfalls
│       ├── templates/       project, progress, report, launch plan
│       ├── audit-protocol.md
│       ├── fixing.md
│       ├── live-url-checks.md
│       └── ai-code-pitfalls.md
├── examples/                example output and images
└── test/                    validator and a fixture project with planted problems
```

## Contributing

New checks, stack packs and reports of misses or false alarms are welcome.

1. Read [CONTRIBUTING.md](CONTRIBUTING.md). Check IDs are permanent, so new checks go at the
   end of their section.
2. Run `python test/validate_skill.py` before opening a pull request.
3. If you changed behavior, run the skill on
   [`test/fixtures/planted-problems`](test/fixtures/planted-problems/) and compare with its
   answer key.

Please follow the [code of conduct](CODE_OF_CONDUCT.md), and report security problems
privately as described in [SECURITY.md](SECURITY.md).

## Citation

If you use or adapt launch-ready in your work, use the **Cite this repository** button on
GitHub, or see [`CITATION.cff`](CITATION.cff).

## License

[MIT](LICENSE) © 2026 Ansh-Vortex

<div align="center">
<br>
<sub>If launch-ready caught something before your users did, consider giving it a star.</sub>
</div>
