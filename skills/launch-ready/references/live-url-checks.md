# Live URL checks

Many problems exist only on the deployed site: headers, redirects, HTTPS, exposed files,
robots rules, social previews. Run these against the staging URL during Phase 9, and against
the production URL in post-deploy mode.

They need only `curl`, which ships with macOS, Linux and Windows 10+.
- In bash/zsh use `curl`.
- In PowerShell use `curl.exe` (in Windows PowerShell 5.1, `curl` is an alias for
  `Invoke-WebRequest` and behaves differently).

## Safety

- Only the URLs the user gave you. Never scan other hosts, IP ranges or guessed subdomains.
- GET and HEAD only, a few dozen requests in total. Never submit forms, log in, or send
  attack payloads to production.
- If the site starts answering 403 or 429 (a firewall or rate limit), stop and report it.
- Never print the content of a file that may hold secrets (`.env`, config). Report that it
  is reachable and what kind of content it has, not the values.

## Setup

```bash
URL="https://staging.example.com"   # no trailing slash
HOST="staging.example.com"
TMP="$(mktemp -d)"
```

```powershell
$URL = "https://staging.example.com"   # no trailing slash
$HOSTNAME_ = "staging.example.com"
$TMP = Join-Path $env:TEMP ("prc-" + [guid]::NewGuid()); New-Item -ItemType Directory $TMP | Out-Null
```

## 1. Redirects and canonical host (090.02, 089.02, 071.04)

Check that every variant reaches the canonical URL in one redirect, with 301 or 308.

```bash
for u in "http://$HOST" "https://$HOST" "http://www.$HOST" "https://www.$HOST"; do
  curl -sS -o /dev/null -w "%{http_code} $u -> %{redirect_url}\n" "$u"
done
```

```powershell
foreach ($u in "http://$HOSTNAME_","https://$HOSTNAME_","http://www.$HOSTNAME_","https://www.$HOSTNAME_") {
  curl.exe -sS -o NUL -w "%{http_code} $u -> %{redirect_url}`n" $u
}
```

Expect: HTTP redirects to HTTPS; one of apex/www redirects to the other; no chains or loops.
Skip the www variants if the domain does not use them (a DNS error there is normal).

## 2. Security headers and cookies (021.01-021.08, 021.10, 021.06)

```bash
curl -sS -o /dev/null -D - "$URL/"
```

```powershell
curl.exe -sS -o NUL -D - "$URL/"
```

Also run it on one error page (`$URL/this-page-does-not-exist-7f3a`) and, if there is one,
one API route: headers are often missing on errors and APIs.

| Header | Expect |
|---|---|
| `Strict-Transport-Security` | Present on HTTPS, `max-age` at least 15552000 (180 days). Add `includeSubDomains`/`preload` only deliberately. |
| `Content-Security-Policy` | Present. Flag `unsafe-inline`/`unsafe-eval` in `script-src` and wildcard sources. |
| `X-Content-Type-Options` | `nosniff` |
| `Referrer-Policy` | `strict-origin-when-cross-origin` or stricter |
| `Permissions-Policy` | Present, disabling features the site does not use |
| `frame-ancestors` in CSP or `X-Frame-Options` | Set, unless the site must be embedded |
| `Server`, `X-Powered-By` | No version numbers (e.g. `nginx/1.18.0`, `Express`, `PHP/8.1`) |
| `Set-Cookie` | Session cookies have `Secure`, `HttpOnly`, `SameSite=Lax` or `Strict` |
| `X-Robots-Tag` | Production: no `noindex`. Staging: `noindex` (or password protection). |

## 3. Exposed files (021.11, 019.01)

Single-page apps often answer every path with the same `index.html` and status 200. First
measure that fallback, then compare: a 200 with the same size as the fallback is not a leak.

```bash
curl -sS -o "$TMP/fallback" -w "fallback: %{http_code} %{size_download}\n" "$URL/no-such-path-7f3a9c"
for p in /.git/HEAD /.git/config /.env /.env.local /.env.production /.env.backup /.env.old \
         /.DS_Store /.svn/entries /.hg/hgrc /.htpasswd /.npmrc /.vscode/settings.json \
         /.idea/workspace.xml /docker-compose.yml /Dockerfile /backup.zip /backup.tar.gz \
         /backup.sql /dump.sql /db.sql /database.sqlite /config.php.bak /wp-config.php.bak \
         /phpinfo.php /info.php /server-status /storage/logs/laravel.log /_profiler \
         /actuator/env /debug /admin; do
  curl -sS -o "$TMP/body" -w "%{http_code} %{size_download} $p\n" "$URL$p"
