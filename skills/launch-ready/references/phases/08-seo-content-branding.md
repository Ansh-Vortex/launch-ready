# Phase 8: SEO, content and the small details

The small-to-small items: titles, favicon, social preview, typos, placeholder text, broken links.
They are cheap to fix and embarrassing to ship.

How to work this phase:
- Search the source for placeholder content: lorem ipsum, "Your Company", "example.com", "John Doe", TODO text, default framework pages and favicons.
- Check every page has its own title and description, and that the social preview image exists and is absolute.
- Check robots/noindex is correct for the target environment: staging blocked, production open.

Record a status for every check of every applicable section in the progress file:
PASS, FAIL, FIXED_VERIFIED, NOT_APPLICABLE (with reason), NOT_TESTED (with reason), BLOCKED or ACCEPTED_RISK.
Baseline checks (SKILL.md) inside this phase are done first.

## 072. Content accuracy and editorial quality

Applies when: always.

- [072.01] Grammar, spelling, punctuation, readability, consistent terminology and brand voice.
- [072.02] Accurate product/features/prices/availability/contact details and legal disclosures.
- [072.03] Remove placeholder text, fabricated testimonials/statistics, misleading claims, obsolete announcements and duplicate content.
- [072.04] Verify hyperlinks, downloadable resources, external references and necessary attribution.
- [072.05] Verify content in empty/error states, emails, invoices and help pages.

## 073. Branding and small details

Applies when: always.

- [073.01] Correct website/app name, logo, high-resolution variants and light/dark-compatible assets.
- [073.02] Favicon, SVG favicon as appropriate, Apple touch icon, PWA icons and browser tab titles.
- [073.03] Social sharing preview image, consistent colors/typography, copyright information and footer links.
- [073.04] Correct social links, contact information, support email and custom 404/error pages.
- [073.05] Remove unwanted default framework branding, template watermarks and placeholder social profiles.
- [073.06] Verify actual browser tab, social share previews and transactional email/invoice branding.

## 071. Technical SEO

Applies when: always.

- [071.01] Unique titles/descriptions, heading hierarchy, descriptive URLs and canonical tags.
- [071.02] robots.txt, sitemap.xml, indexable canonical URL inventory and correct status codes.
- [071.03] Open Graph/social metadata, relevant structured data and validation.
- [071.04] Correct redirects, no redirect loops/chains, broken links, duplicate content or soft 404s.
- [071.05] Correct noindex/crawl directives; protect private/staging content with real authentication, not robots.txt alone.
- [071.06] Verify crawlable navigation, search rendering, mobile usability and hreflang where relevant.
- [071.07] Verify Search Console/Bing ownership and sitemap submission if authorized; monitor indexing post-launch.
- [071.08] Site replacement/migration: complete old-URL to new-URL 301 map (including high-traffic and backlinked pages), no blanket redirects to the homepage, Search Console change of address when the domain changes, and monitoring of 404s and indexing after cutover.

## 074. Links, downloads and external resources

Applies when: always.

- [074.01] Crawl internal links and check external links within safe network scope; distinguish temporary errors.
- [074.02] Verify mailto/tel links, anchors, downloads, file names/types and resource availability.
- [074.03] Check third-party fonts, scripts, images, CDN URLs, integrity, licensing and failure behavior.
- [074.04] Review target=_blank/opener behavior, unsafe URL protocols and redirect destinations.
- [074.05] Ensure no dev URLs, localhost, test links or expired signed URLs appear publicly.

## 075. Discoverability and search-specific validation

Applies when: always.

- [075.01] Review public site navigation, sitemap coverage, breadcrumbs and relevant structured data.
- [075.02] Verify robots/meta directives at actual deployed URLs and avoid indexing private parameter variants.
- [075.03] Validate language alternates, canonical domain, social cards and metadata on representative routes.
- [075.04] Test on-site search relevance, sorting/filtering, empty results and permission-aware indexing.
- [075.05] Do not guarantee rankings, indexing or search visibility merely from successful technical checks.
- [075.06] Decide an AI crawler policy (e.g., GPTBot, ClaudeBot, Google-Extended, CCBot) and express it in robots.txt; verify it does not unintentionally block search crawlers.
