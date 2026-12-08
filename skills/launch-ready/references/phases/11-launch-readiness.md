# Phase 11: Monitoring, release process and launch readiness

Can the team see problems, react to them and undo a bad release?

How to work this phase:
- Confirm error tracking and uptime monitoring exist and actually alert someone.
- Confirm there is a working way to roll back to the previous version.
- At the end of this phase, write the project-specific launch plan from references/templates/launch-plan.md.

Record a status for every check of every applicable section in the progress file:
PASS, FAIL, FIXED_VERIFIED, NOT_APPLICABLE (with reason), NOT_TESTED (with reason), BLOCKED or ACCEPTED_RISK.
Baseline checks (SKILL.md) inside this phase are done first.

## 102. Error tracking

Applies when: always.

- [102.01] Frontend, backend, database, worker and external API errors; unhandled exceptions/rejections.
- [102.02] Group/deduplicate, classify severity, tag release/environment and control sampling.
- [102.03] Secure source map handling, sensitive data redaction and alert routing.
- [102.04] Verify an authorized test error is actually delivered and critical notification reaches the operator.

## 103. Infrastructure and service monitoring

Applies when: always.

- [103.01] CPU, memory, disk, network, DB health/connections, API latency, throughput and error rate.
- [103.02] Uptime, queues, cache, certificate/domain expiration, costs, user concurrency and storage growth.
- [103.03] Dependency health, external service quotas and scheduled job execution.
- [103.04] Metrics, dashboards, synthetic checks, real-user monitoring and tracing where useful.
- [103.05] Thresholds tied to SLOs, escalation, alert deduplication and noise reduction.
- [103.06] Verify detection of representative failures and actual delivery of notifications.

## 101. Application logging

Applies when: always.

- [101.01] Structured logs, consistent levels/timestamps, request and correlation IDs.
- [101.02] Auth, authorization failures, admin/security/payment/DB/API/worker/deploy events as applicable.
- [101.03] Retention, rotation, access controls, centralized collection where warranted and tamper protection for audit logs.
- [101.04] Prevent log injection and leakage of passwords, tokens, keys, payment details or unnecessary personal data.
- [101.05] Review logging overhead, sampling and costs; make logs useful for diagnosing incidents.

## 113. Rollback and recovery

Applies when: always.

- [113.01] Preserve previous stable artifact and configuration; document and test rollback procedures.
- [113.02] Verify schema/data compatibility with old and new releases; prepare forward-fix where rollback is unsafe.
- [113.03] Avoid irreversible migrations without tested recovery and explicit approval.
- [113.04] Define rollback authority, triggers, monitoring and verification after rollback.
- [113.05] Prepare maintenance mode and safe handling of partially deployed versions.

## 112. Deployment strategy

Applies when: always.

- [112.01] Document commands, prerequisites, order, owners and maintenance/communication plan.
- [112.02] Versioned releases, feature flags and gradual/canary/blue-green releases where appropriate.
- [112.03] Verify graceful shutdown, connection draining, in-flight request/job handling and migration compatibility.
- [112.04] Define health/latency/error gates, release failure conditions and rollback triggers.
- [112.05] Do not deploy automatically simply because audit is complete; require authorized release action.
- [112.06] Domain/host cutover: lower DNS TTLs in advance, plan the switch window, verify old and new origins during propagation and keep the old environment recoverable until cutover is confirmed.
- [112.07] Schedule launch outside peak traffic and when the team is available (avoid end-of-week launches); define a hypercare window (e.g., first 24-72 hours) with named people watching dashboards, alerts and support.

## 109. CI/CD pipeline

Applies when: always.

