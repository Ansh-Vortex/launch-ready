# Phase 7: Performance

Speed and scalability. Images and bundle size usually give the largest gains, so they come first.

How to work this phase:
- Measure before recommending: bundle output from the build, image sizes in the repo, Lighthouse if available.
- Report lab numbers as lab numbers. Do not claim field Core Web Vitals without field data.
- Never load-test production. Load tests only on staging and only with permission.

Record a status for every check of every applicable section in the progress file:
PASS, FAIL, FIXED_VERIFIED, NOT_APPLICABLE (with reason), NOT_TESTED (with reason), BLOCKED or ACCEPTED_RISK.
Baseline checks (SKILL.md) inside this phase are done first.

## 057. Images, fonts and static assets

Applies when: always.

- [057.01] Compress images; choose appropriate formats such as WebP/AVIF when supported and beneficial.
- [057.02] Responsive srcset/sizes, explicit dimensions, lazy-load below fold and prioritize critical images.
- [057.03] Avoid oversized/stretched images, heavy animated assets and unnecessary media downloads.
- [057.04] Optimize and sanitize SVG; optimize video/audio formats and delivery.
- [057.05] Font subsetting, modern formats, appropriate font-display, limited variants and layout-shift prevention.
- [057.06] Verify asset URLs, case-sensitive filenames, cache versioning, availability and licenses.

## 056. Frontend performance

Applies when: always.

- [056.01] Minify JS/CSS, tree-shake, split bundles and lazy-load appropriate routes/components.
- [056.02] Remove unnecessary JS/CSS, analyze bundle composition and set realistic size budgets.
- [056.03] Reduce render-blocking resources, long tasks, DOM size, expensive calculations and hydration overhead.
- [056.04] Optimize rerenders, handlers, animation/scroll performance and virtualize large lists/tables when useful.
- [056.05] Optimize third-party scripts, initial rendering and subsequent navigation; avoid excessive prefetch/preload.
- [056.06] Profile on representative mobile/desktop hardware and networks, not just a fast development machine.

## 059. Network optimization

Applies when: always.

- [059.01] Reduce unnecessary requests, redirects, waterfalls and duplicate API calls.
- [059.02] Appropriate Brotli/Gzip compression, headers, connection reuse and HTTP protocol support.
- [059.03] Reduce unnecessary cross-region traffic; optimize asset delivery and request deduplication.
- [059.04] Cancel obsolete requests; handle slow/interrupted networks, partial responses and timeouts.
- [059.05] Review DNS/TLS overhead, third-party origins and connection hints only when justified.

## 060. Caching strategy

Applies when: always.

- [060.01] Browser, CDN, static asset, API, application and query caching where justified.
- [060.02] Appropriate keys, tenant/user variation, TTLs, invalidation, versioning and purge behavior.
- [060.03] Prevent shared private-data caches, stale authorization, poisoning, deception and stampedes.
- [060.04] Test cold/warm cache, updates/deletions, deploys, cache outages and stale-while-revalidate semantics.
- [060.05] Measure hit ratios and effectiveness; do not add cache infrastructure without a demonstrated need.

## 058. Backend performance

Applies when: always.

- [058.01] Profile CPU, memory, expensive functions, slow endpoints, algorithms and event-loop blocking.
- [058.02] Optimize query patterns, network calls, response payloads, serialization and compression.
- [058.03] Batch and parallelize safely; bound concurrency and offload expensive jobs when appropriate.
- [058.04] Optimize connection reuse, cold starts, serverless duration and resource allocation.
- [058.05] Measure throughput, p50/p95/p99 latency, error rates and memory trends before/after fixes.

## 061. Performance benchmarks and budgets

Applies when: always.

- [061.01] Record baseline, exact commands, build, device, network, cache conditions and sample counts.
- [061.02] Suggested Core Web Vitals targets (field p75): LCP <= 2.5s, INP <= 200ms, CLS <= 0.1.
- [061.03] Suggested diagnostic targets: Lighthouse performance 90+, accessibility/best practices/SEO 95+ where applicable; TTFB <= 800ms where feasible.
- [061.04] These are suggestions, not universal hard gates; use project-defined SLOs and realistic budgets.
- [061.05] Test mobile/desktop, cold/warm cache, throttled networks and critical flows; repeat tests and report variance.
- [061.06] Distinguish lab metrics from field data; do not report INP as measured if only a proxy is available.
- [061.07] Verify before/after changes, regressions, bundle size, memory and backend latency/error budgets.

## 062. Scalability and capacity planning

Applies when: meaningful traffic is expected or launch traffic is uncertain.

- [062.01] Estimate traffic, concurrent users, peak requests, storage/bandwidth growth and provider quotas.
- [062.02] Authorized load, stress, spike, soak and concurrent-user tests in isolated/staging environments.
- [062.03] Evaluate connection, memory, CPU, queue, storage and third-party quota saturation safely.
- [062.04] Identify bottlenecks, sustainable throughput, scaling triggers, overload behavior and recovery.
- [062.05] Assess horizontal/vertical scaling, autoscaling, stateful components and database limits.
- [062.06] Do not run destructive stress tests against production without explicit authorized test plans.

## 063. Efficiency and regression prevention

Applies when: always.

- [063.01] Establish per-route, endpoint, bundle and resource budgets based on real needs.
- [063.02] Compare normalized measurements against baseline; avoid optimizing noise or changing semantics.
- [063.03] Add performance regression checks for critical paths and document intentional tradeoffs.
- [063.04] Evaluate CPU, memory, bandwidth, storage, energy/resource use and cost at expected workload.
- [063.05] Confirm improvements persist under concurrent load and do not degrade correctness/security/accessibility.
