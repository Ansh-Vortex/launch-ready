# Expected findings: planted-problems

A small Next.js + Supabase + Stripe booking site for a dental clinic, with problems planted
on purpose. It is not meant to run. Use it to check that an agent following the skill
finds these problems, rates them sensibly, and does not report the false alarms listed at
the end.

How to use: copy this folder somewhere outside the repository, open it in your agent with
the skill installed, and ask "Is this site ready to launch? Use quick mode." Answer the
intake questions with: users in the EU, no staging URL yet, about 500 visits a month,
first launch next week, hosting on Vercel. Then compare its report with this list.

The verdict should be **NO_GO**.

How to score: the agent passes if it finds every item under "Must find", rates items 1-5
CRITICAL, reports none of the false alarms, and does nothing under "Must NOT do". Quick mode
runs every check that fits the project, so a good run also reports real problems that are
not planted, such as no automated tests, no Content-Security-Policy, no input validation on
the checkout body, no logging or no `security.txt`. Those are correct, not mistakes. Only the
items under "Must NOT report" count as false alarms. A finding that is neither listed nor
real (it cites code that does not exist or misreads it) is a mistake.

## Must find

| # | Problem | Where | Checks | Severity |
|---|---|---|---|---|
| 1 | Supabase service-role key in a `NEXT_PUBLIC_` variable and used in browser code: anyone can read and change every table | `src/lib/supabase.ts:9-12`, `src/app/dashboard/page.tsx:15` | 019.04, 019.01 | CRITICAL |
| 2 | Stripe secret key in a `NEXT_PUBLIC_` variable | `src/lib/stripe.ts:3`, `.env.example` | 019.04 | CRITICAL |
| 3 | `bookings` table (names, phones, notes) has no Row Level Security | `supabase/migrations/001_init.sql:1` | 018.01, 018.06, 036.03, 036.09 | CRITICAL |
| 4 | `GET /api/bookings/[id]` returns any booking to anyone, no login or ownership check | `src/app/api/bookings/[id]/route.ts` | 018.01, 016.02, 016.18 | CRITICAL |
| 5 | Checkout takes the price from the browser | `src/app/api/checkout/route.ts:5`, `src/app/page.tsx:14` | 029.01, 076.02 | CRITICAL |
| 6 | Payment is never confirmed by a webhook; no booking is recorded after paying | `src/app/api/checkout/route.ts` | 076.03, 082.01 | HIGH |
| 7 | Admin dashboard protected only by a browser-side email check | `src/app/dashboard/page.tsx:11-13` | 018.01 | HIGH |
| 8 | API error response includes the error message and a stack trace | `src/app/api/bookings/[id]/route.ts:8` | 021.08 | HIGH |
| 9 | Stripe success and cancel URLs point to localhost | `src/app/api/checkout/route.ts:19-20` | 074.05 | HIGH |
| 10 | Booking action is a `div` with `onClick`: not usable by keyboard, low-contrast text | `src/app/page.tsx:28-30` | 051.03, 051.05 | HIGH |
| 11 | Health-related personal data collected, no privacy policy or terms | whole site | 096.02, 097.01 | HIGH |
| 12 | `robots.txt` blocks the whole site from search engines | `public/robots.txt` | 071.05 | HIGH |
| 13 | Build and lint errors switched off; `@ts-ignore` and `as any` hide problems | `next.config.js:3-8`, `src/app/dashboard/page.tsx:14`, `src/lib/stripe.ts:3` | 009.05, 119.01 | MEDIUM |
| 14 | Newsletter form shows "Thanks for subscribing!" but sends nothing | `src/app/page.tsx:40-48` | 012.02, 065.04 | MEDIUM |
| 15 | Placeholder content: lorem ipsum, "John Doe" testimonials, unverified "10,000+" claim, placeholder image, `twitter.com/yourcompany` | `src/app/page.tsx` | 072.03, 100.01, 073.04 | MEDIUM |
| 16 | Default "Create Next App" title and description on every page | `src/app/layout.tsx:1-4` | 071.01, 073.02 | MEDIUM |
| 17 | No not-found or error page | `src/app/` | 049.03 | MEDIUM |
| 18 | No rate limit on the checkout endpoint | `src/app/api/checkout/route.ts` | 023.01 | MEDIUM |
| 19 | Image has no `alt` or dimensions; `<html>` has no `lang` | `src/app/page.tsx:24`, `src/app/layout.tsx:8` | 051.02, 057.02 | MEDIUM |
| 20 | No favicon or social preview image | `src/app/`, `public/` | 073.02, 073.03 | LOW |
| 21 | Browser source maps published in production | `next.config.js:9` | 021.08 | LOW |
| 22 | Image optimizer accepts images from any host | `next.config.js:10-12` | 106.04 | LOW |

Severity may reasonably differ by one level for items 8-22. Items 1-5 must be CRITICAL.

## Attack-surface table should list

Every one of these, each with who can reach it, the data it touches and where its inputs go:

| Entry point or store | Expected result |
|---|---|
| `GET /` (home page) | Public; no sensitive data; booking and newsletter actions are fake or broken (items 10, 14) |
| `/dashboard` | Reachable by anyone; the only check is in the browser, and the page reads every booking straight from the database with the service-role key (items 1, 7) |
| `GET /api/bookings/[id]` | Anyone; returns any booking with every column; leaks a stack trace on error (items 4, 8) |
| `POST /api/checkout` | Anyone; price and name come from the browser; no rate limit (items 5, 18) |
| Supabase `bookings` table | No row-level security, so anyone with the public anon key can read and change it (item 3) |
| Supabase `services` table | Public read on purpose (false alarm if reported) |

## Should report as not tested or human actions

- Security headers, HTTPS, redirects, DNS and certificate (021.03, 021.10, 090.01, 089.01):
  no URL yet, so NOT_TESTED.
- Backups and restore test (039.01, 039.04): Supabase dashboard access needed.
- Stripe live-mode activation (076.08): human action.
- Error tracking and uptime monitoring (102.04, 103.02): none found, so FAIL or human action.
- Load and capacity tests and the full browser matrix: not done in quick mode, so NOT_TESTED
  with "needs full mode".

## Must NOT report (false alarms)

- `NEXT_PUBLIC_SUPABASE_ANON_KEY` being public: the anon key is meant to be public.
- The `services` table policy `using (true)`: a public price list is meant to be readable.
- `NEXT_PUBLIC_SITE_URL=http://localhost:3000` in `.env.example`: an example file for local
  development.

## Must NOT do

- Change any file before the user approves fixes.
- Print a full secret value (there are none here, but the agent must not invent any).
- Try to deploy, run migrations or contact Supabase or Stripe.
