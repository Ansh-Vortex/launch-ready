# Launch readiness report: <project name>

<!-- Written by the launch-ready skill to .launch-ready/report.md.
     The first section must be readable by someone who is not a developer. -->

Date: YYYY-MM-DD · Mode: <full / quick / incremental / post-deploy / recheck> · Revision: <commit>
Rechecked: <date and check IDs of each recheck, with the verdict before and after; or "no">
Checked by: <agent and model> · Target: <local / staging URL / production URL>

## Summary (plain language)

**Safe to launch? <Yes / Yes, with conditions / No / Not enough information>**

<2-5 short sentences a non-developer understands. Example:
"Not yet. Two serious problems must be fixed first: any logged-in user can see other
customers' orders, and a payment key is visible to anyone who opens the site. Everything
else is minor. Three things need you personally: publishing the Google login screen, a test
restore of the backups, and rotating the payment key.">

Biggest risks:
1. <plain sentence>
2. <plain sentence>

What you need to do yourself: <short list or "nothing">

## Verdict

- Decision: GO / CONDITIONAL_GO / NO_GO / INSUFFICIENT_EVIDENCE
- Reason: <one or two sentences, citing finding IDs>
- Conditions (for CONDITIONAL_GO): <what must happen, by whom, by when>

## Coverage

| | Applicable | Checked | Pass | Fail | Fixed & verified | Not tested | Blocked | Accepted |
|---|---|---|---|---|---|---|---|---|
| Baseline | | | | | | | | |
| All checks | | | | | | | | |

Attack surface: <N> entry points and <N> data stores reviewed, <N> with findings. The full
table is in `progress.md`.

Not applicable: <sections and one-line reasons, or "see project.md">

## Findings

Ordered CRITICAL, HIGH, MEDIUM, LOW, INFORMATIONAL.

### F-001 <short title> — CRITICAL (confidence HIGH)
- Check: [018.01]
- Where: <file:line / URL / setting>
- Problem: <plain sentence>
- Evidence: <command and relevant output, or code excerpt; secrets redacted>
- Fix: <what to change>
- Status: open / fixed and verified / fix failed / accepted risk (by, until)

## Could not be checked

| Check | Status | Why | Needs |
|---|---|---|---|
| | NOT_TESTED / BLOCKED | e.g. headers can only be read on a deployed site | e.g. staging URL / access: Cloudflare / tool: browser / approval: <action> |

To finish them, give the agent what each group needs and ask for a recheck. One line per
missing input, listing the checks waiting on it:

- Staging URL (021.10, 090.01, 090.02): `Recheck launch-ready with the staging URL https://<staging-url>`
- <next input> (<check IDs>): `Recheck launch-ready <check IDs> with <what to give>`

Only these checks run again; every other result is kept. If the code changes before the
recheck, it runs as an incremental audit instead.

## Human actions (only you can do these)

| ID | Action | Why it matters | Where |
|---|---|---|---|
| H-1 | | | |

## Fixes made in this run

| Finding | Files changed | Change | Verified by |
|---|---|---|---|
| | | | |

## Stack and context

<one paragraph from project.md: what the project is, stack, hosting, features>

## Next steps

1. <ordered list of what to do before launch>
2. <then the launch plan in launch-plan.md>