done
```

```powershell
curl.exe -sS -o "$TMP\fallback" -w "fallback: %{http_code} %{size_download}`n" "$URL/no-such-path-7f3a9c"
$paths = '/.git/HEAD','/.git/config','/.env','/.env.local','/.env.production','/.env.backup','/.env.old',
         '/.DS_Store','/.svn/entries','/.hg/hgrc','/.htpasswd','/.npmrc','/.vscode/settings.json',
         '/.idea/workspace.xml','/docker-compose.yml','/Dockerfile','/backup.zip','/backup.tar.gz',
         '/backup.sql','/dump.sql','/db.sql','/database.sqlite','/config.php.bak','/wp-config.php.bak',
         '/phpinfo.php','/info.php','/server-status','/storage/logs/laravel.log','/_profiler',
         '/actuator/env','/debug','/admin'
foreach ($p in $paths) { curl.exe -sS -o "$TMP\body" -w "%{http_code} %{size_download} $p`n" "$URL$p" }
```

For any path that returns 200 with a size different from the fallback, confirm what it is
without printing secrets:
- `/.git/HEAD` starting with `ref:` = the whole source history is downloadable. CRITICAL.
- `.env`-style content (lines of `NAME=value`): count the lines, do not print them. CRITICAL,
  and every key in it must be rotated (human action).
- SQL dumps, backups, logs, `phpinfo`, `server-status`, profilers, `actuator/env`: CRITICAL
  or HIGH depending on content.
- `/admin` reachable is fine only if it requires a login: check that it redirects to a login
  page or returns 401/403.

## 4. Not-found handling (049.03, 071.04)

```bash
curl -sS -o /dev/null -w "%{http_code}\n" "$URL/this-page-does-not-exist-7f3a"
```

Expect 404 (not 200, which search engines treat as a "soft 404", and not 500). For SPAs on
static hosting this often needs a host rule; see the stack packs.

## 5. Robots, sitemap, security.txt (071.02, 071.05, 025.06, 075.06)

```bash
curl -sS "$URL/robots.txt"
curl -sS -o /dev/null -w "sitemap: %{http_code} %{content_type}\n" "$URL/sitemap.xml"
curl -sS "$URL/.well-known/security.txt"
```

- Production `robots.txt` must not contain `Disallow: /` for all agents (a common leftover
  from staging; blocks the whole site from search). Staging should block crawlers AND be
  protected by a password or similar (071.05).
- The sitemap exists, uses the production domain and lists real URLs.
- Note which AI crawlers are allowed or blocked and compare with the policy decided in 075.06.
- `security.txt`, if present, has `Contact:` and a future `Expires:` (025.06).

## 6. Page metadata and social previews (071.01, 071.03, 073.02, 073.03)

```bash
curl -sS "$URL/" -o "$TMP/home.html"
grep -ioE '<title>[^<]*</title>|<meta[^>]+(name|property)="(description|robots|og:[a-z:_]+|twitter:[a-z:_]+)"[^>]*>|<link[^>]+rel="(canonical|icon|apple-touch-icon|manifest)"[^>]*>' "$TMP/home.html"
```

```powershell
curl.exe -sS "$URL/" -o "$TMP\home.html"
Select-String -Path "$TMP\home.html" -AllMatches -Pattern '<title>[^<]*</title>|<meta[^>]+(name|property)="(description|robots|og:[a-z:_]+|twitter:[a-z:_]+)"[^>]*>|<link[^>]+rel="(canonical|icon|apple-touch-icon|manifest)"[^>]*>' | ForEach-Object { $_.Matches.Value }
```

- These tags must be in the HTML the server sends. Social networks and many crawlers do not
  run JavaScript, so tags added only on the client do not count.
- `og:image` must be an absolute `https://` URL. Fetch it: expect 200 and an image content
  type, ideally 1200x630 and under about 5 MB.
- Repeat for 2-3 important inner pages: titles and descriptions must differ per page.
- `/favicon.ico` (or the linked icon) returns 200.

## 7. Mixed content and leaked dev links (021.01, 074.05)

```bash
grep -oE '(src|href|action)="http://[^"]+"' "$TMP/home.html" | sort -u
grep -oE 'https?://(localhost|127\.0\.0\.1|0\.0\.0\.0|[a-z0-9.-]*\.(local|test|ngrok[a-z.-]*))[^"'"'"' ]*' "$TMP/home.html" | sort -u
```

## 8. Public JavaScript: secrets and source maps (019.01, 019.04, 021.08)

Download the scripts the home page loads and search them for secret patterns, printing only
a short prefix.

```bash
grep -oE '<script[^>]+src="[^"]+"' "$TMP/home.html" | sed -E 's/.*src="([^"]+)"/\1/' | sort -u > "$TMP/scripts"
n=0
while read -r s; do
  case "$s" in http*) u="$s";; //*) u="https:$s";; /*) u="$URL$s";; *) u="$URL/$s";; esac
  n=$((n+1)); f="$TMP/js_$n.js"; curl -sS -o "$f" "$u"
  grep -oE 'sk_live_[A-Za-z0-9]{4}|rk_live_[A-Za-z0-9]{4}|sk-(proj-)?[A-Za-z0-9_-]{4}|AKIA[0-9A-Z]{4}|ghp_[A-Za-z0-9]{4}|xox[baprs]-[A-Za-z0-9]{4}|SG\.[A-Za-z0-9_-]{4}|-----BEGIN [A-Z ]*PRIVATE KEY|service_role' "$f" | sort -u | sed "s|^|$u: |"
  curl -sS -o /dev/null -w "map %{http_code} $u.map\n" "$u.map"
done < "$TMP/scripts"
```