- [109.01] Locked dependency install, formatting, lint, type check, unit/integration/E2E and production build.
- [109.02] Secret, dependency, static security, container and infrastructure scans where applicable.
- [109.03] Artifact versioning/digest/provenance, deploy credential protection and least-privilege CI permissions.
- [109.04] Pin trusted CI actions, isolate untrusted pull requests, avoid exposing secrets to untrusted builds.
- [109.05] Staging deploy, smoke tests, release approval, concurrency protection and failure notifications.
- [109.06] Deployment audit logs, post-deploy verification and safe rollback mechanisms.
- [109.07] Verify required jobs genuinely run and failures cannot be silently ignored.

## 111. Staging environment

Applies when: always.

- [111.01] Production-like architecture/settings proportionate to risk; isolated databases, storage and credentials.
- [111.02] Synthetic/redacted test data, sandbox payments, access protection and no search indexing.
- [111.03] Verify migrations, critical flows, integrations, monitoring and actual release candidate.
- [111.04] Conduct authorized security/performance/load/regression tests without production side effects.
- [111.05] Record differences between staging and production and their impact on verification confidence.

## 110. Build artifacts and software provenance

Applies when: always.

- [110.01] Build in clean environment with locked inputs and recorded runtime/tool versions.
- [110.02] Create immutable/versioned artifacts where supported, hashes/digests and SBOM/provenance as appropriate.
- [110.03] Scan the actual deployable artifact for secrets, dependencies and vulnerabilities.
- [110.04] Ensure tested artifact is identical to deployed artifact; document build-time configuration differences.
- [110.05] Restrict registry/artifact permissions and verify integrity during promotion.

## 115. Release approval and change management

Applies when: always.

- [115.01] Freeze or identify exact release candidate, revision, dirty state, artifact digest and deployment target.
- [115.02] Review final diff, migrations, configuration, dependencies and all changes since verification.
- [115.03] Obtain required approvals/risk acceptances; record known limitations and release notes.
- [115.04] Invalidate affected verification when code/config/artifact changes; rerun required gates.
- [115.05] Record release decision separately from actual deployment and confirm deployment authorization.
- [115.06] Obtain user acceptance sign-off from product/business owners on critical journeys; run a beta or soft launch with real users where risk justifies it.

## 108. Git repository hygiene

Applies when: always.

- [108.01] Correct .gitignore, repo structure, README, lockfiles, license, changelog and release tags.
- [108.02] No secrets, sensitive dumps, temporary files, unnecessary large artifacts or private configuration.
- [108.03] Appropriate repository access, branch protections, change review and secret/dependency scanning.
- [108.04] Preserve existing staged/unstaged/untracked user modifications.
- [108.05] Review generated files, Git LFS/submodules where applicable and reproducible checkout.

## 114. Feature flags and compatibility

Applies when: the project uses feature flags.

- [114.01] Flag inventory, defaults, owners, targeting, environment, expiration and secure administration.
- [114.02] Test enabled/disabled/failure states; authorization independent of flags.
- [114.03] Verify emergency disablement and remove stale flags with evidence.
- [114.04] Maintain API/client/DB compatibility across mixed release versions and old browser assets.

## 105. Incident response and runbooks

Applies when: always.

- [105.01] Severity levels, responsible operator, escalation and emergency contacts.
- [105.02] Runbooks for outages, compromised credentials, data loss, payment errors, abuse and rollback.
- [105.03] Communication/customer notification procedures and applicable breach reporting requirements.
- [105.04] Emergency access/recovery procedures and safe containment actions.
- [105.05] Incident timelines, post-incident review and tracked corrective actions.
- [105.06] Test alert-to-response flow and runbook accuracy where practical.

## 106. Cost optimization and financial guardrails

Applies when: always.

- [106.01] Estimate hosting, database, storage, bandwidth, CDN, messaging, API, AI, payment, monitoring and backup costs.
- [106.02] Model normal and peak usage, quota exhaustion, overage rates and automatic paid-tier upgrades.
- [106.03] Set billing alerts, spending caps where available and per-user usage quotas.
- [106.04] Protect expensive endpoints, prevent resource abuse and review idle/unneeded infrastructure.
- [106.05] Review cross-region traffic, inefficient resource allocation, logging volume and maintenance burden.
- [106.06] Verify pricing and limits against current provider documentation if relied upon; avoid invented estimates.

