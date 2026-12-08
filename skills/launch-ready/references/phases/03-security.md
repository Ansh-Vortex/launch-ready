# Phase 3: Security

Security problems do the most damage when missed, so they come right after the build.
Order inside this phase: secrets, then authentication and authorization, then injection and input handling, then everything else.

How to work this phase:
- Search the source, config, git history (if available) and built output for secrets. Never print a secret: show the file, line and first 4 characters only.
- For every protected route, API handler, server action and database rule, find the server-side check. A check that only exists in the UI is a finding.
- Read the stack pack for the detected stack (references/stacks/) — most real-world leaks are stack-specific (Supabase RLS, Firebase rules, NEXT_PUBLIC_/VITE_ variables).
- If an exposed live secret is found, tell the user immediately (see SKILL.md, urgent findings).
- Active testing (sending attack payloads) only against local or staging targets the user named.

Record a status for every check of every applicable section in the progress file:
PASS, FAIL, FIXED_VERIFIED, NOT_APPLICABLE (with reason), NOT_TESTED (with reason), BLOCKED or ACCEPTED_RISK.
Baseline checks (SKILL.md) inside this phase are done first.

## 019. Secrets and credentials

Applies when: always.

- [019.01] Scan hardcoded credentials, environment files, Git history, logs, artifacts, source maps, image layers and frontend bundles.
- [019.02] Verify .gitignore and sanitized .env.example; validate required configuration at startup.
- [019.03] Separate environments; least-privilege secret scopes, storage, rotation and revocation procedures.
- [019.04] Ensure server-only configuration remains server-side; avoid accidental secret exposure through public env prefixes.
- [019.05] Review CI, cloud, service-account, webhook, signing and deploy credentials.
- [019.06] Redact evidence; recommend revocation/rotation of exposed credentials without unauthorized live changes.
- [019.07] Rotate secrets exposed during development (pasted into chats, AI tools, tickets, screenshots or shared with former collaborators) and remove access for people who no longer need it before launch.

## 015. Threat modeling and attack surface

Applies when: always.

- [015.01] Inventory public/private/admin endpoints, exposed services, data stores, uploads, webhooks and third-party integrations.
- [015.02] Identify assets, attacker roles, tenant boundaries, privileged operations and abuse scenarios.
- [015.03] Review public cloud exposure, debug routes, API docs, health endpoints and unnecessary services.
- [015.04] Map findings to relevant OWASP ASVS/WSTG/API requirements and CWE where possible.
- [015.05] Perform authorized static and controlled dynamic assessment; avoid destructive exploitation.

## 017. Authentication and account security

Applies when: the project has user accounts or any login.

- [017.01] Secure registration, login, logout, email verification and account recovery.
- [017.02] Secure password hashing (e.g. Argon2id or suitable bcrypt configuration), appropriate password policy and compromised password checks.
- [017.03] Expiring single-use password reset tokens, OTP generation/expiration/attempt limits/replay protection.
- [017.04] Login/registration/reset rate limits; brute-force, credential-stuffing and account-enumeration resistance.
- [017.05] MFA/passkeys where appropriate, secure enrollment/recovery, strong administrative authentication.
- [017.06] Secure session generation, expiration, revocation, fixation prevention and rotation on login.
- [017.07] Invalidate sessions after appropriate sensitive changes; manage concurrent sessions safely.
- [017.08] Reauthenticate before sensitive account changes; verify identity before changing email/phone/MFA.
- [017.09] Secure account linking/unlinking, invitations and recovery; remove default admin credentials.
- [017.10] OAuth/OIDC: state, nonce, PKCE, strict redirect URI, issuer/audience/signature validation as applicable.
- [017.11] JWT: allowed algorithms, signing keys, expiration, issuer, audience and refresh-token handling.
- [017.12] Prevent token leakage/replay; verify revocation and key rotation behavior.

## 018. Authorization and multi-tenancy

Applies when: the project has user accounts, roles, admin areas or tenants.

- [018.01] Enforce authorization server-side on each protected operation; deny by default where appropriate.
- [018.02] Verify RBAC/ABAC, roles, permission changes, ownership and resource/field-level authorization.
- [018.03] Protect admin endpoints, background tasks, exports, search, files, webhooks and real-time subscriptions.
- [018.04] Enforce tenant isolation in queries, caches, storage paths, indexes, jobs and notifications.
- [018.05] Validate horizontal/vertical privilege boundaries using authorized multiple-role test accounts.
- [018.06] Review database-level access and row-level security where applicable.
- [018.07] Verify revocation, role changes, deleted accounts and session expiry; never rely on hidden UI controls.

## 022. Input validation and output encoding

Applies when: always.

- [022.01] Validate server-side schemas, body/query/path/header inputs, types, lengths, ranges, enums and unexpected fields.
- [022.02] Validate file content, URLs, protocols, redirect targets, Unicode normalization and canonical paths as applicable.
- [022.03] Use contextual output encoding, HTML/Markdown sanitization and safe DOM APIs.
- [022.04] Use parameterized database queries and safe command execution interfaces.
- [022.05] Reject malformed data, unexpected content types, oversized inputs and unsafe nested structures.
- [022.06] Validate client and external data even if TypeScript/types claim it is safe.

## 016. Application vulnerability assessment

Applies when: always.

