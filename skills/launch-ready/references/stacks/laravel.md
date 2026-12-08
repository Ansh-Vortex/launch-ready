# Stack pack: Laravel

Apply during Phases 2, 3, 4, 5 and 9.

## Environment (021.08, 019.01, 092.03)
- `APP_ENV=production` and `APP_DEBUG=false` (CRITICAL if debug is on: error pages show
  environment values and code).
- `APP_KEY` is set, unique to production and not committed.
- The web server's document root is `public/`, so `.env`, `storage/` and `vendor/` cannot be
  downloaded (confirm with live-url-checks.md step 3).

## Debug and development packages (021.08, 015.03)
- Telescope, Debugbar, Ignition and similar tools are not installed or are disabled in
  production; `/telescope`, `/_debugbar`, `/horizon` dashboards require authorization.
- `composer install --no-dev --optimize-autoloader` in the deploy.

## Code (016.02, 022.03, 022.04)
- Models define `$fillable` (or a deliberate `$guarded`) so requests cannot mass-assign
  fields such as `is_admin` or `user_id`.
- `{!! !!}` only for trusted, sanitized HTML; `{{ }}` everywhere else.
- `DB::raw` / `whereRaw` use bindings.
- Policies or gates check ownership on every controller action that loads a record.
- Requests use Form Request validation; uploads validate `mimes` and `max`.

## Security settings (021.06, 023.01, 017.04)
- `SESSION_SECURE_COOKIE=true`, `same_site` set; CSRF middleware not bypassed for web routes.
- Rate limiting (`throttle`) on login, registration, password reset and APIs.

## Deploy and operations (014.01, 031.03, 031.04, 037.01)
- `php artisan config:cache`, `route:cache`, `view:cache` (or `optimize`) during deploy;
  `migrate --force` run once per release.
- Queue workers run under a supervisor (or Horizon) and restart on deploy
  (`queue:restart`).
- The scheduler has a cron entry (`* * * * * php artisan schedule:run`) on exactly one
  server, or uses `onOneServer()`.
- `storage:link` done; `storage/` and `bootstrap/cache` writable; logs rotated
  (`LOG_CHANNEL=daily` or a log service).
- Mail uses a real provider in production (`MAIL_MAILER` not `log`).