## 107. Operational ownership and sustainability

Applies when: always.

- [107.01] Identify owners of domain, hosting, database, repositories, credentials, integrations and monitoring.
- [107.02] Verify access recovery, MFA, emergency contacts and least-privilege operator roles.
- [107.03] Define support responsibilities, maintenance windows, incident expectations and dependency patch cadence.
- [107.04] Document resource usage, vendor lock-in, portability, retirement and cleanup of old environments.

## 104. Analytics and product monitoring

Applies when: the project uses analytics, tag managers or session replay.

- [104.01] Pageviews, acquisition, conversions, signup/checkout funnels, feature usage and retention as needed.
- [104.02] Consistent event names/schemas, deduplication, exclusion of dev/internal test traffic and accurate measurement.
- [104.03] Respect consent, privacy preferences and data minimization; avoid credentials/payment details in events.
- [104.04] Review analytics script performance, storage retention and access controls.
- [104.05] Govern tag managers (e.g., GTM): restrict publish access, review tag changes and keep injected scripts within CSP and consent rules; tags can add code after code review.
- [104.06] Session replay/heatmap tools mask all inputs and sensitive text by default and are excluded from authentication and payment pages where required.

## 116. Technical documentation

Applies when: always.

- [116.01] Project overview, architecture, stack, installation, runtime/package manager and local development.
- [116.02] Environment variables (names/examples, not secrets), database schema/migrations, API and auth/permissions.
- [116.03] Security model, third-party integrations, tests, build, deployment and configuration.
- [116.04] Backup, recovery, rollback, monitoring, troubleshooting, incident response and maintenance.
- [116.05] Known limitations, architectural decisions and update procedures; verify instructions actually work.

## 117. Developer experience

Applies when: always.

- [117.01] Reproducible setup; clear dev/build/test/lint commands and consistent scripts.
- [117.02] Safe example config and fixtures, helpful setup errors and predictable structure.
- [117.03] Document prerequisites and common issues; support intended OS/shells.
- [117.04] Remove unnecessary manual steps; ensure another developer can operate and maintain the project.

## 118. Customer support and administrative operations

Applies when: the project has customers who need support or an admin/support panel.

- [118.01] Working support email/contact form, FAQ/help center, feedback and bug reporting.
- [118.02] Abuse/vulnerability reporting, secure admin UI, account recovery, restrictions and refund/subscription workflows.
- [118.03] Authorization and audit logging of support/admin activity; minimize customer data access.
- [118.04] Incident communications, escalation and public status page where justified.
- [118.05] Verify support channels actually receive test messages within authorized scope.

## 121. Continuous maintenance

Applies when: always.

- [121.01] Schedule dependency/secret/security scans, performance/accessibility and infrastructure reviews.
- [121.02] Repeat backup restoration, credential/access reviews, costs, capacity and DB optimization.
- [121.03] Review framework/runtime support, deprecated dependencies, domain/certificate expiry and provider API changes.
- [121.04] Review technical debt, stale feature flags, documentation and incident lessons.
- [121.05] Incremental audit changed code and periodic full audit; track historical findings and quality trends.
- [121.06] Establish owners/cadence and re-verify expired risk acceptances.

## 122. Decommissioning and data portability

Applies when: always.

- [122.01] Inventory unused services, routes, environments, test accounts and obsolete integrations.
- [122.02] Plan authorized retirement, data export, deletion, retention and backup handling.
- [122.03] Revoke unused credentials, remove dangling DNS, cancel unnecessary resources and confirm billing stops.
- [122.04] Preserve required audit/financial records and document migration/recovery options.
- [122.05] After replacing a site/system: keep redirects, archive or delete old data per policy, revoke its credentials and cancel or deliberately retain its hosting and domain.
