# Phase 9: Hosting, configuration, domain and HTTPS

Where the site runs. Many of these checks need a deployed URL: run references/live-url-checks.md against staging (and production for post-deploy).

How to work this phase:
- Compare the environment variables the code needs with what is documented for each environment.
- Domain, registrar, DNS and provider dashboards usually need the user: list what you could not see as human actions.
- Never change DNS, hosting settings or production configuration.

Record a status for every check of every applicable section in the progress file:
PASS, FAIL, FIXED_VERIFIED, NOT_APPLICABLE (with reason), NOT_TESTED (with reason), BLOCKED or ACCEPTED_RISK.
Baseline checks (SKILL.md) inside this phase are done first.

## 092. Environment and configuration management

Applies when: always.

- [092.01] Distinct dev/test/staging/production environments, credentials, databases and storage namespaces.
- [092.02] Correct URLs, environment-specific logging, required config schema and safe defaults.
- [092.03] Prevent debug flags, seed data and accidental staging access to production.
- [092.04] Detect configuration drift; compare intended vs actual deployed configuration without leaking secrets.
- [092.05] Document configuration variables, ownership, rotation and deployment-time overrides.

## 085. Hosting and runtime configuration

Applies when: always.

- [085.01] Verify provider, region, runtime version, production flags and environment configuration.
- [085.02] CPU, memory, disk, bandwidth, request duration, concurrency and platform quotas/free-tier restrictions.
- [085.03] Persistent vs ephemeral storage, health checks, restarts, supervision and graceful shutdown.
- [085.04] Reverse proxy, load balancing and autoscaling where justified; verify outbound service access.
- [085.05] Database/application regional alignment, serverless cold starts and execution limits.
- [085.06] Disable public development services and undocumented debug endpoints.

## 094. Deployment infrastructure and platform-specific behavior

Applies when: the project deploys to a managed platform (Vercel, Netlify, Cloudflare, Firebase, etc.).

- [094.01] Check platform-specific limits: Vercel/Netlify/Cloudflare-style serverless/edge, traditional servers or containers.
- [094.02] Verify routing/rewrites, build output directories, runtime APIs, cron limits and persistent connection support.
- [094.03] Verify environment variables at build vs runtime, preview deployment security and custom domain configuration.
- [094.04] Review platform-specific caching, cold starts, database connections and regional constraints.
- [094.05] Verify quotas, scaling and provider-specific deployment/rollback procedures using current official documentation when needed.

## 089. DNS and domain

Applies when: always.

- [089.01] Registrar ownership, MFA, transfer lock, auto-renewal and expiration alerts.
- [089.02] Nameservers, A/AAAA/CNAME/MX/TXT records, TTLs, apex/www and canonical redirects.
- [089.03] DNSSEC and CAA where appropriate; check DNS resolution from relevant networks.
- [089.04] Verify IPv4/IPv6 where configured; check dangling records and subdomain takeover exposure.
- [089.05] Verify email DNS and custom-domain ownership validation if applicable.

## 090. TLS and HTTPS

Applies when: always.

- [090.01] Valid certificate, hostname coverage, chain, automatic renewal and expiry monitoring.
- [090.02] Secure protocols/ciphers appropriate to clients, HTTP-to-HTTPS redirects and no mixed content.
- [090.03] Verify all app/API/asset endpoints and encrypted proxy-to-origin connections.
- [090.04] HSTS only after verification; assess includeSubDomains and preload implications separately.
- [090.05] Verify deployed TLS behavior and certificate renewal process.

## 091. CDN, WAF and network protection

Applies when: the project uses a CDN, WAF or proxy (e.g. Cloudflare).

- [091.01] CDN caching, cache keys, exclusions, compression and purge behavior.
- [091.02] WAF/DDoS/bot protection where needed, monitor false positives and do not substitute for application fixes.
- [091.03] Origin restrictions, trusted proxy configuration, client IP forwarding and spoofed header protection.
- [091.04] WebSocket/SSE, upload/download size, request limits and regional asset delivery.
- [091.05] Verify private data isolation, direct origin behavior and CDN outage/fallback scenarios.

## 093. Availability and reliability engineering

Applies when: always.

- [093.01] Define critical services/dependencies, availability/latency SLOs and error budgets where justified.
- [093.02] Health/readiness endpoints with minimal sensitive exposure and correct dependency semantics.
- [093.03] Graceful degradation, failure isolation, bounded retries, circuit breakers and backpressure.
- [093.04] Prevent cascading failures, retry storms and unbounded queues.
- [093.05] Verify dependency timeouts, partial outages, restart recovery and database reconnection.
- [093.06] Review redundancy, failover and recovery needs proportionate to actual business risk.

## 086. VPS and operating system hardening

Applies when: the project runs on a VPS or self-managed server.

- [086.01] Supported OS, updates, security patches, firewall and persistent network rules.
- [086.02] SSH key authentication; verify key access before disabling passwords; restrict root login.
- [086.03] Least-privilege service accounts, non-root application processes and filesystem permissions.
- [086.04] Restrict unnecessary ports/services, database ports and administrative interfaces.
- [086.05] Time synchronization, process supervision, restart behavior, log rotation and resource limits.
- [086.06] Monitor disk/system health; verify application and firewall behavior after authorized reboot testing.

## 087. Containers and orchestration

Applies when: the project uses Docker or Kubernetes.

- [087.01] Trusted minimal base images, pinned versions/digests, image/Dockerfile scans and multi-stage builds where useful.
- [087.02] Remove unnecessary build dependencies, avoid root/privileged containers, restrict capabilities and mounts.
- [087.03] No secrets in image layers/build args; appropriate .dockerignore and read-only filesystems where feasible.
- [087.04] Startup/readiness/liveness probes, resource requests/limits, restart policy and graceful termination.
- [087.05] Persistent volumes, secure networking, Kubernetes RBAC/network policies/secrets where applicable.
- [087.06] Verify artifact digest, registry access, container rollout and rollback.

## 088. Infrastructure as code and cloud security

Applies when: the project uses cloud accounts or infrastructure as code.

- [088.01] Version-controlled IaC, validation, scans, plans, reproducibility and drift detection.
- [088.02] Review IAM, public exposure, network segmentation, storage ACLs, encryption and logging.
- [088.03] Protect state files and credentials, isolate environments, review planned destructive changes.
- [088.04] Review cloud account ownership, MFA, recovery access, service account scopes and workload identities.
- [088.05] Document infrastructure recovery; prevent unintended resource creation, deletion and cost increases.

## 095. Disaster recovery and provider continuity

Applies when: always.

- [095.01] Identify single points of failure, regional/provider dependencies and critical recovery paths.
- [095.02] Document failure scenarios, alternative service options, recovery ownership and escalation.
- [095.03] Test backup restore, failover and critical service recovery in safe environments.
- [095.04] Verify exports, configuration recovery, domain/credential ownership and access to emergency runbooks.
- [095.05] Evaluate vendor lock-in and feasible migration; do not require multi-region deployment without a justified need.
