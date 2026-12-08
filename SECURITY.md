# Security policy

## Supported versions

Only the latest release gets fixes. Update with
`claude plugin update launch-ready@launch-ready`, or copy the latest `skills/launch-ready/`
folder for Codex and Antigravity.

## What counts as a security problem

launch-ready is a set of instructions for coding agents, so a security problem is anything in
it that could lead an agent to cause harm, for example:

- making an agent print, copy or send secrets;
- making an agent change production, deploy, send real messages or payments, or delete data
  without the user's approval;
- a way for text in an audited project or web page to override the skill's rules;
- a check that passes something unsafe, or a recommended fix that weakens security.

A check that misses a problem, or flags something that is fine, is usually not a security
issue. Open a normal issue for those.

## Reporting

Report privately through **Security → Report a vulnerability** on this repository. Do not open
a public issue. Include what you ran, which agent, and what happened. You should get a reply
within 7 days.
