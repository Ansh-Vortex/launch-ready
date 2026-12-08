# Fixing: ask first, then fix and verify

The audit never changes project files. Fixing starts only after the user approves, and
only for the findings they approved.

## 1. Show the approval list

After the report is written, show one list in chat, grouped by severity, most severe first.
Only `code` findings can be approved for fixing; list `human` and `decision` findings
separately so the user sees them, but do not offer to fix them.

```
I found 14 problems: 2 critical, 3 high, 6 medium, 3 low.

CRITICAL
F-001 [018.01] Any logged-in user can read any other user's orders.
      Where: src/app/api/orders/[id]/route.ts:12
      Fix: check that the order belongs to the logged-in user before returning it.
F-002 [019.01] Stripe secret key is in the frontend bundle.
      Where: src/lib/stripe.ts:3 (uses NEXT_PUBLIC_STRIPE_SECRET)
      Fix: move the key to a server-only variable and call Stripe from an API route.
      You must also: rotate the key in the Stripe dashboard (it is already public).

HIGH
...

Only you can do these (I can't fix them in code):
H-1 [081.06] Google login is in "Testing" mode: publish and verify the OAuth consent screen.
H-2 [039.04] Backups have never been restored: run a test restore.

Needs your decision:
D-1 [047.05] Deleting a project has no confirmation. Add a confirm dialog, or undo?

Reply with what to fix, for example: "fix all", "fix critical and high", "fix F-001, F-004".
```

Wait for the answer. Fix only what was approved. "Fix all" means all `code` findings, not
the items on the always-ask list below.

## 2. Always ask separately, even after "fix all"

Stop and ask about these one at a time, explaining the effect, before doing them:

- Deleting files, or removing code that may be used dynamically.
- Database migrations, schema changes or anything that changes stored data.
- Changing how a feature behaves or looks, beyond fixing the defect.
- Adding, removing or major-upgrading a dependency.
- Changing CI/CD, deployment, hosting or infrastructure configuration.
- Changing authentication or session behavior in a way users will notice (e.g. logging
  everyone out).
- Anything touching production, DNS, live keys or real customer data (these are normally
  human actions: give instructions instead).
- Editing files outside the project folder.

## 3. Fix

- Work in order: CRITICAL, HIGH, MEDIUM, LOW. Within a level, security and data first.
- If the project uses git and the working tree has uncommitted changes, tell the user
  before the first edit and do not touch their changed files unless a finding is in them.
  Never stash, reset or commit on their behalf unless asked.
- Make the smallest change that fixes the root cause, in the project's existing style,
  libraries and patterns. No unrelated refactoring, renaming or reformatting.
- One finding per change where practical, so each fix can be reviewed and reverted alone.
- Add a regression test for the bug when the project has a test setup and it is practical.
  The test should fail before the fix and pass after.
- Never: disable a security control, delete or loosen a test, add `@ts-ignore`, `any`,
  `eslint-disable` or similar to silence a problem, replace a real feature with a mock, or
  hard-code a value to make a check pass.

## 4. Verify each batch

After each severity level (or every 3-5 fixes):

1. Re-run the failed check(s) for the fixed findings with the same method as the audit.
2. Run the build, type check, lint and the relevant tests.
3. If everything passes, set the check status to FIXED_VERIFIED and record the evidence.
4. If a fix fails or breaks something else, revert that fix or try once more. After two
   failed attempts, stop working on it, set it back to FAIL, and explain the blocker.

## 5. Report the fixes

For each fix: finding ID, files changed, what changed in one line, how it was verified.
Then re-run the final gate (Phase 12) and give the updated verdict.
Remind the user of any human actions still open, especially key rotation for secrets that
were exposed: removing a secret from code does not make the leaked one safe.
