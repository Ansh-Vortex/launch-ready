# Phase 4: Data, database and backups

Data loss cannot be undone, so recovery comes first in this phase.

How to work this phase:
- Find out where every piece of data lives (database, file storage, third-party services) and whether a backup exists for each.
- "Backups are enabled" is not enough: ask whether a restore was ever tested. If not, 039.04 is FAIL or NOT_TESTED, never PASS.
- Read migrations for destructive operations (drop, truncate, column removal, type changes) before the release.
- Never run migrations, seeds or restore tests against production.
- Review every data store (database, cache, search index, file storage, queue) as described at the end of the attack-surface review in Phase 3, and add each one to the attack-surface table.

Record a status for every check of every applicable section in the progress file:
PASS, FAIL, FIXED_VERIFIED, NOT_APPLICABLE (with reason), NOT_TESTED (with reason), BLOCKED or ACCEPTED_RISK.
Baseline checks (SKILL.md) inside this phase are done first.

## 039. Backups and disaster recovery

Applies when: the project stores any data that would hurt to lose.

- [039.01] Automated database/file/config backups, encrypted and access-restricted independent storage.
- [039.02] Backup retention, integrity, failure alerts and point-in-time recovery where needed.
- [039.03] Define recovery point objective (RPO) and recovery time objective (RTO).
- [039.04] Actually restore backups into isolated environments; verify data integrity and application functionality.
- [039.05] Test accidental deletion, database/server failure and regional/provider failure where justified.
- [039.06] Document recovery steps, responsibilities and access to authorized recovery credentials.
- [039.07] Record restoration duration and evidence; backup creation alone is not proof of recoverability.
- [039.08] Protect backups against compromise of the primary account: immutable/object-lock or versioned storage, separate credentials or account, deletion protection and alerts on backup deletion.

## 034. Database schema and architecture

Applies when: the project has a database.

- [034.01] Review models, relationships, normalization/justified denormalization and schema documentation.
- [034.02] Primary/foreign keys, uniqueness, NOT NULL, CHECK constraints and referential integrity.
- [034.03] Correct types, defaults, identifiers, cascade behaviors and timestamps (UTC for absolute instants).
- [034.04] Precise monetary values; avoid inappropriate floating point arithmetic for money.
- [034.05] Prevent orphaned/duplicate records and invalid relationships; identify unused schema safely.
- [034.06] Verify constraints enforce invariants under concurrent requests.

## 036. Database security

Applies when: the project has a database.

- [036.01] Parameterized queries, secure authentication, encrypted connections and least-privilege database roles.
- [036.02] Separate migration/admin/application roles when appropriate; restrict network access.
- [036.03] Review row-level security, tenant isolation, field protection, backup security and audit logging.
- [036.04] Prevent unredacted production data in dev/staging; redact sensitive query parameters.
- [036.05] Verify direct public exposure is absent or intentionally restricted by suitable controls.
- [036.06] Database admin tools and data services (phpMyAdmin, Adminer, pgAdmin, Prisma Studio, Mongo Express, Redis, Elasticsearch/OpenSearch, MongoDB, Memcached) are not reachable from the internet without authentication, and none use default or empty passwords.
- [036.07] The application connects with a role that is not the database owner or superuser and has only the rights it needs; production connections require TLS (no sslmode=disable or equivalent); connection strings live only in server-side secrets.
- [036.08] Sensitive columns are protected: passwords hashed, issued tokens and API keys hashed, high-risk personal or payment fields encrypted or not stored at all. Dumps and backups are encrypted and never in public storage, the web root or the repository.
- [036.09] Access rules are tested, not just read: query as each role (anonymous, user A, user B, admin) for select, insert, update and delete on every table with personal or business data, including views, functions and RPCs that can bypass row-level security (SECURITY DEFINER, service-role or admin SDK use).

## 037. Migrations and schema evolution

Applies when: the project has a database with migrations.

- [037.01] Version-controlled, ordered, reproducible and tested migrations.
- [037.02] Validate schema drift, application compatibility, migration locking and runtime during rolling releases.
- [037.03] Use backward-compatible expand/contract changes and safe batched backfills when needed.
- [037.04] Test on representative non-production data, verify interrupted migration recovery and rollback/forward-fix strategy.
- [037.05] Protect against destructive migrations, unintended seed data and irreversible changes without recovery plan.

## 038. Data integrity and lifecycle

Applies when: the project stores user or business data.

- [038.01] Validate consistency, deduplication, reconciliation, corruption detection and data ownership.
- [038.02] Review create/update/archive/expire/delete workflows, retention and data destruction.
- [038.03] Validate soft/permanent deletion, cascade cleanup, deleted references and stale records.
- [038.04] Handle partial operations, failed transactions and inconsistent external data.
- [038.05] Ensure portable exports and correct deletion across caches, indexes, queues and backups according to policy.

## 040. File storage and uploads/downloads

Applies when: the project stores files (uploads, generated files, media).

- [040.01] Validate extensions, MIME types, actual file formats, size/count and archive extraction limits.
- [040.02] Sanitize filenames, safe identifiers, prevent traversal/decompression bombs and scan untrusted files as warranted.
- [040.03] Private-by-default storage, ownership/authorization, signed URLs, storage CORS and safe content delivery.
- [040.04] Quotas, lifecycle policies, upload progress, interruption/failure handling and resumable transfers where useful.
- [040.05] Clean up partial/orphaned uploads and verify deletion; prevent sensitive caching or executable content.
- [040.06] Verify downloads, range requests where needed, filename encoding and storage/bandwidth costs.
- [040.07] Strip EXIF and other metadata (GPS location, device, author) from user-uploaded images and documents, including generated variants, unless intentionally retained.

## 041. Data import and export

Applies when: the project imports/exports data or replaces an existing system.

- [041.01] Validate CSV, JSON, spreadsheets and other schemas, encoding, Unicode and malformed inputs.
- [041.02] Prevent CSV formula injection, oversized imports, duplicate ingestion and cross-tenant leakage.
- [041.03] Handle large datasets, progress, partial failures and rollback/recovery.
- [041.04] Authorize exports, minimize fields, expire temporary exports and verify output opens correctly.
- [041.05] Migration from an existing system: reconcile imported record counts/checksums; migrate password hashes (or rehash on next login) instead of forcing mass resets or handling plaintext.

## 035. Database performance

Applies when: the project has a database.

- [035.01] Review slow queries and execution plans; use safe explain methods in authorized environments.
- [035.02] Identify missing, redundant and unused indexes; optimize composites, joins, scans and aggregations.
- [035.03] Resolve N+1 queries, excessive SELECT *, offset pagination issues and unnecessary round trips.
- [035.04] Optimize bulk operations, transaction duration, pooling, connection limits and query timeouts.
- [035.05] Review isolation, lock contention, deadlocks, replication lag, storage growth and maintenance needs.
- [035.06] Benchmark representative workloads; document tradeoffs and before/after results.

## 042. Distributed data and cache consistency

Applies when: the project uses caches, replicas, queues or more than one data store.

- [042.01] Review cache keys, event delivery, consistency expectations and source of truth.
- [042.02] Validate write-through/invalidation, stale reads, replication and eventual consistency.
- [042.03] Review distributed transactions, outbox/event patterns and reconciliation where justified.
- [042.04] Test duplicate/out-of-order events, failover and partial write recovery.
- [042.05] Verify private/user data isolation across stores, caches, indexes and replicas.
