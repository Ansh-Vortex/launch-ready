# Pitfalls of AI-written code

Code written quickly with AI agents often looks finished but is not. Apply this list in
Phases 2, 3 and 6, whether or not the project says it was AI-assisted. Each item maps to the
check it fails.

Search patterns below are starting points: confirm every hit in context before recording a
finding. Exclude `node_modules`, `vendor`, build output and lockfiles from searches.

## 1. Secrets and privileged keys in the frontend (019.01, 019.04)

- Secret keys in variables the bundler exposes to the browser: `NEXT_PUBLIC_*`, `VITE_*`,
  `REACT_APP_*`, `PUBLIC_*` (SvelteKit/Astro), `NUXT_PUBLIC_*`, `EXPO_PUBLIC_*`.
  Names containing `SECRET`, `PRIVATE`, `SERVICE_ROLE`, `ADMIN`, `PASSWORD` or a secret value
  (`sk_live_`, `sk-`, `-----BEGIN`) with one of these prefixes are CRITICAL.
- Third-party APIs called directly from the browser with a secret key (OpenAI, Stripe
  secret, email/SMS providers, database admin SDKs). These calls must move to the server.
- Real `.env` files committed, or keys pasted directly into source.

Search: `NEXT_PUBLIC_[A-Z_]*(SECRET|KEY|TOKEN|PASSWORD|SERVICE)`, `VITE_[A-Z_]*(SECRET|SERVICE|PRIVATE)`,
`sk_live_`, `sk-proj-`, `service_role`, `firebase-admin` or `supabase.*service` in client folders.

## 2. Security only in the browser (018.01, 022.01, 029.01)

- Route guards, `if (user.isAdmin)` checks or hidden buttons with no matching check on the
  server, API route, server action or database rule.
- Form validation only in the browser (zod/yup/HTML `required`) with the API accepting any
  body.
- Prices, totals, discounts, credits, roles or user IDs taken from the request body instead
  of computed on the server from trusted data.
- API routes that check "is logged in" but not "owns this record" (IDOR).

For every API handler and server action: find where it checks who is calling and whether
they may touch this specific record. No check = finding.

## 3. Buttons and features that do nothing (012.02, 012.05, 065.04)

- Handlers that only log, show a toast or wait: `onClick={() => {}}`,
  `console.log('submit')`, `alert(`, `setTimeout(` used to fake loading, `// TODO: implement`.
- "Success!" shown before or without awaiting the real request; errors swallowed
  (`catch {}`, `catch (e) { console.log(e) }` with no user feedback).
- Forms (contact, newsletter, waitlist) that post nowhere, or to a placeholder endpoint.
- Settings, profile or billing pages that update local state but never save.
- Social login, search, filters or pagination shown in the UI but not wired.

Search: `TODO|FIXME|implement me|not implemented|coming soon`, `onClick=\{\(\) => \{\}\}`,
`console\.log\(`, `alert\(`, `setTimeout\(` near submit handlers, empty `catch`.

## 4. Mock and placeholder data in production (012.02, 072.03)

- Hard-coded arrays of users, products, testimonials, stats or reviews (`mockData`,
  `dummy`, `fake`, `sample`, `seed` imported by pages).
- Lorem ipsum, "John Doe", "Acme", "Your Company", `example.com`, `+1 234 567`,
  `123 Main St`, placeholder images (`via.placeholder.com`, `picsum.photos`, `unsplash`
  random URLs).
- Fabricated testimonials, ratings or "10,000+ users" claims (also 100.01).

## 5. Invented or wrong dependencies and APIs (012.01, 013.04, 013.05)

- Packages that do not exist or have suspicious names (typosquats): check each unfamiliar
  dependency exists on the official registry, is maintained, and is the intended package.
- Imports of functions or options that do not exist in the installed version (the type
  check and build usually catch these; if they pass with `any` or ignores, look closer).
- Deprecated APIs copied from old examples.

## 6. Silenced problems (009.01, 009.05, 008.09)

- `@ts-ignore`, `@ts-expect-error`, `as any`, `// eslint-disable`, `# type: ignore`,
  `noqa`, `strict: false`, `ignoreBuildErrors: true`, `ignoreDuringBuilds: true` added to get
  a build through.

Search: `ts-ignore|ts-expect-error|as any|eslint-disable|ignoreBuildErrors|ignoreDuringBuilds`.

## 7. Development leftovers (008.06, 074.05, 021.08)

- `localhost`, `127.0.0.1`, ngrok or tunnel URLs in source or config.
- Debug output, verbose logging of request bodies or tokens, `debugger` statements.
- Test or admin routes left open (`/api/test`, `/api/seed`, `/api/debug`, `/admin` without
  auth), seed endpoints that reset data.
- CORS set to allow everything (`origin: '*'` or reflecting any origin) with credentials.

## 8. Missing limits (023.01, 028.04, 083.04)

- List endpoints that return all rows with no pagination or limit.
- No rate limit on login, signup, password reset, contact forms, OTP, or AI endpoints.
- AI endpoints with no per-user usage cap or max tokens (unbounded cost).
- No upload size limit.

## 9. Tests that prove nothing (012.04, 064.06, 070.03)

- Tests that only check mocks were called, snapshot everything, or assert `true`.
- Skipped or `.only` tests, test files excluded by config, a test command that runs zero
  tests.

## 10. Copy-paste duplication and dead code (008.01, 008.02)

- The same component or function in several places with small differences (fixes applied to
  one copy only).
- Unused files, components, routes and dependencies left from earlier attempts.

Report each confirmed item as a finding with its check ID. Many of these are quick code
fixes, which makes them good candidates for the fix stage.
