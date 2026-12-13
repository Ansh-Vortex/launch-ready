# Phase 10: Legal, privacy and trust

What the law and users expect. The target countries from the intake decide what applies.

How to work this phase:
- Check the pages exist, are linked from the footer, and match what the site actually does (e.g. the privacy policy lists the analytics and services really used).
- Check trackers do not load before consent where consent is required.
- Never present legal conclusions as certain. Flag questions for a qualified person.

Record a status for every check of every applicable section in the progress file:
PASS, FAIL, FIXED_VERIFIED, NOT_APPLICABLE (with reason), NOT_TESTED (with reason), BLOCKED or ACCEPTED_RISK.
Baseline checks (SKILL.md) inside this phase are done first.

## 096. Legal documents and business disclosures

Applies when: always.

- [096.01] Determine applicable requirements by business model, jurisdiction, users and data handling.
- [096.02] Privacy Policy, Terms of Service, Cookie Policy and Acceptable Use Policy where appropriate.
- [096.03] Refund/cancellation/return/shipping policies, subscription renewal terms, pricing/tax disclosures.
- [096.04] Community guidelines, copyright, open-source notices, contact info, age restrictions and disclaimers where applicable.
- [096.05] Accessibility statement and data processing agreements where required.
- [096.06] Verify legal text matches actual product behavior; version and record policy changes/acceptance as required.
- [096.07] Escalate legal questions for qualified review; do not claim automatic compliance.

## 097. Data privacy and user rights

Applies when: always.

- [097.01] Inventory personal/sensitive data, purposes, storage locations, recipients and retention periods.
- [097.02] Minimize collection, verify applicable legal basis, consent and withdrawal mechanisms.
- [097.03] Cookie consent and blocking of nonessential trackers before consent where required.
- [097.04] Access, correction, deletion and portability mechanisms where required; verify account deletion behavior.
- [097.05] Encryption, access control, redaction, retention/destruction and privacy of logs/analytics/backups.
- [097.06] Review international data transfers, third-party processing, children's privacy and breach procedures.
- [097.07] Verify consent preferences persist and trackers honor them; avoid exposing user data in error reports.

## 100. User trust, transparency and accessibility of policies

Applies when: always.

- [100.01] Accurate marketing claims, real testimonials, transparent costs and functioning support channels.
- [100.02] Clear consent, cancellation, refund, account deletion and privacy controls.
- [100.03] Verify policies are discoverable, accessible and consistent with actual workflows.
- [100.04] Avoid deceptive design, fake urgency, fabricated metrics and misleading AI-generated content.

## 099. Content and software licensing

Applies when: always.

- [099.01] Review source/dependency licenses and compatibility with distribution/commercial use.
- [099.02] Review fonts, icons, images, videos, audio, datasets, templates and generated assets.
- [099.03] Verify attribution, redistribution rights, license notices and provenance where necessary.
- [099.04] Identify unknown or incompatible licenses; avoid removing required notices.

## 098. Regulatory and industry compliance

Applies when: the project is in a regulated area (health, finance, education, children, government).

- [098.01] Identify applicable privacy, payment, accessibility, consumer protection and industry-specific obligations.
- [098.02] Map technical controls to relevant requirements and identify gaps or missing evidence.
- [098.03] Review contractual/vendor requirements, data residency and retention obligations.
- [098.04] Formal legal conclusions, PCI attestations, SOC 2/ISO certifications and accessibility conformance claims require appropriate qualified review.

## 123. India-specific requirements

Applies when: the business is based in India or serves users in India.

- [123.01] Triage Indian law and record each as applies, does not apply or unsure (unsure is flagged for a qualified person): the Digital Personal Data Protection Act 2023 and DPDP Rules 2025 (check which obligations are in force on the launch date), the Consumer Protection Act 2019 and Consumer Protection (E-Commerce) Rules 2020 when selling goods or services online, the IT Act 2000 and IT Rules 2021 when hosting user content, CERT-In directions, Legal Metrology rules for packaged goods, GST invoicing, and RBI rules for payments.
- [123.02] Business disclosures for online sellers (E-Commerce Rules): legal entity name, geographic address of the head office and branches, and customer care email and phone are visible on the site, in the footer or a contact page linked from it. Marketplaces show seller details; product pages show the total price including all charges, and the country of origin for goods.
- [123.03] Grievance officer: name, designation and contact details are published, with a working way to file a complaint. E-commerce complaints are acknowledged within 48 hours and resolved within one month; sites hosting user content follow the IT Rules grievance process; DPDP requires a published contact for data protection questions.
- [123.04] DPDP notice and consent: every form that collects personal data shows or links a plain notice of what is collected, why, how to withdraw consent and how to complain to the Data Protection Board. Consent is a clear action (an unticked checkbox), separate for each optional purpose such as marketing, never pre-ticked or bundled with the terms, and as easy to withdraw as to give. Only data needed for the stated purpose is collected.
- [123.05] DPDP children and retention: users under 18 need verifiable parental consent, and are not tracked, behaviorally monitored or targeted with ads. Personal data is erased once its purpose is served. A breach process notifies the Data Protection Board and affected users.
- [123.06] CERT-In: logs needed to investigate incidents are kept for 180 days, and a process exists to report reportable cyber incidents to CERT-In within 6 hours of noticing them.
- [123.07] Dark patterns (CCPA Guidelines for Prevention and Regulation of Dark Patterns, 2023): none of false urgency (fake countdown timers or "only 2 left"), basket sneaking, confirm shaming, forced action, subscription traps, interface interference, bait and switch, drip pricing or hidden charges, disguised ads, nagging, trick questions, SaaS billing traps or rogue malware.
- [123.08] Claims and reviews: superlatives such as "India's No. 1" or "best" appear only with current, independent evidence that can be shown on request (ASCI Code). Reviews and ratings are from real customers, paid or incentivized reviews are disclosed, and negative reviews are not hidden (IS 19000:2022). Paid and influencer content is labeled as an ad.
