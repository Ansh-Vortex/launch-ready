# Phase 2: Build, tests and code integrity

If the project does not install and build cleanly, later phases test something that cannot ship.
Start with the build itself, then dependencies, then the test suite, then code quality.

How to work this phase:
- Detect the package manager from the lockfile and use it. Install with the locked/frozen command.
- Run the project's own scripts first (build, typecheck, lint, test). Record exact commands and exit codes.
- If the build or typecheck fails, record it as a finding and continue the audit read-only; most later checks can still be done from source.
- Run the dependency audit tool that already exists for the ecosystem (`npm audit`, `pnpm audit`, `pip-audit`, `composer audit`, ...). Do not install new tools without asking.
- A test run with zero executed tests is NOT_TESTED, not PASS.
- Also apply references/ai-code-pitfalls.md in this phase.

Record a status for every check of every applicable section in the progress file:
PASS, FAIL, FIXED_VERIFIED, NOT_APPLICABLE (with reason), NOT_TESTED (with reason), BLOCKED or ACCEPTED_RISK.
Baseline checks (SKILL.md) inside this phase are done first.

## 014. Build and configuration correctness

Applies when: always.

- [014.01] Verify build scripts, targets, environment flags, module resolution and framework settings.
- [014.02] Build from clean checkout/isolated environment using locked dependencies where feasible.
- [014.03] Detect case-sensitive path differences, path aliases, platform-specific scripts and missing assets.
- [014.04] Verify generated artifacts, static exports, SSR/SSG behavior and runtime compatibility.
- [014.05] Verify production-only code paths and exclude development credentials/configuration.
- [014.06] Check warnings, bundle output, source map handling and artifact reproducibility.
- [014.07] Verify build does not depend on undocumented local state or unsafe network side effects.

## 013. Dependencies and software supply chain

Applies when: always.

- [013.01] Audit direct/transitive dependencies and production/dev/build dependency boundaries.
- [013.02] Identify known vulnerabilities, deprecated/abandoned packages and end-of-support runtimes.
- [013.03] Assess vulnerability reachability, exploitability, fix availability and false positives; avoid severity-only decisions.
- [013.04] Verify package authenticity, names, registry sources, integrity hashes, maintainers and installation/lifecycle scripts.
- [013.05] Review dependency confusion, typosquatting, malicious updates and untrusted Git/URL dependencies.
- [013.06] Review licenses and compatibility, remove confirmed unused dependencies, preserve lockfiles.
- [013.07] Verify frozen/locked reproducible installs and compatible pinned runtime/tool versions.
- [013.08] Monitor dependency advisories and updates; test upgrades and avoid unnecessary last-minute major upgrades.
- [013.09] Generate SBOM where appropriate, verify artifact provenance/signatures and document build inputs.

## 064. Test strategy and automated tests

Applies when: always.

- [064.01] Unit, integration, end-to-end, API, contract, database, auth, authorization and tenant isolation tests.
- [064.02] Payment, webhook, worker, regression, accessibility, visual, cross-browser and responsive tests.
- [064.03] Smoke, security, performance, load, migration and backup restoration tests.
- [064.04] Property-based, fuzz, mutation and failure-injection testing where appropriate and authorized.
- [064.05] Prioritize meaningful critical-path coverage, negative cases, boundaries and actual behavior over arbitrary coverage percentages.
- [064.06] Identify flaky tests, meaningless assertions, excessive mocks and hidden retries.
- [064.07] Isolate test data/services; avoid production dependencies; ensure repeatable setup and cleanup.

## 067. Regression and differential testing

Applies when: always.

- [067.01] Record baseline test/build failures, metrics, screenshots and behavior before changes.
- [067.02] Add targeted regression tests for confirmed bugs; verify test fails before and passes after where practical.
- [067.03] Compare API, DB, UI, performance, accessibility and security behavior before/after.
- [067.04] Verify unrelated functionality and backward compatibility; review final diff.
- [067.05] Re-run affected tests after each logical batch and full critical release tests against final artifact.

## 068. Test environments and data management

Applies when: always.

