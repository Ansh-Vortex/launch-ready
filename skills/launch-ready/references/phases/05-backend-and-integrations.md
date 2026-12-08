# Phase 5: Backend, APIs and integrations

Core behavior: the backend, business rules and every external service the site depends on.

How to work this phase:
- Inventory every endpoint and handler, and every third-party service with its account owner.
- Check provider approvals early (081.06, 076.08, 079.07, 080.06): they take days or weeks and are the most common surprise launch blockers. Report them as human actions.
- Payments: confirm amounts are computed on the server and confirmed by webhook/provider status, never trusted from the browser.
- Use sandbox/test credentials only. Never send real email/SMS/payments without explicit permission.

Record a status for every check of every applicable section in the progress file:
PASS, FAIL, FIXED_VERIFIED, NOT_APPLICABLE (with reason), NOT_TESTED (with reason), BLOCKED or ACCEPTED_RISK.
Baseline checks (SKILL.md) inside this phase are done first.

## 027. Backend engineering

Applies when: the project has its own backend or serverless functions.

- [027.01] Consistent backend architecture, request lifecycle, exception handling, HTTP status codes and error responses.
- [027.02] Validate startup config, graceful startup/shutdown, cancellation and resource cleanup.
- [027.03] Configure request/database/dependency timeouts; avoid event-loop blocking and unnecessary synchronous operations.
- [027.04] Reduce redundant calls and serialization; handle malformed/oversized requests and unexpected exceptions.
- [027.05] Handle partial failures, third-party outages and controlled retries with exponential backoff/jitter.
- [027.06] Apply circuit breakers, bulkheads and backpressure where warranted; prevent retry amplification.

## 028. API design and contract integrity

Applies when: the project exposes an API (including internal API routes).

- [028.01] Endpoint inventory, appropriate methods/status codes, naming, versioning and deprecation policy.
- [028.02] Consistent response/error schemas, OpenAPI or equivalent docs and contract tests.
- [028.03] Request/response validation, frontend/backend schema alignment and backward compatibility.
- [028.04] Pagination with bounded limits, filtering, sorting and safe query parameter validation.
- [028.05] Authentication/authorization, field minimization and per-endpoint quotas.
- [028.06] Idempotency for critical mutations; verify safe retries, conditional requests and relevant concurrency semantics.
- [028.07] Remove confirmed unused endpoints and protect API documentation when sensitive.
- [028.08] Review REST, GraphQL, RPC, WebSocket and webhook-specific behavior as applicable.
- [028.09] If issuing API keys or personal access tokens to customers: show once, store hashed, scope and expire them, support rotation/revocation, use an identifiable prefix for secret scanning and log usage.

## 029. Business logic and workflow integrity

Applies when: the project has business rules: prices, quotas, credits, plans, approvals.

- [029.01] Validate prices, taxes, discounts, monetary precision, currency conversion, balances and entitlements server-side.
- [029.02] Validate quotas, account limits, subscriptions, inventory, referral/coupon/trial rules and expiration.
- [029.03] Validate allowed state transitions, approvals, cancellation, ownership transfer and prerequisites.
- [029.04] Prevent invalid transitions, duplicate transactions, negative balances where invalid and skipped workflow steps.
- [029.05] Prevent trusted value manipulation, unauthorized features and workflow abuse.
- [029.06] Define invariants and test positive/negative cases with actual domain requirements.

## 030. Concurrency and resource management

Applies when: the project has a backend that writes data.

- [030.01] Detect races, lost updates, deadlocks, duplicate processing and simultaneous conflicting writes.
- [030.02] Review transaction boundaries, locking, optimistic concurrency and atomic updates.
- [030.03] Test concurrent requests, sessions, payments, inventory changes and job delivery.
- [030.04] Prevent leaks of connections, files, memory, timers, listeners, subscriptions and abandoned requests.
- [030.05] Release resources on success, cancellation and exceptions; bound concurrency and resource consumption.

## 031. Background workers, queues and scheduled jobs

Applies when: the project has background jobs, queues or cron jobs.

- [031.01] Reliable delivery, persistent queues where needed, idempotency, deduplication and retry limits/backoff.
- [031.02] Job timeout, cancellation, failed-job handling, dead-letter queues and safe payload handling.
- [031.03] Worker concurrency, crash recovery, graceful shutdown, queue capacity and backlog monitoring.
- [031.04] Cron timezone, overlapping jobs, missed executions and scheduler behavior across multiple instances.
- [031.05] Monitor stalled jobs and duration; verify replay/recovery and protect sensitive job data.

