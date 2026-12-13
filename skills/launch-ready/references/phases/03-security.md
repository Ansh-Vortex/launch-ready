# Phase 3: Security

Security problems do the most damage when missed, so they come right after the build.
Order inside this phase: secrets, then authentication and authorization, then injection and input handling, then everything else.

How to work this phase:
- Search the source, config, git history (if available) and built output for secrets. Never print a secret: show the file, line and first 4 characters only.
- For every protected route, API handler, server action and database rule, find the server-side check. A check that only exists in the UI is a finding.
- Read the stack pack for the detected stack (references/stacks/) — most real-world leaks are stack-specific (Supabase RLS, Firebase rules, NEXT_PUBLIC_/VITE_ variables).
- If an exposed live secret is found, tell the user immediately (see SKILL.md, urgent findings).
- Active testing (sending attack payloads) only against local or staging targets the user named.
- Do the attack-surface review below before working through the sections, so every entry point is covered.
- Use the scanners the project or your environment already has (for example gitleaks or trufflehog for secrets, semgrep or CodeQL for code, npm audit, pip-audit or osv-scanner for dependencies, OWASP ZAP baseline against staging). Do not install one without asking. Scanner output is a lead, not a verdict: confirm each hit in the code, and remember a clean scan proves nothing on its own (026.06).

## Attack-surface review

Go through every entry point one by one. Take the list from the route inventory in Phase 1
(001.11, 015.01): pages, API routes, server actions, GraphQL resolvers, webhooks, WebSocket
or realtime channels, background jobs fed by user data, file and image URLs, and admin or
internal tools. Then answer these for each one:

1. **Who can reach it**, and where on the server that is enforced (018.01, 018.08). "Only
   the UI hides it" is a finding.
2. **Whose data it touches.** For every ID in the path, query or body: is ownership or the
   tenant checked on the server (016.02, 018.02, 018.04)? Try the same call with another
   user's ID when you can test locally.
3. **Where each input goes.** Follow path, query, body, headers, cookies and files to the
   dangerous sinks: database query (016.01, 016.15), HTML or template (016.01, 016.03),
   shell or eval (016.03), file path (016.04), outgoing URL fetch (016.16), redirect
   (016.01), email header or log line (016.15). Check validation and size limits (022.01,
   022.05).
4. **What it returns.** Only the fields this caller may see (016.18), and no stack traces
   (021.08).
5. **How it can be abused.** Rate limits and cost (023.01, 016.10), replay and double
   submits (016.08), CSRF for cookie-authenticated changes (016.17), business rules such as
   price or quantity from the client (029.01).
6. **What happens when it fails.** Errors deny access and do not leak data (018.08).

Record one row per entry point in the attack-surface table in `progress.md`. Every entry
point gets a row; report how many there were. A finding names the entry point and the
question that failed.

