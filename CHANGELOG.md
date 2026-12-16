# Changelog

## 1.5.0 — 2026-12-16

- New recheck mode: reruns only the checks the last run left NOT_TESTED or BLOCKED, once
  their missing input (a staging URL, access, a tool, an answer or an approval) is supplied.
  Every other result is kept and the verdict is decided again. If the code changed since
  the last run, it runs as an incremental audit instead, because the kept results no longer
  describe the code.
- Every NOT_TESTED or BLOCKED check now records what it needs in a fixed form (`staging URL`,
  `access: <service>`, `answer: <question>` and so on), in a new Needs column in
  `progress.md`.
- The report's "Could not be checked" section groups those checks by missing input and
  gives one recheck line for each, and the report header records every recheck with the
  verdict before and after.

## 1.4.0 — 2026-12-13

- 7 new security checks: SAML single sign-on, including XML signature wrapping (017.15);
  matching accounts by the provider's stable ID instead of the email claim, as in nOAuth
  (017.16); lookalike Unicode usernames and emails (017.17); bcrypt over joined inputs
  such as username + password, as in Okta's 52-character username bypass (017.18);
  GraphQL aliases and batching counted against rate limits (016.19); padding oracles
  (020.06); and HTTP/2 Rapid Reset and other protocol-level denial of service (023.08).
- A new India section in Phase 10 (123.01-123.08): triage of Indian law, business name and
  address disclosures and the grievance officer under the Consumer Protection (E-Commerce)
  Rules, DPDP Act notice, consent, children and retention, CERT-In log keeping and incident
  reporting, the CCPA dark-pattern guidelines, and "No. 1" claims and fake reviews.
- New add-on profile rows: SAML and social login checks for login projects, and an India
  profile. 776 checks in total.

## 1.3.1 — 2026-12-09

- The report's coverage section now summarizes the attack-surface review: how many entry
  points and data stores were reviewed and how many had findings.
- The test project's answer key explains how to score a run, says that real problems
  beyond the planted ones are correct, lists the expected attack-surface rows, and maps the
  new checks 036.09 and 016.18.

## 1.3.0 — 2026-12-09

- Phase 3 starts with an attack-surface review: every entry point (pages, API routes, server
  actions, webhooks, realtime channels, jobs, admin tools) is checked for who can reach it,
  whose data it touches, where each input goes, what it returns, how it can be abused and
  how it fails, and recorded in a new attack-surface table in `progress.md`. Every data
  store gets the same review in Phase 4.
- 11 new checks: password length and bcrypt truncation (017.13), seed accounts and
  Host-header reset links (017.14), fail-closed permission checks (018.08), less common
  injection (016.15), SSRF to private and cloud metadata addresses (016.16), CSRF and
  cross-site WebSocket hijacking (016.17), excessive data exposure (016.18), exposed
  database admin tools and data services (036.06), least-privilege TLS database
  connections (036.07), protected sensitive columns and backups (036.08), and access
  rules tested per role (036.09). 761 checks in total.
- Phase 3 suggests the scanners already available and treats their output as leads.

## 1.2.0 — 2026-12-08

- Quick mode now runs every check that fits the project, the same set as full mode, instead
  of only the baseline and add-on profiles. It is faster because it settles each check with
  the quickest reliable evidence and leaves out slow extra work (load tests, the full
  browser matrix, restore drills); checks that need that work are NOT_TESTED, never passed.
- In every mode, single checks inside an applicable section are skipped only when the project
  does not have their subject, with the evidence. Unknown is not absent.
- Phase 1 records what the project does not have in a new "Not in this project" section of
  `project.md`.

## 1.1.0 — 2026-12-08

- Phase 6 has a visual review step: open the site in a browser tool, screenshot the main
  pages at 375, 768, 1280 and 1920 px (and in dark mode), and check alignment, spacing,
  overlap, broken images, popups, sideways scrolling, layout shift and theme flashes.
  Design checks pass only after the screenshots were looked at; without a browser they are
  marked NOT_TESTED with the pages and widths for the user to check.
- Screenshots are saved in `.launch-ready/screenshots/`.

## 1.0.0 — 2026-12-08

First version.

- Workflow: understand the project, choose checks, 11 check phases, final gate, report,
  approval list, fix and verify, re-verify.
- Modes: full, quick, incremental, post-deploy. Resumable through
  `.launch-ready/progress.md`.
- Checklists generated from the Universal Production Readiness Master Specification v1.1
  (sections 001-122, stable IDs). Sections 123-134 of the specification describe how to build
  and maintain the skill itself and are not runtime checks.
- Baseline for every public website and 10 add-on profiles.
- Intake questions, project profile kept between runs.
- Live URL checks with curl for bash and PowerShell.
- AI-written code pitfalls.
- Stack packs: Next.js, React/Vite, Supabase, Firebase, Vercel/Netlify, Node servers,
  Django, Laravel.
- Report, progress, project and launch-plan templates.
- Repository: Claude Code plugin and marketplace, examples of the output, a fixture project
  with 22 planted problems and an answer key, a validation script that runs on every pull
  request, MIT license, citation file and contributing guide.