## 032. Real-time communication

Applies when: the project uses WebSockets, SSE or realtime subscriptions.

- [032.01] WebSocket/SSE authentication, authorization, secure transport and origin validation where applicable.
- [032.02] Heartbeats, connection limits/timeouts, reconnect with backoff and state resynchronization.
- [032.03] Duplicate/out-of-order events, permission-aware channels, tenant isolation and subscription cleanup.
- [032.04] Handle expiry, revocation, interrupted connections and concurrent users.
- [032.05] Verify proxy/CDN support, graceful termination and bounded message sizes/backpressure.

## 033. Search and indexing backend

Applies when: the project has server-side search or a search index.

- [033.01] Search relevance, accuracy, input validation, pagination, filters, Unicode and typo tolerance where needed.
- [033.02] Index synchronization on create/update/delete, rebuild procedures and failed-index-job recovery.
- [033.03] Enforce permissions/tenant isolation; prevent private/deleted record disclosure.
- [033.04] Limit expensive search queries, rate-limit access and cache safely.

## 069. Failure and resilience testing

Applies when: the project has a backend or external dependencies.

- [069.01] Simulate approved timeouts, dependency failures, unavailable caches, queue backlogs and worker crashes.
- [069.02] Verify graceful degradation, bounded retries, idempotency, fallback correctness and recovery.
- [069.03] Test failover, backup restore, interrupted migration and rollback when relevant.
- [069.04] Verify monitoring/alerts detect failures and users receive useful recovery guidance.
- [069.05] Limit blast radius; avoid unsafe chaos experiments on production.

## 076. Payment security and integrity

Applies when: the project takes payments.

- [076.01] Verify gateway account/configuration, sandbox/live separation and protected production credentials.
- [076.02] Validate server-side prices, quantity, discounts, currency, taxes and expected amount/order/customer.
- [076.03] Verify signatures, provider status and webhooks; do not trust frontend success messages.
- [076.04] Idempotency, duplicate charge/order prevention, authorization for refunds and entitlement activation.
- [076.05] Avoid raw card storage; review PCI DSS scope and provider responsibilities.
- [076.06] Redact payment secrets, prevent client manipulation and test authorized sandbox transactions.
- [076.07] Live low-value transactions/refunds only with explicit authorization and valid test arrangements.
- [076.08] Live-mode activation complete: business verification/KYC, verified payout/settlement account, live keys issued and live webhooks registered.
- [076.09] Test strong customer authentication: 3-D Secure challenge, frictionless, failed and abandoned flows; apply regional recurring-payment rules (e.g., SCA in the EU/UK, RBI e-mandate rules in India).

## 077. Billing and subscription lifecycle

Applies when: the project has subscriptions or recurring billing.

- [077.01] Success, failure, pending, cancellation, delayed confirmation and reconciliation.
- [077.02] Refunds, partial refunds, disputes, chargebacks and billing history.
- [077.03] Subscription creation, renewal, expiration, cancellation, trials, upgrades/downgrades and proration.
- [077.04] Failed recurring payments, grace periods, entitlement sync/revocation and out-of-order events.
- [077.05] Invoices/receipts, tax information, currency precision, renewal/cancellation disclosures.
- [077.06] Verify billing records match provider events and actual user access.

## 078. E-commerce

Applies when: the project is a shop (catalog, cart, orders).

- [078.01] Accurate catalog, variants, prices, inventory and stock synchronization.
- [078.02] Cart persistence/recalculation, server-side prices, shipping/billing addresses, shipping and tax calculations.
- [078.03] Coupon restrictions, reservations, concurrent purchases and overselling prevention.
- [078.04] Checkout recovery, order transitions, confirmation, cancellation, return/refund and fulfillment.
- [078.05] Shipment tracking, order history and customer/order privacy.
- [078.06] Verify complete purchase-to-fulfillment-to-refund journey in a safe environment.

## 079. Email infrastructure and delivery

Applies when: the project sends email.

- [079.01] Transactional provider, sending domain, SPF, DKIM, DMARC and alignment.
- [079.02] Sender/reply-to identity, welcome, verification, recovery, security, notification and payment emails.
- [079.03] Working email links, mobile rendering, plain-text alternatives and accessible templates.
- [079.04] Deliverability/spam-folder checks, bounce/complaint handling, unsubscribe where required.
- [079.05] Rate limits, duplicate prevention, removal of test recipients and sensitive data protection.
- [079.06] Test with authorized test inboxes; verify reset/verification tokens and expiration.
- [079.07] Email provider has production access (e.g., AWS SES starts in a sandbox that only sends to verified addresses) and sending limits cover launch volume.
- [079.08] Protect non-sending and parked domains from spoofing (SPF v=spf1 -all, DMARC p=reject, null MX where appropriate); consider MTA-STS/TLS-RPT.
- [079.09] Meet mailbox-provider bulk-sender requirements where applicable (e.g., Gmail/Yahoo: authenticated mail, one-click List-Unsubscribe, low spam complaint rate); warm up new sending domains/IPs gradually.

