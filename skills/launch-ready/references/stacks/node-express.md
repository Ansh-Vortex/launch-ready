# Stack pack: Node.js servers (Express, Fastify, Koa, Hono)

Apply during Phases 2, 3, 5 and 9.

## Runtime (013.02, 085.01)
- Node.js version is a supported LTS release, pinned (`engines`, `.nvmrc`, Dockerfile).
- `NODE_ENV=production` in production (Express hides stack traces and enables caching only
  then).

## Security middleware (021.03, 021.05, 021.08)
- Security headers via `helmet` (or equivalent), and `app.disable('x-powered-by')`.
- CORS limited to known origins; never reflect any origin together with `credentials: true`.
- The error handler returns a generic message in production and logs the details; no stack
  traces in responses.

## Requests (022.01, 022.05, 023.01)
- Body size limits on JSON, form and upload parsers (e.g. `express.json({ limit: '100kb' })`).
- Every route validates input with a schema (zod, joi, ajv, Fastify schemas).
- Rate limiting on login, signup, reset, OTP and expensive routes. With more than one
  instance, the limiter uses a shared store (e.g. Redis), not memory.
- `app.set('trust proxy', ...)` matches the real proxy setup. Wrong values let clients fake
  their IP through `X-Forwarded-For` (defeating rate limits) or make every user look like the
  proxy (023.02).

## Sessions and auth (017.06, 021.06)
- `express-session` does not use the default MemoryStore in production (it leaks memory and
  does not work across instances).
- Session cookie: `secure`, `httpOnly`, `sameSite`, a strong secret from the environment.
- JWT verification pins the algorithm and checks expiry, issuer and audience (017.11).

## Data access (022.04, 016.04)
- SQL is parameterized; no string-built queries. With MongoDB, query objects are not built
  directly from `req.body`/`req.query` (operator injection such as `{ "$ne": null }`).
- File paths from user input never reach `fs` / `res.sendFile` without normalization and a
  root check (path traversal).

## Process (027.02, 085.03, 112.03)
- Handlers for `unhandledRejection` and `uncaughtException` log and exit cleanly; a process
  manager (systemd, PM2, container restart policy) restarts the app.
- `SIGTERM` closes the server and database connections gracefully (no dropped requests on
  deploy).
- Health endpoint exists and does not expose versions or secrets (093.02).
