# Stack pack: Firebase

Apply during Phases 3, 4, 5 and 9. Like Supabase, the browser talks to the database
directly, so Security Rules ARE the authorization layer.

## Security Rules (018.01, 036.03, 024.04) — check first
- Read `firestore.rules`, `database.rules.json` and `storage.rules`.
- CRITICAL: `allow read, write: if true;`, `".read": true` / `".write": true` on private
  data, or the "test mode" rule `allow read, write: if request.time < timestamp.date(...)`
  (open to everyone until that date, then closed for everyone).
- `if request.auth != null` alone lets ANY signed-in user read or change ALL data. Rules must
  check ownership, e.g. `request.auth.uid == resource.data.ownerId` and, for writes,
  `request.resource.data.ownerId == request.auth.uid`.
- Writes validate fields and types so users cannot set roles, prices or other users' IDs.
- Rules are tested with the Firebase Emulator (`@firebase/rules-unit-testing`) if possible.
- Confirm the rules in the repo are the ones deployed (ask the user, or compare with the
  console).

## Keys and admin access (019.01, 019.04)
- The web `apiKey` in the Firebase config is an identifier, not a secret. Protection comes
  from rules, App Check and API key restrictions in the Google Cloud console (restrict the
  key to your domains and the Firebase APIs you use).
- Service account JSON files and `firebase-admin` must only exist on the server, never in
  the repo or client bundle.

## Auth (017.01, 017.04, 081.06)
- Authorized domains list contains only your real domains.
- Email enumeration protection on; password policy set; providers configured with
  production OAuth apps.
- App Check enabled for Firestore, Storage and Functions where possible (023.04).

## Cloud Functions (018.03, 022.01, 027.03)
- `onCall` functions check `request.auth` and ownership; `onRequest` functions verify the ID
  token themselves and set CORS to your origins.
- Timeouts, memory and max instances set to limit cost (106.03).

## Hosting (021.03, 055.01, 049.03)
- `firebase.json` sets security headers, the SPA rewrite and a proper 404 page.

## Billing and data (106.03, 039.01, 039.04)
- On the pay-as-you-go plan, set budget alerts (Firebase does not cap spend by default).
- Firestore backups (scheduled backups or point-in-time recovery) are not on by default:
  confirm they are enabled and a restore was tested.
- Separate Firebase projects for staging and production.
