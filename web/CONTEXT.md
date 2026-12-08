# web — the browser studio and the token route

One job: render the studio and mint one short-lived token for one room.

## Inputs
- `app/page.tsx`, `app/api/connect/route.ts`, `app/globals.css`,
  `app/layout.tsx`.
- `web/.env.local` for a real run (gitignored); `web/.env.example` is the shape.
- Reference: `../contracts/token.md`.

## Process
1. `npm ci` (or `make web-verify`).
2. `npm run dev` for local use; `npm run build` for the production check.
3. Keep the route loopback-only and development-only; the API secret stays
   server-side and never reaches the response.

## Outputs
- The static page and the dynamic `/api/connect` route; `.next/` is build
  output and ignored.

## Check
`make verify` runs `npm run typecheck`, `npm run build` and the endpoint suite.
