# Audit progress

<!-- Written by the launch-ready skill to .launch-ready/progress.md.
     Updated at the end of every phase so any session can resume. -->

- Run started: YYYY-MM-DD
- Mode: full / quick / incremental / post-deploy / recheck
- Source revision: <git commit or "no git"> | Uncommitted changes: yes/no
- Target URL(s): <staging / production / none>
- Agent and model: <e.g. Claude Code, Codex, Antigravity>
- Current step: <e.g. Phase 5>
- Status: in progress / report written / fixing / finished

## Phases

| Phase | Status | Findings (C/H/M/L) | Notes |
|---|---|---|---|
| 1 Understand the project | | | |
| 2 Build and code | | | |
| 3 Security | | | |
| 4 Data | | | |
| 5 Backend and integrations | | | |
| 6 Frontend and journeys | | | |
| 7 Performance | | | |
| 8 SEO, content, branding | | | |
| 9 Infrastructure | | | |
| 10 Legal and privacy | | | |
| 11 Launch readiness | | | |
| 12 Final gate | | | |

## Check results

One row per applicable check. NOT_APPLICABLE sections are listed once in `project.md`,
not here. Evidence: the command, file:line or URL, kept short. Needs: filled for NOT_TESTED
and BLOCKED rows only, in the forms listed in `audit-protocol.md`.

| Check | Status | Evidence / reason | Needs | Finding |
|---|---|---|---|---|
| 119.01 | | | | |

## Rechecks

One line per recheck: date, revision, the checks rerun, what was supplied, and the verdict
before and after. Or "none".

## Attack surface

One row per entry point and per data store (Phase 3 attack-surface review). Every one gets
a row; nothing is skipped as "probably fine".

| Entry point or store | Who can reach it | Data it touches | Inputs and where they go | Result |
|---|---|---|---|---|
| e.g. GET /api/bookings/[id] | anyone (no auth check) | bookings: names, phones, notes | id -> database query | FAIL: F-004 (018.01, 016.02) |

## Findings

| ID | Checks | Severity | Confidence | Type | Location | Problem | Proposed fix | State |
|---|---|---|---|---|---|---|---|---|
| F-001 | | | | code / human / decision | | | | open / approved / fixed-verified / failed / accepted |

## Human actions

| ID | What the user must do | Why | Check |
|---|---|---|---|
| H-1 | | | |

## Commands run

| Command | Directory | Exit code | Notes |
|---|---|---|---|
| | | | |