- [068.01] Use isolated test environments, synthetic data, test accounts and sandbox credentials.
- [068.02] Deterministic fixtures, seeded randomness/time when needed, clean setup and cleanup.
- [068.03] Protect test artifacts containing sensitive data; avoid accidentally sending live messages/payments.
- [068.04] Test representative production-like dataset sizes without copying private production data unnecessarily.
- [068.05] Distinguish mock-based tests, sandbox integration tests and real runtime tests in reports.

## 070. Quality assurance evidence

Applies when: always.

- [070.01] Record test command, environment, revision, pass/fail/skip counts, failures and test duration.
- [070.02] Record coverage by critical behavior, not only lines; document untested paths and flaky cases.
- [070.03] Verify tests actually execute (not zero tests, silently ignored failures or unintended filters).
- [070.04] Review snapshot changes, mocks, suppressed warnings and modified test expectations.
- [070.05] Do not weaken/delete tests merely to pass; independently verify regression fixes and release gates.

## 012. AI-generated code integrity

Applies when: always.

- [012.01] Verify real APIs, packages, functions, configuration options and framework behavior against trusted docs when needed.
- [012.02] Detect hallucinated integrations, fake functionality, hardcoded demos, placeholder actions and incomplete implementations.
- [012.03] Detect superficial error handling, insecure shortcuts, unnecessary complexity and invented dependencies.
- [012.04] Detect tests that merely mirror implementation, over-mock critical behavior or make meaningless assertions.
- [012.05] Verify every advertised feature and success message against actual behavior.
- [012.06] Preserve requirements rather than replacing real functionality with mocks or simplified substitutes.

## 009. Type safety and runtime validation

Applies when: always.

- [009.01] Appropriate strict type checks; review unjustified any, unsafe casts, non-null assertions and suppression comments.
- [009.02] Validate nullability, optional properties, generics, function return types and implicit conversions.
- [009.03] Validate API requests/responses, database models, configuration, event payloads and external data.
- [009.04] Synchronize frontend/backend contracts; validate runtime data at trust boundaries.
- [009.05] Resolve type errors without hiding them via ignores, broad casts or weakened compiler settings.

## 008. Code quality and refactoring

Applies when: always.

- [008.01] Remove confirmed dead/unreachable code, unused imports, variables, functions, components, files and dependencies.
- [008.02] Remove redundant branches, duplicate logic, unnecessary abstractions and accidental complexity.
- [008.03] Review excessive nesting, cyclomatic/cognitive complexity, long functions and oversized components/files.
- [008.04] Improve naming, consistency, modularity and meaningful comments without unnecessary churn.
- [008.05] Review magic numbers, hardcoded values, TODO/FIXME, workarounds and deprecated patterns.
- [008.06] Remove debugging statements, noisy development logs, fake success paths and unintended mock/placeholder code.
- [008.07] Detect fragile implementations, unsafe asynchronous behavior, unhandled promises and resource leaks.
- [008.08] Check algorithmic complexity and unnecessary allocations where material.
- [008.09] Run appropriate lint, formatting, type checks and production compilation; resolve justified issues.
- [008.10] Do not remove dynamically referenced files, reflection-based code or framework conventions without evidence.

## 010. Software architecture and maintainability

Applies when: always.

- [010.01] Clear layers, module boundaries, separation of concerns and appropriate client/server boundaries.
- [010.02] Reusable components and domain logic; consistent configuration, error handling, APIs and data access.
- [010.03] Appropriate dependency injection, coupling, cohesion and testability; detect circular dependencies.
- [010.04] Avoid unnecessary global state, abstractions, services and premature optimization.
- [010.05] Enforce business invariants server-side; isolate failures and protect domain boundaries.
- [010.06] Assess scalability, extension points, migration feasibility and maintainability.
- [010.07] Document major architectural decisions, dependency relationships and known technical debt.

## 011. State management

Applies when: the app keeps client-side state (SPA, dashboard, any interactive app).

- [011.01] Detect duplicate, stale, inconsistent or unnecessarily global state.
- [011.02] Validate state transitions, async synchronization, cache coherence and optimistic updates/rollback.
- [011.03] Verify persistence, refresh, deep links, back/forward navigation and cross-tab behavior.
- [011.04] Prevent unnecessary rerenders, stale closures and race conditions.
- [011.05] Clear sensitive state on logout; prevent user/tenant state leakage.
