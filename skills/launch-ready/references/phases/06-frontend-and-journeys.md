# Phase 6: Pages, user journeys, UX and accessibility

What users actually touch. Every page, every button, every form.

How to work this phase:
- Build a page/route inventory first, then walk the critical journeys (065.01-065.03) before anything cosmetic.
- If a browser automation tool is available (Playwright, a built-in browser), run the site locally or on staging and click through. If not, review the source and mark interaction checks NOT_TESTED with that reason.
- Check each visible button and form leads to a real action (see references/ai-code-pitfalls.md for fake handlers).
- Responsive: check at least 375, 768, 1280 and 1920 px widths when a browser is available.
- Accessibility: run axe or equivalent if available; keyboard-test the main journey. Automated scans never prove WCAG conformance.
- Design and visual polish: follow the visual review below. Reading code alone cannot prove a page looks right.

## Visual review with screenshots

Used for 044 (design system), 045 (visual polish), 046 (responsive) and 048 (micro-interactions).
Do it after the journeys work, so you are not polishing a broken page.

1. **Get a browser.** Use any browser tool you have: a built-in browser, a Playwright or Chrome
   DevTools MCP server, or Playwright if the project already has it. Do not install a browser or a
   new dependency without asking (references/fixing.md).
2. **Open the site.** Run it locally with the project's own dev or start script, or use the
   staging URL from `project.md`. Prefer staging or local over production, and never submit
   forms or make payments on production.
3. **Choose pages.** The homepage, every page in the critical journeys, one page of each kind
   (list, detail, form, dashboard, checkout), the 404 page, and the empty, loading and error
   states you can reach. Use test accounts, never real user data.
4. **Take screenshots** of each page at 375, 768, 1280 and 1920 px wide (quick mode: 375 and
   1280), full page. If the site has light and dark themes, take both. Save them as
   `.launch-ready/screenshots/{page}-{width}[-dark].png`.
5. **Look at every screenshot** and note, with the page and width:
   - edges that do not line up, uneven spacing, text not on a shared baseline (045.01)
   - overlapping or cut-off elements, text spilling out of buttons or cards (045.02)
   - stretched, blurry, broken or missing images; icons out of line (045.03)
   - leftover placeholder text, lorem ipsum, stock or framework default images (045.05)
   - fonts, colors, buttons, corners and shadows that differ between pages (044.01-044.03)
   - menus, tables, forms and long text that break on small screens (046.02, 046.04)
6. **Check what screenshots miss.** At each width, run in the page:

   ```js
   // sideways scrolling: true means something is wider than the screen
   document.documentElement.scrollWidth > window.innerWidth
   // content jumping while the page loads: reload, run this, wait 5 s, then read window.__cls (target <= 0.1)
   new PerformanceObserver(l => l.getEntries().forEach(e => { if (!e.hadRecentInput) window.__cls = (window.__cls || 0) + e.value })).observe({ type: 'layout-shift', buffered: true })
   ```

   Open every menu, dropdown, tooltip and modal near the screen edges (045.04). Hover, focus and
   click the main buttons (048.01). Reload with dark mode set and watch for a flash of the wrong
   theme (045.06). Turn on reduced motion and check animations calm down (048.04).
7. **Record evidence.** Each visual finding names the screenshot that shows it. A design check is
   PASS only if you looked at the screenshots for it; never pass one from code alone.

If no browser is available, still review the code for signs of trouble: fixed widths and heights
on elements that hold text, images without width and height, hardcoded z-index values, missing
overflow handling, and styles that bypass the project's design tokens. Report what you find,
then mark the checks that need eyes NOT_TESTED ("no browser tool; needs a visual review") and
list in the report the pages and widths the user should look at themselves.

Screenshots can show personal data. Keep them inside `.launch-ready/` and out of any public
repository (007.05).

Record a status for every check of every applicable section in the progress file:
PASS, FAIL, FIXED_VERIFIED, NOT_APPLICABLE (with reason), NOT_TESTED (with reason), BLOCKED or ACCEPTED_RISK.
Baseline checks (SKILL.md) inside this phase are done first.

## 065. Manual functional user journeys

Applies when: always.

- [065.01] Homepage, navigation, registration, login/logout, verification, recovery and profile/settings.
- [065.02] Search/filter/sort/pagination, CRUD, upload/download, notifications, sharing and invitations.
- [065.03] Permissions, account deletion, export, checkout, subscription, refunds and admin/support workflows.
- [065.04] Test every applicable visible button, form, link, menu and critical user journey.
- [065.05] Verify intended side effects in backend/database, not only UI messages.

