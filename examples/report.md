# Launch readiness report: Bright Smile Dental

*Illustrative and shortened. Shows the format of `.launch-ready/report.md` for
`test/fixtures/planted-problems`, before any fixes.*

Date: 2026-12-08 · Mode: quick · Revision: no git · Target: source code only (no URL yet)

## Summary (plain language)

**Safe to launch? No.**

Right now, anyone could read every patient's name, phone number and notes, change any
booking, and pay whatever price they like. These are five serious problems in code that
handles patient data and payments, and all five can be fixed in code. Paid bookings are also
never saved, so the clinic would take money without recording the appointment. Before
launch you also need a privacy policy, Stripe live mode switched on, and a tested backup.

Biggest risks:
1. Patient data open to anyone (F-001, F-003, F-004).
2. Payments can be underpaid, and paid bookings are lost (F-005, F-006).

What you need to do yourself: privacy policy (H-1), Stripe activation (H-2), backup test
(H-3), choosing monitoring (H-4).

## Verdict

- Decision: **NO_GO**
- Reason: 5 unresolved CRITICAL findings (F-001 to F-005).

## Coverage

| | Applicable | Checked | Pass | Fail | Fixed & verified | Not tested | Blocked | Accepted |
|---|---|---|---|---|---|---|---|---|
| Baseline | 38 | 25 | 6 | 19 | 0 | 13 | 0 | 0 |
| All checks (quick mode) | 431 | 352 | 300 | 52 | 0 | 79 | 0 | 0 |

Attack surface: 4 entry points and 2 data stores reviewed, 5 with findings (`GET /`,
`/dashboard`, `GET /api/bookings/[id]`, `POST /api/checkout`, the `bookings` table). The
full table is in `progress.md`.

Not applicable: email/SMS, uploads, AI, multi-tenant, public API, site replacement (no such
features found), and single checks for things the site does not have, such as i18n and a PWA.

## Findings

### F-001 Supabase service-role key exposed to the browser — CRITICAL (confidence HIGH)
- Check: [019.04], [019.01]
- Where: `src/lib/supabase.ts:9-12`; used in `src/app/dashboard/page.tsx:15`
- Problem: the key that bypasses all database security is in a `NEXT_PUBLIC_` variable, so
  it is built into the public JavaScript. Anyone can copy it and read or change every table.
- Evidence: `NEXT_PUBLIC_SUPABASE_SERVICE_ROLE_KEY` read in `supabase.ts:11`; the file is
  imported by a `'use client'` page.
- Fix: move admin reads to a server route that checks the user is staff; rename the
  variable to `SUPABASE_SERVICE_ROLE_KEY`; never import it in client components.
- Status: open. Human action: rotate the key if this code was ever deployed.

### F-005 Checkout trusts the price sent by the browser — CRITICAL (confidence HIGH)
- Check: [029.01], [076.02]
- Where: `src/app/api/checkout/route.ts:5`
- Problem: the server charges whatever `price` the request contains.
- Evidence: `unit_amount: price` taken directly from `await req.json()`.
- Fix: accept a service ID only, read `price_cents` from the `services` table on the server.
- Status: open.

*(F-002 to F-004 and F-006 to F-022 follow in the same format.)*

## Could not be checked

| Check | Why | What would make it checkable |
|---|---|---|
| 021.03, 021.10, 090.01, 090.02 | No staging URL | Deploy to a preview URL and re-run |
| 039.01, 039.04 | Needs Supabase dashboard | Confirm backups and do a test restore |
| 089.01, 089.02 | Domain not chosen yet | Share the domain once registered |

## Human actions (only you can do these)

| ID | Action | Why it matters |
|---|---|---|
| H-1 | Publish a privacy policy covering patient data; get legal advice for EU health data | Legal obligation (096.02, 097.01) |
| H-2 | Activate Stripe live mode | Payments fail without it (076.08) |
| H-3 | Turn on backups and test a restore | Lost bookings can't be recovered (039.04) |
| H-4 | Choose error tracking and uptime monitoring | You won't know when the site breaks (102.04, 103.02) |

## Next steps

1. Approve the fixes for F-001 to F-012.
2. Complete H-1 to H-4.
3. Deploy to a preview URL and re-run in quick mode to cover the URL checks.
