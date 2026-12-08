# Example: the approval list

*Illustrative. This is the message the agent sends after the audit of
`test/fixtures/planted-problems`, before changing any file.*

---

Audit finished (quick mode). **Verdict: NO_GO.** The site is not safe to launch yet.

I found 22 problems: 5 critical, 7 high, 7 medium, 3 low.
Full report: `.launch-ready/report.md`.

**CRITICAL**

- **F-001** [019.04] The Supabase service-role key is in a public variable and used in browser code. Anyone can read and change every table.
  - Where: `src/lib/supabase.ts:9`, `src/app/dashboard/page.tsx:15`
  - Fix: remove `supabaseAdmin` from client code; load bookings through a server route that checks the user is staff; rename the variable to `SUPABASE_SERVICE_ROLE_KEY`.
  - You must also: rotate the service-role key in Supabase if this code was ever deployed.
- **F-002** [019.04] The Stripe secret key is in a public variable.
  - Where: `src/lib/stripe.ts:3`
  - Fix: rename it to `STRIPE_SECRET_KEY` and import Stripe only on the server.
- **F-003** [018.06] The `bookings` table (names, phone numbers, notes) has no Row Level Security.
  - Where: `supabase/migrations/001_init.sql:1`
  - Fix: a new migration that enables RLS, with a policy so patients see only their own bookings.
  - This is a database migration, so I'll ask again before writing it.
- **F-004** [018.01] `/api/bookings/[id]` returns any booking to anyone.
  - Where: `src/app/api/bookings/[id]/route.ts`
  - Fix: require login and return the booking only to its owner or staff.
- **F-005** [029.01] The checkout uses the price sent by the browser, so anyone can pay $0.01.
  - Where: `src/app/api/checkout/route.ts:5`
  - Fix: send only the service ID and look up the price in the `services` table on the server.

**HIGH**

- **F-006** [076.03] Payments are never confirmed and no booking is saved after paying. Fix: add a Stripe webhook route that verifies the signature and creates the booking.
- **F-007** [018.01] The admin dashboard is protected only in the browser. Fix: check staff role on the server (covered by the F-001 fix).
- **F-008** [021.08] API errors return the error message and a stack trace. Fix: return a generic error and log the details.
- **F-009** [074.05] Stripe success and cancel URLs point to localhost. Fix: build them from `NEXT_PUBLIC_SITE_URL`.
- **F-010** [051.03] The booking "button" is a `div`: keyboard users can't book, and the grey text is hard to read. Fix: use a real `button` with readable contrast.
- **F-012** [071.05] `robots.txt` blocks the whole site from search. Fix: allow crawling and add a sitemap.

**MEDIUM and LOW:** F-013 to F-022 (build errors switched off, a fake newsletter form, placeholder content, default page titles, no 404 page, no rate limit, missing alt text, no favicon or social image, public source maps, image optimizer open to any host). Details are in the report.

**Only you can do these:**

- H-1 [096.02] You collect health-related data from EU patients. You need a privacy policy, and probably legal advice (F-011).
- H-2 [076.08] Activate Stripe live mode (business verification, payout account).
- H-3 [039.04] Confirm Supabase backups are on, and do one test restore.
- H-4 [102.04] Choose an error tracker and uptime monitor. I can add the code once you pick one.

**Needs your decision:**

- D-1 [072.03] The testimonials and the "10,000+ patients" claim look invented. Remove them, or replace them with real ones?

Reply with what to fix, for example "fix all", "fix critical and high", or "fix F-001, F-005".
