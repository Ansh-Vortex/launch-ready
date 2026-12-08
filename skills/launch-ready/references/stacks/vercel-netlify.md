# Stack pack: Vercel and Netlify (and similar managed hosts)

Apply during Phase 9, and Phase 3 for environment variables. Most settings live in the
host's dashboard: what you cannot see goes on the human-actions list.

## Environment variables (092.01, 019.03, 094.03)
- Variables are set separately for Production, Preview and Development. Confirm production
  has every variable the code needs (compare with the names found in Phase 1).
- Preview deployments must not use production secrets or the production database.
- Variables read at build time (e.g. `NEXT_PUBLIC_*`, `VITE_*`) need a rebuild after a change;
  runtime-only variables do not.

## Preview deployments (094.03, 111.02, 071.05)
- Every branch or pull request gets a public URL by default. Protect previews (Vercel
  Deployment Protection, Netlify password/site protection) or make sure they cannot reach
  real data and are not indexed.

## Headers, redirects and routing (021.03, 090.02, 089.02, 055.01)
- Security headers are configured in `vercel.json` / framework config (Vercel) or `_headers` /
  `netlify.toml` (Netlify), and verified on the live response (live-url-checks.md step 2).
- Apex and www both added as domains, with one redirecting to the other.
- SPA rewrite to `index.html` for app routes, without masking real 404s for static paths.

## Limits and cost (085.02, 094.05, 106.03)
- Function timeout, memory, payload size and execution limits of the current plan fit the
  heaviest endpoint (uploads, AI calls, exports).
- Spend management / usage alerts set; know what happens on the plan when limits are hit
  (paused site vs automatic overage charges).
- Cron jobs: check the plan's frequency limits and that cron endpoints are protected (secret
  header) so outsiders cannot trigger them.
- Image optimization and bandwidth quotas fit expected traffic.

## Functions and data (094.04, 085.05)
- Function region is close to the database region.
- Database connections from serverless functions go through a connection pooler.

## Rollback (113.01, 112.04)
- Know how to promote the previous deployment (instant rollback) and who can do it.
- The `.vercel/` folder and Netlify state are not committed with secrets.

## Forms (Netlify) (023.03)
- Netlify Forms have spam protection (honeypot or reCAPTCHA) and notifications go to a
  monitored address.
