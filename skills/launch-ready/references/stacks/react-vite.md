# Stack pack: React with Vite (or Create React App)

Apply during Phases 2, 3, 6, 8 and 9.

## Everything in the bundle is public (019.04, 019.01)
- `VITE_*` (and `REACT_APP_*` in CRA) variables are inlined into public JavaScript. Only
  values that are safe for anyone to read may use them.
- A single-page app has no server of its own: any secret it uses is exposed. Calls needing a
  secret must go through a backend or serverless function.

## Client-only security (018.01)
- Route guards (`<ProtectedRoute>`, redirects when not logged in) only hide UI. The API or
  database rules behind each screen must enforce access themselves.

## Production build (014.04, 014.06, 021.08)
- Deploy the output of `vite build` (`dist/`). Never expose `vite` dev server or
  `vite preview` to the internet; both are for local use.
- `build.sourcemap` is off unless maps are intended to be public (or uploaded to the error
  tracker only).
- `.env.production` values are what the build uses; confirm they point to production
  services, not localhost or staging.
- `base` is set correctly if the app is served from a sub-path.

## Routing on static hosting (055.01, 049.03)
- Refreshing or opening a deep link (e.g. `/dashboard/settings`) must work: the host needs a
  rewrite to `index.html` for app routes (`_redirects`, `vercel.json` rewrites, nginx
  `try_files`).
- That rewrite makes every unknown path return 200: render a real not-found page, and where
  the host allows, return 404 for unknown paths (or set `noindex` on the not-found view).

## SEO and previews (071.01, 071.03, 073.03)
- A client-rendered SPA sends the same HTML for every route. Titles, descriptions and Open
  Graph tags set with JavaScript are not seen by social networks and many crawlers.
  For pages that need search or social previews, use prerendering/SSG or a framework with
  server rendering, or at least put correct default tags in `index.html`.

## XSS (022.03)
- Every `dangerouslySetInnerHTML` must receive sanitized HTML (e.g. DOMPurify) or trusted
  static content only.
- Links built from user input must reject `javascript:` URLs.

## Performance (056.01, 057.01)
- Check the build output for very large chunks; lazy-load routes with `React.lazy`.
- Large images in `public/` or `src/assets/` should be compressed and sized.
