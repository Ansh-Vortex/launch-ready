# Launch plan: <project name>

<!-- Written by the launch-ready skill to .launch-ready/launch-plan.md.
     Fill every section from what was found in the audit; write "unknown — ask <person>"
     rather than guessing. Commands must be the project's real commands. -->

- Launch date and time: <date, time, timezone> (avoid end of week and peak hours)
- Release: <version / commit / artifact>
- People: deploys: <name> · watches monitoring: <name> · decides rollback: <name> ·
  answers users: <name>

## Before launch day

- [ ] All CRITICAL and HIGH findings fixed and verified, or accepted in writing.
- [ ] Human actions done (provider approvals, live payment mode, email sending limits, DNS).
- [ ] Staging runs the exact release that will go live, and passed the checks.
- [ ] Backup taken and a restore tested within the last <n> days.
- [ ] DNS TTL lowered to 300 seconds at least <24-48> hours before, if the domain or host
      changes.
- [ ] Monitoring and alerts tested: someone actually received a test alert.
- [ ] Support channel ready and someone assigned to watch it.
- [ ] Announcement or user communication drafted (if any).

## Deploy steps

| # | Step | Command / action | Who | Check after the step |
|---|---|---|---|---|
| 1 | | | | |

Include database migrations in the right order relative to the code deploy (expand first,
contract later), and any cache purge or search reindex.

## Right after deploy (first 30 minutes)

- [ ] Run post-deploy checks (launch-ready post-deploy mode).
- [ ] Open the site in a private window on desktop and phone.
- [ ] Walk the critical journeys with a test account: <list from project.md>.
- [ ] Error tracker: no new error spikes. Uptime monitor: green.
- [ ] Payments/emails/webhooks: one safe test each, if approved.

## Watch period

- Duration: <e.g. first 24-72 hours>
- What to watch: <error rate, latency, signups/orders, payment failures, support inbox>
- Where: <dashboard links>
- Normal vs alarming: <e.g. error rate above 1% for 5 minutes>

## Rollback

- Triggers: <e.g. critical journey broken, data errors, error rate above X for Y minutes>
- Who decides: <name>
- Steps: <exact steps: promote previous deployment / redeploy previous tag / restore config>
- Database: <is the new schema compatible with the old code? if not, the forward-fix plan>
- After rollback: <how to verify the old version works; how to tell users>

## Contacts

| Role / service | Name or support link |
|---|---|
| Hosting | |
| Domain / DNS | |
| Database | |
| Payments | |
| Email | |