## 049. Application states and error pages

Applies when: always.

- [049.01] Default, loading, empty, partial-data, success, error, offline, unauthorized, disabled and retrying states.
- [049.02] Expired sessions, rate limits, maintenance, not found, upload progress and pending payment states.
- [049.03] Appropriate 400, 401, 403, 404, 429, 500 and 503 behavior and actual HTTP status codes.
- [049.04] Avoid endless loading, blank screens, misleading success and inaccessible recovery paths.
- [049.05] Verify error boundaries, stale data warnings, retry/cancel actions and graceful degradation.

## 047. User experience and navigation

Applies when: always.

- [047.01] Clear page hierarchy, primary/secondary actions, active navigation and predictable workflows.
- [047.02] Working links, deep links, back/forward navigation, scroll restoration and filter/search state preservation.
- [047.03] Reduce unnecessary clicks, fields and confusing decisions; provide contextual onboarding and instructions.
- [047.04] Provide understandable errors, recovery actions, accurate confirmations and transparent pricing/actions.
- [047.05] Warn about unsaved changes; confirm destructive actions and provide undo where suitable.
- [047.06] Avoid dark patterns, misleading controls, forced consent and accidental purchases.

## 050. Forms and input UX

Applies when: always.

- [050.01] Correct input types, labels, autocomplete, required markers, placeholders and mobile keyboards.
- [050.02] Client/server validation, field-level errors, summary where needed and accessible status announcements.
- [050.03] Support password managers, paste, keyboard submission and sensible focus management.
- [050.04] Preserve user input on recoverable failures; prevent double submission.
- [050.05] Handle whitespace, Unicode, long values, names, international addresses/phone numbers and numeric ranges.
- [050.06] Test autofill, disabled/read-only inputs, browser validation, multi-step forms and unsaved drafts.

## 048. Micro-interactions

Applies when: always.

- [048.01] Button/link hover, active, focus, disabled and loading states; correct pointer/cursor behavior.
- [048.02] Input focus/error states, password visibility, clipboard feedback and clear validation.
- [048.03] Loading indicators, skeletons, progress, success/error toasts and consistent notification positioning.
- [048.04] Appropriate animation timing, reduced-motion behavior, dropdown/modal transitions and tooltip triggers.
- [048.05] Escape handling, modal focus trap/restoration, background scroll lock and outside-click behavior where appropriate.
- [048.06] Prevent duplicate submission and preserve control state while requests are pending.

## 051. Accessibility

Applies when: always.

- [051.01] Target applicable WCAG 2.2 AA requirements; map checks to criteria and distinguish automated/manual coverage.
- [051.02] Semantic HTML, headings, landmarks, page language, alt text, link/button names and labels.
- [051.03] Appropriate ARIA, keyboard navigation, logical focus order, visible/unobscured focus and no traps.
- [051.04] Accessible dialogs, menus, dropdowns, tables, charts, status messages, toasts and form errors.
- [051.05] Text/non-text contrast, no color-only information, reduced motion and avoidance of harmful flashing.
- [051.06] Skip links, touch targets, zoom, text resize, reflow, keyboard-only workflows and accessible authentication.
- [051.07] Captions/transcripts and alternatives for relevant media; avoid inaccessible CAPTCHA alternatives.
- [051.08] Test with axe or equivalent and manual keyboard/screen-reader review when available.
- [051.09] Verify accessibility regressions; automated scans do not prove WCAG conformance.

## 046. Responsive design

Applies when: always.

- [046.01] Test representative widths: 320, 375, 390, 430, 768, 1024, 1280, 1440, 1920, 2560 and 3440 CSS pixels as applicable.
- [046.02] Test navigation, menus, sidebars, cards, forms, tables, charts, images, typography, modals and checkout.
- [046.03] Test portrait/landscape, zoom, device pixel ratios, mobile keyboard, safe-area insets and dynamic viewport heights.
- [046.04] Test touch target sizes, long text/filenames, horizontal overflow, sticky elements and scroll behavior.
- [046.05] Test actual devices when available; distinguish browser emulation from physical-device verification.

## 052. Browser compatibility and progressive enhancement

Applies when: always.

- [052.01] Test supported Chrome, Edge, Firefox, Safari, Android Chrome and iOS Safari versions.
- [052.02] Review CSS, JS and browser API support, feature detection, appropriate fallbacks/polyfills.
- [052.03] Test private browsing, disabled cookies, restricted storage and common content blockers where relevant.
- [052.04] Handle missing APIs, JS failures and low-capability browsers gracefully according to product requirements.
- [052.05] Verify downloads, navigation, forms, permissions and cross-browser layout; record actual browser engines tested.
- [052.06] Verify authentication works when third-party cookies are blocked (Safari ITP, Firefox ETP, Chrome settings); prefer same-site API/auth domains and test cross-site and embedded login flows.

