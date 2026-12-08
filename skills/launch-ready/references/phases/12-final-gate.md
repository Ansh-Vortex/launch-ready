# Phase 12: Final release gate

Decide GO / CONDITIONAL_GO / NO_GO / INSUFFICIENT_EVIDENCE.

How to work this phase:
- Each gate below summarizes earlier phases. Mark it PASS only if every applicable check it depends on passed or was fixed and verified.
- Apply the release-decision rules in references/audit-protocol.md.
- Then write the report from references/templates/report.md.

Record a status for every check of every applicable section in the progress file:
PASS, FAIL, FIXED_VERIFIED, NOT_APPLICABLE (with reason), NOT_TESTED (with reason), BLOCKED or ACCEPTED_RISK.
Baseline checks (SKILL.md) inside this phase are done first.

## 119. Final production release gates

Applies when: always.

- [119.01] Production build, type checking, required lint and critical automated tests pass.
- [119.02] Critical journeys, authentication/authorization and tenant isolation verified.
- [119.03] No unresolved critical or unacceptable high-risk findings; secrets secured.
- [119.04] Database integrity, migrations and tested recovery where applicable.
- [119.05] Payments, external integrations, email and critical business logic verified where applicable.
- [119.06] Performance, accessibility, responsive layout and browser compatibility evaluated against project targets.
- [119.07] Production configuration, DNS/TLS and infrastructure verified to the extent accessible.
- [119.08] Monitoring, alert delivery, support and incident/rollback readiness verified.
- [119.09] Privacy/compliance obligations reviewed and required human approvals obtained.
- [119.10] Staging candidate and artifact identity verified; final diff reviewed.
- [119.11] Unresolved risks, untested gates and limitations documented; explicit release decision generated.
- [119.12] If production cannot be observed before deployment, separate pre-release readiness from post-deploy verification.