- Any live secret key pattern is CRITICAL (and the key must be rotated).
- `service_role` in client code: check whether a Supabase service-role key is embedded
  (see stacks/supabase.md). CRITICAL if so.
- Keys meant to be public are fine (Stripe `pk_`, Supabase anon key, Firebase web `apiKey`),
  provided the protections in the stack packs are in place.
- Public `.map` files expose original source. Acceptable only if intended; otherwise upload
  maps to the error tracker and do not serve them.

On Windows without bash, do the same with `Select-String` on the downloaded files, using
the same pattern.

## 9. Compression, caching and timing (059.02, 060.02, 021.07, 061.03)

```bash
curl -sS -o /dev/null -D - -H 'Accept-Encoding: br, gzip' "$URL/" | grep -iE 'content-encoding|cache-control|age|etag'
for i in 1 2 3; do curl -sS -o /dev/null -w "dns %{time_namelookup}s tls %{time_appconnect}s ttfb %{time_starttransfer}s total %{time_total}s\n" "$URL/"; done
```

- HTML and JS/CSS are compressed (`br` or `gzip`).
- Hashed static assets: long cache (`max-age=31536000, immutable`). HTML: short or
  revalidated. Personalized or logged-in responses: `private` or `no-store`.
- TTFB from your location is a rough lab number, not field data; report it as such.

## 10. CORS on APIs (021.05)

```bash
curl -sS -o /dev/null -D - -H 'Origin: https://not-your-site.example' "$URL/api/<a-real-endpoint>" | grep -i 'access-control'
```

A response that echoes `https://not-your-site.example` in `Access-Control-Allow-Origin`
together with `Access-Control-Allow-Credentials: true` is HIGH or CRITICAL. `*` is fine only
for public data that needs no cookies or tokens.

## 11. Certificate (090.01, 090.05)

```bash
echo | openssl s_client -connect "$HOST:443" -servername "$HOST" 2>/dev/null \
  | openssl x509 -noout -subject -issuer -dates -ext subjectAltName
```

```powershell
$tcp = [Net.Sockets.TcpClient]::new($HOSTNAME_, 443)
$ssl = [Net.Security.SslStream]::new($tcp.GetStream(), $false, { $true })
$ssl.AuthenticateAsClient($HOSTNAME_)
$cert = [Security.Cryptography.X509Certificates.X509Certificate2]::new($ssl.RemoteCertificate)
"Subject: $($cert.Subject)"; "Issuer: $($cert.Issuer)"; "Expires: $($cert.NotAfter)"
$cert.Extensions | Where-Object { $_.Oid.Value -eq '2.5.29.17' } | ForEach-Object { $_.Format($false) }
$ssl.Dispose(); $tcp.Dispose()
```

This reads the certificate without judging it. Validity is checked by `curl` itself: any
curl error about the certificate in the steps above is a finding. Expect: covers apex and
www (if used), expires in more than 14 days, and is renewed automatically (check the host or
ask the user).

## 12. DNS and email records (089.02-089.05, 079.01, 079.08)

```bash
D="example.com"
for t in A AAAA CNAME MX TXT CAA; do echo "== $t"; dig +short "$D" "$t"; done
dig +short www."$D" CNAME; dig +short _dmarc."$D" TXT
```

```powershell
$D = "example.com"
foreach ($t in 'A','AAAA','CNAME','MX','TXT') { "== $t"; Resolve-DnsName $D -Type $t -ErrorAction SilentlyContinue | Format-Table -AutoSize | Out-String }
Resolve-DnsName "_dmarc.$D" -Type TXT -ErrorAction SilentlyContinue
nslookup -type=CAA $D
```

Without `dig`, use `nslookup -type=TXT example.com` (works everywhere).

- SPF (`v=spf1 ...`) exists once, ends in `-all` or `~all`, and includes the email provider.
- DMARC exists (`v=DMARC1; p=...`). For a domain that never sends email: SPF `v=spf1 -all`
  and DMARC `p=reject` (079.08).
- DKIM: ask the user or the email provider for the selector, then check `<selector>._domainkey`.
- Dangling records (089.04): for each subdomain the user lists, a CNAME pointing to a service
  that no longer exists (an error page such as "NoSuchBucket" or "There isn't a GitHub Pages
  site here") can be taken over by someone else. HIGH.

## Recording results

Each step above names the check IDs it covers. Record each as PASS / FAIL with the command
and the relevant output lines as evidence. Checks that need dashboard access you do not have
(registrar lock, MFA, auto-renew) are NOT_TESTED with "needs user access" and go on the
human-actions list.
