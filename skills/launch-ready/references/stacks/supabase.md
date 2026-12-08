# Stack pack: Supabase

Apply during Phases 3, 4, 5 and 9. On Supabase, the browser talks to the database directly
with the public anon key, so Row Level Security (RLS) and storage policies ARE the
authorization layer. Most Supabase data leaks come from the items below.

## Row Level Security (018.01, 018.06, 036.03) — check first
- RLS is enabled on EVERY table in every schema exposed through the API (normally `public`).
  A table without RLS can be read and written by anyone who has the anon key, which is
  public. CRITICAL.
- How to check, without touching production data:
  - Read the migrations in `supabase/migrations/` for `enable row level security` and
    `create policy` on each table; or
  - Ask the user to open the Supabase dashboard's Security Advisor and share the results; or
  - If the user approves and gives a read-only connection to staging, query
    `select schemaname, tablename, rowsecurity from pg_tables where schemaname = 'public';`
- Policies must restrict by user, e.g. `using (auth.uid() = user_id)`. Policies with
  `using (true)` or `with check (true)` on tables holding private data are findings.
- Check INSERT/UPDATE policies have `with check` so users cannot write rows as someone else
  or change the owner column.
- Views bypass RLS unless created with `security_invoker = true` (Postgres 15+).
- `security definer` functions run with the owner's rights and bypass RLS: they must check
  `auth.uid()` themselves, set a fixed `search_path`, and not be callable by `anon` unless
  intended.

## Keys (019.01, 019.04)
- The `service_role` key bypasses RLS completely. It must only exist on the server
  (server routes, edge functions, backend). In any client bundle or `NEXT_PUBLIC_`/`VITE_`
  variable it is CRITICAL; the key must be rotated.
- The anon/publishable key is meant to be public; safety depends on RLS.

## Storage (024.04, 040.03)
- Buckets holding private files are not public, and have storage policies limiting access
  by user (e.g. folder named by `auth.uid()`).
- Upload size and allowed MIME types are limited per bucket.

## Auth settings (017.01-017.05, 081.06) — usually dashboard, so human actions
- Email confirmation on for sign-ups, unless intentionally off.
- Site URL and redirect URL allowlist contain only your real domains (no wildcards to
  third-party hosts, no leftover localhost in production).
- Custom SMTP configured for production: the built-in email service is limited and meant
  for testing (079.07).
- Leaked-password protection, minimum password length, OTP expiry and rate limits reviewed.
- Social providers configured with production OAuth apps that are published/verified.

## Edge functions and realtime (018.03, 032.01)
- Edge functions verify the JWT (or deliberately do not, with their own check).
- Realtime subscriptions only deliver rows the user may read (they follow RLS when enabled).

## Data and operations (039.01-039.04, 085.02, 092.01)
- Check the plan's backup and point-in-time recovery coverage, and whether a restore was
  tested. Free-tier projects can be paused after inactivity: confirm the plan fits
  production.
- Separate Supabase projects for staging and production.
- Use the Performance Advisor / indexes on columns used in RLS policies and filters (RLS
  without indexes gets slow as data grows).
