# Security policy

## Reporting a vulnerability

Use GitHub's private security advisory for this repository. Do not open a public issue for a suspected secret leak, token-boundary bypass, or provider-key exposure.

## What this repository is

A local development test bench. It is not a public service and it has no authentication layer. The loopback `Host`/`Origin` checks in `web/app/api/connect/route.ts` are development safeguards, not an authorization boundary. Any local process can forge those headers.

## Assets

- LiveKit API secret and API key.
- Deepgram and Cartesia API keys.
- The short-lived LiveKit access token returned to the browser.
- Microphone audio sent to the worker and the configured providers.
- The prompt and the model's spoken replies.

## Trust boundaries

1. **Browser to Next.js route.** The route is reachable only on loopback in development. It rejects `NODE_ENV=production`, non-loopback `Host`, and a present mismatched `Origin`. It does not authenticate a local caller.
2. **Route to LiveKit.** The API secret signs the token server-side. The browser receives only the signed token and the server URL.
3. **Worker to providers.** Deepgram, LiveKit Inference, and Cartesia receive audio/text under their own retention and processing terms. `record=False` tells LiveKit not to record the room; it does not describe provider retention.
4. **Local workspace.** `.env` and `web/.env.local` hold secrets and are gitignored. Nothing is persisted by this app.

## Threats and mitigations

| Threat | Mitigation | Residual risk |
|---|---|---|
| A local process mints tokens | Loopback-only route, 10-minute TTL, two participants, random room | Any local process can forge `Host`/`Origin`; do not expose the route |
| A malicious web page calls the route | `Origin` must match the loopback `Host` when present | Non-browser clients can omit `Origin` |
| Token replay | 10-minute TTL, random room, two participants | No revocation list; a leaked token is valid until expiry |
| Secret committed to git | `.gitignore`, `.env.example` only, CI secret scan | A developer can still force-add a secret |
| Provider cost abuse | No public exposure; provider keys stay server-side | No rate limit; a local caller can create sessions |
| Prompt injection through speech | The agent has no calendar, CRM, phone, or write tools | The model can still say incorrect things; the prompt is not a security control |
| Dependency vulnerability | Lockfiles, `npm audit`, Dependabot, CI | Zero-days and transitive packages remain possible |
| Media/PII leak | No customer-call media in this repo; the demo uses the repository owner's voice | A future contributor could add unsafe media; review the media manifest |

## Known dependency finding

`next@16.4.2` was in the affected range `16.0.0 - 16.4.4` and blocked `next dev` with a security upgrade reminder. This repository now pins `next@^16.5.1`; `npm audit --omit=dev` reports zero vulnerabilities. The upgrade was tested with typecheck, build, and the endpoint suite.

## Out of scope

- Public deployment or multi-tenant use.
- Provider retention and data-processing agreements.
- Browser microphone permissions and OS-level audio capture.
- The security of a real phone line, CRM, or calendar integration; none exists here.

## If you expose it

Do not put this route on a public host. Add authentication, per-user authorization, rate limiting, CSRF protection, audit logging, and a secret manager first. The current code is deliberately a local prototype.
