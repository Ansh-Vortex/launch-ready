# Stack pack: Django

Apply during Phases 2, 3, 4 and 9.

## Run Django's own deployment check first (021.03, 017.06, 090.02)
- `python manage.py check --deploy` with production settings. Every warning maps to a check
  in Phase 3 or 9; record each one.

## Settings (021.08, 019.01, 092.03)
- `DEBUG = False` in production (CRITICAL if True: it shows code, settings and SQL on errors).
- `SECRET_KEY` comes from the environment, is long and random, and is not the one committed
  to the repo or used in development.
- `ALLOWED_HOSTS` lists only real hostnames (no `'*'`).
- `CSRF_TRUSTED_ORIGINS` lists only your HTTPS origins.

## HTTPS and cookies (021.03, 021.06, 090.02)
- `SECURE_SSL_REDIRECT`, `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`,
  `SECURE_HSTS_SECONDS` (after HTTPS is verified), `SECURE_CONTENT_TYPE_NOSNIFF`,
  `SECURE_REFERRER_POLICY` set.
- Behind a proxy, `SECURE_PROXY_SSL_HEADER` is set only if the proxy always sets that header.

## Admin (017.05, 018.03)
- The admin site requires strong passwords, ideally 2FA, and is not at a guessable path if
  that matters to the project; no default or shared superuser accounts.

## Code (022.03, 022.04, 016.02)
- `mark_safe`, `|safe`, `{% autoescape off %}` only on trusted content.
- `raw()`, `extra()` and `cursor.execute` use parameters, never string formatting.
- Views that return objects check ownership (`get_object_or_404(Model, pk=pk, owner=request.user)`).

## Static and media files (057.06, 040.03, 024.03)
- `collectstatic` runs in the build; static files served by WhiteNoise, a CDN or the web
  server, not by Django's development server.
- User-uploaded media is served by storage or the web server with safe content types, from a
  separate domain if possible; private files are not publicly listable.

## Database and deploy (037.01, 037.02, 035.04)
- Migrations are committed and `manage.py migrate` is part of the deploy, run once per
  release, with backward-compatible changes for rolling deploys.
- `CONN_MAX_AGE` and connection pooling appropriate for the server setup.
- Run with gunicorn/uvicorn behind a reverse proxy, never `runserver`.

## Operations (101.01, 102.01, 079.01)
- `LOGGING` configured; errors go to the error tracker; `ADMINS` emails only if monitored.
- `EMAIL_BACKEND` is a real provider in production, not the console backend.
