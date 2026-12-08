# Post-deploy verification

Run after the site is live. Uses the live URL; read-only unless the user approves test actions.

How to work this phase:
- Run references/live-url-checks.md against the production URL.
- Smoke-test the critical journeys with a test account the user provides. Never use real customer accounts.
- Compare the live version with the approved release candidate.
- If anything critical fails, stop and tell the user; do not roll back without their approval.

Record a status for every check of every applicable section in the progress file:
PASS, FAIL, FIXED_VERIFIED, NOT_APPLICABLE (with reason), NOT_TESTED (with reason), BLOCKED or ACCEPTED_RISK.
Baseline checks (SKILL.md) inside this phase are done first.

## 120. Post-deployment verification

Applies when: always.

- [120.01] Verify actual live site, domain redirects, HTTPS, certificates, public/protected pages and routing.
- [120.02] Authorized smoke tests for signup/login/logout/reset, DB reads/writes, uploads/downloads and critical workflows.
- [120.03] Verify payments/webhooks/emails/notifications/integrations only with safe test arrangements and permissions.
- [120.04] Verify console, backend logs, DB/worker health, latency/error rates, CPU/memory and cache/CDN behavior.
- [120.05] Verify security headers, analytics, search indexing settings, uptime and alert delivery.
- [120.06] Compare actual release artifact/version and observed metrics with approved candidate/baseline.
- [120.07] Clean test data; escalate or follow approved rollback policy if release gates fail.
