# Launch plan: Bright Smile Dental

*Illustrative. Shows the format of `.launch-ready/launch-plan.md` for
`test/fixtures/planted-problems`, written after the fixes are done and the re-check passed.*

- Launch date and time: Tuesday, 10:00 CET (a quiet clinic morning, team available all week)
- Release: commit `a1b2c3d`, Vercel production deployment
- People: deploys: developer · watches monitoring: developer · decides rollback: clinic
  owner · answers patients: front desk

## Before launch day

- [ ] F-001 to F-012 fixed and verified; the re-check verdict is GO.
- [ ] Supabase service-role key and Stripe secret key rotated, if the old code was ever deployed.
- [ ] Stripe live mode active; live webhook endpoint added with its signing secret.
- [ ] Supabase backups on and one restore tested.
- [ ] Privacy policy published and linked in the footer.
- [ ] Error tracker and uptime monitor send a test alert to the developer's phone.
- [ ] Domain DNS TTL lowered to 300 seconds 48 hours before.

## Deploy steps

| # | Step | Command / action | Who | Check after the step |
|---|---|---|---|---|
| 1 | Apply the RLS migration to production | `supabase db push` | Developer | Bookings readable only by their owner (test account) |
| 2 | Set production environment variables on Vercel | Vercel dashboard | Developer | Names match `.env.example` |
| 3 | Promote the tested preview to production | Vercel: Promote | Developer | Production shows the new commit |
| 4 | Point the domain at Vercel | Registrar DNS | Developer | `https://` loads; `www` redirects |

## Right after deploy (first 30 minutes)

- [ ] Run launch-ready in post-deploy mode against the production URL.
- [ ] Book and pay for a cleaning with a Stripe test card, then refund it (test mode only).
- [ ] Error tracker: no new errors. Uptime monitor: green.

## Watch period

- Duration: first 72 hours
- Watch: failed payments in Stripe, errors in the error tracker, bookings without payment
- Alarming: any 5xx on `/api/checkout` or the webhook; any paid session without a booking

## Rollback

- Triggers: bookings or payments failing for more than 10 minutes
- Who decides: clinic owner, on the developer's advice
- Steps: Vercel → Deployments → previous deployment → Promote
- Database: the RLS migration is safe with the old code (it only adds policies)
- After rollback: test-book once; tell patients by email if any booking was lost