- [016.01] SQL/NoSQL injection, XSS (stored/reflected/DOM), CSRF, SSRF and unsafe redirects.
- [016.02] Broken object/function/property-level authorization, IDOR and mass assignment.
- [016.03] Command/code/template/LDAP injection and unsafe eval/deserialization.
- [016.04] Path traversal, file inclusion, unsafe archive extraction and XML external entities.
- [016.05] Prototype pollution, unsafe object merging, insecure file handling and malicious content execution.
- [016.06] HTTP request smuggling, response splitting, host header injection and proxy trust risks.
- [016.07] Cache poisoning, cache deception, private data caching and stale authorization decisions.
- [016.08] Race conditions, replay, workflow abuse and business logic flaws.
- [016.09] Sensitive information disclosure, timing side channels where relevant and unsafe cryptography.
- [016.10] ReDoS, unbounded inputs, resource exhaustion and denial-of-service risks.
- [016.11] Authentication/authorization bypass, privilege escalation and cross-tenant leakage.
- [016.12] Security misconfigurations, exposed debug/admin interfaces and supply-chain risks.
- [016.13] Review GraphQL introspection exposure, batching/depth/complexity limits and resolver authorization if used.
- [016.14] Review framework-specific hazards such as unsafe server actions, rendering boundaries and middleware bypass.

## 021. HTTP/browser security

Applies when: always.

- [021.01] Enforce HTTPS, remove mixed content and review TLS settings.
- [021.02] Review CSP, nonces/hashes and third-party script restrictions; avoid unjustified unsafe-inline/eval.
- [021.03] Configure HSTS after HTTPS verification, X-Content-Type-Options, Referrer-Policy and Permissions-Policy.
- [021.04] Configure frame-ancestors/clickjacking controls and appropriate cross-origin isolation policies.
- [021.05] Restrict CORS to intended origins/methods/headers; review credentialed requests and preflights.
- [021.06] Verify Secure, HttpOnly and suitable SameSite attributes, cookie domain/path and lifetimes.
- [021.07] Review cache-control/Vary for private responses; prevent sensitive URL/referrer leakage.
- [021.08] Prevent production stack traces/debug endpoint exposure; protect source maps if sensitive.
- [021.09] Review subresource integrity where suitable, external scripts and iframe sandboxing.
- [021.10] Verify actual deployed response headers, including redirects and error responses.
- [021.11] Probe the deployed origin for exposed files and information leaks: /.git/, /.env, backup/editor files (.bak, .old, .swp, ~), source archives, directory listings, default server pages/phpinfo and version-revealing Server/X-Powered-By headers.

## 020. Cryptography and transport protection

Applies when: always.

- [020.01] Use established libraries, secure randomness, safe algorithms, appropriate key sizes and authenticated encryption.
- [020.02] Validate nonce/IV handling, prevent nonce reuse, verify signatures safely and review token entropy.
- [020.03] Secure key storage, lifecycle, rotation and revocation; avoid custom crypto.
- [020.04] Encrypt sensitive data in transit and at rest according to risk/requirements; minimize retained secrets.
- [020.05] Verify TLS certificates rather than disabling validation; review mutual TLS where applicable.

## 023. Abuse prevention and fraud resistance

Applies when: the project has forms, accounts, public APIs or costly endpoints.

- [023.01] Rate limit authentication, OTP, email, registration, recovery, uploads, APIs and expensive endpoints.
- [023.02] Per-user, tenant, IP or other appropriate quotas; handle distributed limits and trusted proxy configuration.
- [023.03] Prevent spam, automated account abuse, coupon/referral/trial abuse and entitlement manipulation.
- [023.04] Review bot protection, DDoS mitigation, request limits and safe overload behavior.
- [023.05] Prevent duplicate processing and webhook replay; detect anomalies and abuse with privacy safeguards.
- [023.06] Provide admin restrictions, abuse reports, audit trails and spending limits.
- [023.07] Verify legitimate users are not unnecessarily blocked; handle rate-limit recovery and clear errors.

## 024. File, content and browser isolation security

Applies when: users can upload files or post content.

- [024.01] Validate uploads by allowlisted content types and actual formats; treat user-generated content as untrusted.
- [024.02] Prevent executable content, unsafe SVG/HTML, archive traversal, decompression bombs and malicious previews.
- [024.03] Isolate untrusted file delivery on suitable origins; set safe Content-Disposition and content types as appropriate.
- [024.04] Enforce storage ACLs, signed URL expiry, download permissions and cross-tenant isolation.
- [024.05] Sanitize rich text, links and embedded content; review third-party iframe permissions and postMessage origin checks.

## 025. Security logging, vulnerability lifecycle and incident readiness

Applies when: always.

- [025.01] Log authentication, authorization failures, admin operations, sensitive changes and relevant abuse events without secrets.
- [025.02] Protect audit logs, define retention and ensure traceability of privileged operations.
- [025.03] Establish security reporting contact, triage ownership, remediation deadlines and disclosure procedures.
- [025.04] Track vulnerabilities, false positives, risk acceptance and expiry; re-scan after fixes.
- [025.05] Prepare credential compromise, incident containment and data breach procedures.
- [025.06] Publish /.well-known/security.txt (RFC 9116) with contact, expiry and policy link; keep it current.

## 026. Security verification

Applies when: always.

- [026.01] Perform applicable SAST, dependency/secret scanning, configuration and authorized DAST.
- [026.02] Validate confirmed findings with safe, reproducible evidence; avoid invasive tests against live systems by default.
- [026.03] Verify negative authorization tests, invalid input, session expiry, replay and tenant boundaries.
- [026.04] Test business logic invariants beyond scanner coverage; check critical fixes with regression tests.
- [026.05] Record scope, exclusions, tool versions, advisory freshness and remaining unknowns.
- [026.06] Release block unresolved critical/high risks as defined by policy; do not claim a clean scan proves security.
