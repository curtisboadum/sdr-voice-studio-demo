# Phone agent template — agent context

The template for building phone agents. The local studio pairs a Next.js browser
UI with a Python LiveKit worker. Two processes:

- **Studio:** Next.js in `web/` — page, token endpoint, LiveKit room.
- **Worker:** `agent.py` — Deepgram Nova-3 → LiveKit Inference GPT-4o-mini → Cartesia Sonic-3.

The template supplies the token boundary, voice pipeline and provider wiring.
Deployments add telephony, calendar and CRM integration.

## Start here

- `CONTEXT.md` — system map, trust boundaries, file index.
- `contracts/token.md` — request/response, token invariants, check.
- `contracts/session.md` — worker/session invariants, check.
- `map/SYSTEM.md` — objects, process, effects.
- `SECURITY.md` — threat model and residual risks.

## Verify

```sh
make verify          # config + typecheck + build + endpoint tests + links + index
make audit           # npm audit for the web app
```

A fresh clone needs Node 20.9+ and Python 3.9+ for the config tests. `make verify`
installs web dependencies with `npm ci` when needed.

## Run

Copy `.env.example` to `.env` and `web/.env.example` to `web/.env.local`, set the
LiveKit/Deepgram/Cartesia values, then run the worker and `cd web && npm run dev`.
Use fictional inputs. A real session sends audio through the configured providers
and can incur charges.

## Boundaries

- Local development only. The route rejects production mode and non-loopback hosts.
- The loopback checks are development safeguards, not authentication.
- `record=False` means LiveKit should not record the room. It does not describe
  provider retention.
- No phone dialing, calendar, CRM, booking, or persistence.
- The prompt forbids claiming a booking or a record update. The model can still be
  wrong; test the behaviour instead of trusting the prompt.

## Claims

Make only the claims traced in `README.md`, `VERIFICATION.md`, and the contracts.
Do not claim production readiness, provider retention, authentication, or a
completed booking.
