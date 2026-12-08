# tests — offline proof of config and the boundary

One job: prove the settings fail closed and the token route serves only the
local development case, without providers or a worker.

## Inputs
- `../config.py`, `../web/app/api/connect/route.ts`.
- Reference: `../contracts/token.md`, `../SECURITY.md`.
- Do NOT load: provider keys, `../docs/media/`, the worker runtime.

## Process
1. `test_config.py` feeds missing and malformed settings; the parser must stop.
2. `test_local_endpoint.py` starts its own dev and production servers on free
   ports, then asserts claims, 403s, 503 and the absence of the API secret.

## Outputs
- unittest results only; no fixture files are written into the repo.

## Check
`make verify`: 9 tests pass, one `web/.env.local` case is skipped by design.