## 066. Boundary and edge cases

Applies when: always.

- [066.01] Empty/missing/null inputs, wrong types, very long strings, Unicode, emojis and invalid email/date values.
- [066.02] Leap years, timezones/DST, negative/large numbers, decimal precision and integer limits.
- [066.03] Empty/large result sets, duplicates, malformed files and unsupported formats.
- [066.04] Repeated clicks/requests, refresh/navigation mid-operation, multiple tabs and concurrent actions.
- [066.05] Expired sessions, revoked permissions, deleted accounts/resources and unknown routes/parameters.
- [066.06] Slow/offline network, provider/database/cache outage, restarts, expired credentials, quota exhaustion and full storage.
- [066.07] Interrupted payments, duplicate confirmations, delayed async results and out-of-order events.

## 043. Frontend engineering

Applies when: always.

- [043.01] Reusable components, consistent architecture, component boundaries, lifecycle, keys and event handling.
- [043.02] Validate effect dependencies, form state, async state, rendering and error boundaries.
- [043.03] Prevent stale closures, unnecessary re-renders, hydration mismatches and excessive client-side JS.
- [043.04] Clean up timers/listeners/subscriptions; remove duplicate components, unused assets and development UI.
- [043.05] Verify browser console, network failures and server/client rendering behavior.

## 044. Design system integrity

Applies when: always.

- [044.01] Consistent design tokens, color palette, font family/size/weight, line height and letter spacing.
- [044.02] Consistent spacing, grid, margins, padding, border radius/color, shadows and icon family/sizes.
- [044.03] Consistent button, input, card, badge, modal, menu and tooltip variants.
- [044.04] Consistent animation durations, responsive breakpoints and stacking layers.
- [044.05] Avoid arbitrary hardcoded styles and z-index values; preserve intentional brand/design choices.

## 045. Visual design and polish

Applies when: always.

- [045.01] Check visual hierarchy, alignment, whitespace, readability, balance and baseline alignment.
- [045.02] Check overlap, clipping, overflow, horizontal scrolling, component heights and positioning.
- [045.03] Check image aspect ratio, sharpness, broken/stretched images, backgrounds and icon alignment.
- [045.04] Check dropdown, tooltip, popover and modal positioning, stacking and viewport boundaries.
- [045.05] Eliminate unintended layout shifts, placeholder assets, lorem ipsum and default framework branding.
- [045.06] Verify light/dark/system themes, contrast, theme persistence and no flash of incorrect theme.
- [045.07] Inspect actual screenshots at representative widths and compare to existing design requirements.

## 055. Frontend routing, rendering and search UX

Applies when: the site is an SPA or uses SSR/SSG/ISR.

- [055.01] Verify SPA routing, direct URL loads, route guards, nested routes, redirects and 404 fallback.
- [055.02] Verify SSR/SSG/ISR behavior, hydration, server-rendered metadata and personalized cache isolation where applicable.
- [055.03] Verify navigation during requests, route transitions, scroll behavior and lazy-loaded chunks after deployment.
- [055.04] Test search, filter, sorting, pagination, empty results and deep-linked query state.
- [055.05] Verify accessible search controls and safe rendering of highlighted user-generated text.

## 053. Internationalization and localization

Applies when: the site serves more than one language/locale or international users.

- [053.01] UTF-8/Unicode, language switching, complete translations and fallback behavior.
- [053.02] Locale-sensitive number, currency, date/time formatting, timezone and daylight-saving transitions.
- [053.03] Pluralization, text expansion, right-to-left layouts, international names/phone/address formats as applicable.
- [053.04] Correct language metadata, localized SEO, locale routing and user preference persistence.
- [053.05] Avoid hardcoded geography, currency, date parsing and assumptions about user language.

## 054. Browser storage, service workers and PWA

Applies when: the site uses browser storage, a service worker or is a PWA.

- [054.01] Review localStorage, sessionStorage, IndexedDB, cookies and sensitive browser data exposure.
- [054.02] Clear user-specific storage on logout; handle quotas, corruption and restricted storage.
- [054.03] Verify service worker registration/update, cache versioning, invalidation and private response isolation.
- [054.04] Verify manifest, icons, installation, offline fallback, push permissions and app upgrade behavior.
- [054.05] Prevent stale app shells and incompatible client/server versions after releases.
