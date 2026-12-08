# Stack pack: Next.js

Apply during Phases 2, 3, 6, 7 and 9. Each item names the check it belongs to.

## Version and advisories (013.02)
- Check the installed `next` and `react` versions against current security advisories
  (`npm audit` and the Next.js/React security advisories). Next.js and React Server
  Components have had critical issues, including a middleware authorization bypass
  (CVE-2025-29927) and remote code execution in React Server Components (December 2025).
  An unpatched version is CRITICAL when the project uses the affected feature.

## Secrets and the client boundary (019.04, 019.01)
- Every `NEXT_PUBLIC_*` variable is inlined into browser JavaScript. Secrets must never use
  this prefix.
- Server-only modules (database clients, secret-using helpers) should `import 'server-only'`
  so an accidental client import fails the build.
- Props passed from a Server Component to a Client Component are serialized into the page:
  never pass full database rows, tokens or other users' data; pass only the fields needed.

## Authorization (018.01, 016.14)
- Server Actions are public POST endpoints. Each one must check the session and ownership
  itself; a page that hides the form is not protection.
- Do not rely on middleware alone for authorization. Check auth again in the route handler,
  server action or data-access layer.
- Route handlers (`app/**/route.ts`, `pages/api/**`) each need their own auth check.

## Caching and data leaks (060.03, 055.02, 021.07)
- Personalized data must not end up in a shared cache: check `fetch` cache options,
  `unstable_cache` / `"use cache"` keys, ISR (`revalidate`) and static rendering of pages
  that read cookies or the session.
- Responses with user data need `Cache-Control: private` or `no-store` when served through a
  CDN.

## Configuration (021.03, 021.08, 057.02, 014.06)
- Security headers set in `next.config.*` `headers()`, middleware or the host.
- `poweredByHeader: false` to remove `X-Powered-By: Next.js`.
- `productionBrowserSourceMaps` is off unless intended.
- `images.remotePatterns` lists specific hosts; a wildcard lets anyone use your image
  optimizer (cost and abuse).
- `typescript.ignoreBuildErrors` and `eslint.ignoreDuringBuilds` are not `true`.

## Pages, SEO and errors (049.03, 071.01-071.03, 073.02)
- `app/not-found.tsx` and `app/error.tsx` (or `pages/404`, `pages/500`) exist and return the
  right status codes.
- Each route sets `metadata` / `generateMetadata` with its own title and description;
  `metadataBase` is set so Open Graph image URLs are absolute.
- `app/robots.ts` / `app/sitemap.ts` (or static files) exist and use the production domain.
- `app/icon.*` / `favicon.ico` and `opengraph-image.*` exist.

## Hosting (094.01-094.04)
- Self-hosting: run `next build` then `next start` (or standalone output) behind HTTPS; never
  `next dev` in production.
- `output: 'export'` disables server features (API routes, server actions, middleware):
  confirm none are used.
- Database connections from serverless functions use a pooler.
