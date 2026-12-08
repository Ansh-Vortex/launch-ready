# Changelog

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