Do the same for every data store in Phase 4 (database, cache, search index, file storage,
queue): who can connect, from where, with which role, whether it is encrypted, and whether
its access rules were tested per role (036.01-036.09, 040.01-040.07, 042.05).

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
- [017.13] Password length: allow at least 64 characters, cap input length before hashing (e.g. 1,024 bytes) so huge passwords cannot exhaust the server, and handle bcrypt's 72-byte limit (reject longer input or pre-hash safely) so long passwords are not silently truncated. No composition rules or forced periodic rotation (NIST SP 800-63B).
- [017.14] No seed, demo or test accounts, default passwords, master passwords or debug login routes in production. Password reset and verification links are built from a configured site URL, never from the request Host header.
- [017.15] SAML single sign-on: a maintained library verifies the signature on the exact assertion the app reads, so a second unsigned or moved assertion cannot be slipped in (XML signature wrapping); unsigned, duplicated or comment-split values are rejected; issuer, audience, Recipient/Destination, NotBefore/NotOnOrAfter and InResponseTo are checked; assertion IDs cannot be replayed; IdP-initiated login is off unless needed.
- [017.16] Identity from outside providers: accounts are matched and linked by the provider's stable subject (OIDC `sub`; Microsoft `oid` with `tid`), never by the email claim alone. An email is trusted for matching only when the provider marks it verified and is authoritative for it; multi-tenant Microsoft Entra apps can receive emails the user typed in (nOAuth).
- [017.17] Lookalike identifiers: usernames, emails and handles are normalized the same way (e.g. Unicode NFKC plus case folding, applied once so a second pass changes nothing) at sign-up, login, password reset and every uniqueness check, so two names that look the same cannot become two accounts or let one take over the other's reset (Spotify's 2013 username takeover). Public handles reject or flag confusable characters where impersonation matters.
- [017.18] No truncating hash over joined inputs: bcrypt (72-byte limit) or any truncating function never hashes a concatenation such as user ID + username + password, e.g. for a login cache key or token. A long username pushes the password out of the hashed part and any password matches (Okta's 2024 bypass with usernames of 52 or more characters). Hash each secret on its own and use HMAC or SHA-256 for keys.

## 018. Authorization and multi-tenancy

Applies when: the project has user accounts, roles, admin areas or tenants.

- [018.01] Enforce authorization server-side on each protected operation; deny by default where appropriate.
- [018.02] Verify RBAC/ABAC, roles, permission changes, ownership and resource/field-level authorization.
- [018.03] Protect admin endpoints, background tasks, exports, search, files, webhooks and real-time subscriptions.
- [018.04] Enforce tenant isolation in queries, caches, storage paths, indexes, jobs and notifications.
- [018.05] Validate horizontal/vertical privilege boundaries using authorized multiple-role test accounts.
- [018.06] Review database-level access and row-level security where applicable.
- [018.07] Verify revocation, role changes, deleted accounts and session expiry; never rely on hidden UI controls.
- [018.08] Fail closed: an error, timeout, missing record or unexpected value in an authentication or permission check denies access. No catch blocks, default branches or feature flags that allow by default.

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
- [016.15] Less common injection: CSV/formula injection in exports, email header and SMTP injection, log injection, HTTP header injection from user data, and raw-query ORM APIs (e.g. $queryRawUnsafe, .raw(), extra(), string-built queries in stored procedures) reached by user input.
- [016.16] SSRF: every server-side fetch of a user-supplied URL (webhooks, link previews, image or file import, PDF or screenshot rendering) blocks private, loopback, link-local and cloud metadata addresses (169.254.169.254, fd00:ec2::254), checks again after redirects and DNS resolution, and allows only expected schemes and ports.
- [016.17] CSRF and cross-site requests: no state-changing GET requests; cookie-authenticated mutations use CSRF tokens, Origin checks or equivalent beyond SameSite alone; login CSRF considered; JSON endpoints reject cross-site simple requests (text/plain, form encodings); WebSocket connections check Origin (cross-site WebSocket hijacking).
- [016.18] Excessive data exposure: API responses, server-rendered page data (page props, hydration payloads such as __NEXT_DATA__, GraphQL) and error messages never include password hashes, tokens, secrets, internal flags or other users' fields. Queries select only the columns the caller may see.
- [016.19] GraphQL aliases and batching: rate limits, brute-force protection and OTP attempt counters count operations, not HTTP requests, so one request with hundreds of aliased login or verify mutations, or a batched array of operations, is limited the same as hundreds of requests. Aliases and operations per request are capped.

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
- [020.06] Padding oracles: no unauthenticated CBC or ECB encryption of data a client can send back (encrypted cookies, tokens, URL parameters). Use authenticated encryption (AES-GCM, ChaCha20-Poly1305) from a vetted library; decryption and MAC failures return the same error, status code and timing.

## 023. Abuse prevention and fraud resistance

Applies when: the project has forms, accounts, public APIs or costly endpoints.

- [023.01] Rate limit authentication, OTP, email, registration, recovery, uploads, APIs and expensive endpoints.
- [023.02] Per-user, tenant, IP or other appropriate quotas; handle distributed limits and trusted proxy configuration.
- [023.03] Prevent spam, automated account abuse, coupon/referral/trial abuse and entitlement manipulation.
- [023.04] Review bot protection, DDoS mitigation, request limits and safe overload behavior.
- [023.05] Prevent duplicate processing and webhook replay; detect anomalies and abuse with privacy safeguards.
- [023.06] Provide admin restrictions, abuse reports, audit trails and spending limits.
- [023.07] Verify legitimate users are not unnecessarily blocked; handle rate-limit recovery and clear errors.
- [023.08] Protocol-level denial of service: the layer that terminates client connections (CDN, load balancer, proxy or app server) runs a version patched for HTTP/2 Rapid Reset (CVE-2023-44487), limits concurrent streams and stream resets, and sets header size, header count, idle/read timeouts (slowloris) and body size limits.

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