## 080. Notifications and messaging

Applies when: the project sends in-app, SMS or push notifications.

- [080.01] In-app, email, SMS and push delivery where applicable; consent/preferences/permissions.
- [080.02] Deduplication, retry, expiration, read/unread state and deep links.
- [080.03] Ownership/tenant isolation, privacy of lock-screen content and opt-outs.
- [080.04] Prevent spam, handle provider failure, invalid device tokens and revoked permissions.
- [080.05] Review messaging provider policies and applicable consent requirements.
- [080.06] Register SMS senders where required (e.g., DLT templates and sender IDs in India, 10DLC in the US); verify approved templates match messages actually sent.

## 081. External APIs and third-party services

Applies when: the project calls third-party APIs or uses social login.

- [081.01] Correct endpoints, production credentials, OAuth callbacks, API scopes and integration versions.
- [081.02] Validate requests/responses, timeouts, retry/backoff, quotas, costs and availability.
- [081.03] Handle expired/revoked credentials, maintenance, outages and provider behavior changes.
- [081.04] Review third-party permissions, data sharing, retention and unnecessary integrations.
- [081.05] Document provider dependencies, fallbacks, portability and account ownership.
- [081.06] Obtain production approvals with lead times early: OAuth consent screen verification/publishing (e.g., Google apps left in Testing mode are capped at 100 users and refresh tokens expire after 7 days), Meta/WhatsApp/Apple app reviews and provider quota increases; verify approval status before launch.

## 082. Webhook reliability and security

Applies when: the project receives or sends webhooks.

- [082.01] Correct endpoint URLs and secure signature validation using provider-specified method/raw body where required.
- [082.02] Timestamp/replay checks where supported, deduplication and idempotency.
- [082.03] Handle retries, duplicate/out-of-order delivery, delayed events and failed processing.
- [082.04] Acknowledge appropriately, queue work reliably, reconcile missed events and protect endpoint resources.
- [082.05] Log sanitized event identifiers and status; test sandbox webhooks and credential rotation procedure.
- [082.06] Outbound webhooks to customer URLs: block SSRF (private, internal and metadata addresses, re-checked after DNS resolution and redirects), sign payloads with per-customer secrets and timestamps, bound timeouts/retries and expose delivery logs.

## 083. AI/LLM-powered application security

Applies when: the project uses AI/LLM features.

- [083.01] Direct/indirect prompt injection, untrusted content boundaries and sensitive data isolation.
- [083.02] Tool allowlists, authorization, parameter validation, least privilege and human approval for sensitive actions.
- [083.03] Validate/encode model output, structured schemas and generated code execution boundaries.
- [083.04] Secure model credentials; per-user token/usage budgets, input/output sizes, time/step and recursion limits.
- [083.05] Prevent uncontrolled spend, cross-user context leakage and unauthorized document retrieval.
- [083.06] Permission-aware RAG, tenant-isolated vector stores, data provenance and external model retention review.
- [083.07] Handle model timeouts, malformed output, outages and fallback behavior.
- [083.08] Evaluate adversarial input, hallucinations, task success, model upgrades, latency and costs.
- [083.09] Do not rely on unverified model output for critical business decisions.

## 084. Additional feature-specific modules

Applies when: the project has UGC, collaboration, maps, media processing, multi-tenancy or a CMS.

- [084.01] User-generated content: moderation/reporting, spam, unsafe embeds, visibility and deletion.
- [084.02] Collaboration: invitations, membership changes, concurrent edits, audit history and sharing boundaries.
- [084.03] Maps/geolocation: consent, permission denial, precision minimization and API key restrictions.
- [084.04] Media processing: file validation, resource caps, transcoding failure and private delivery.
- [084.05] Multi-tenant SaaS: provisioning, offboarding, quotas, isolation, custom domains and billing.
- [084.06] CMS: drafts, previews, publishing permissions, revisions, scheduled publishing and sanitization.
- [084.07] Other regulated or specialized features: create stack/domain-specific checks after discovery.
