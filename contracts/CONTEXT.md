# contracts — the invariants a change must not break

One job: hold the two contracts that turn token and session behaviour into
something a reviewer can check.

## Inputs
- Working (this change): the code a contract describes —
  `../web/app/api/connect/route.ts`, `../agent.py`, `../config.py`,
  `../prompt.md`.
- Reference (every run): `../SECURITY.md`, `../map/SYSTEM.md`.
- Do NOT load: `../docs/media/`, `../web/node_modules/`, `../.venv/`.

## Process
1. Read the contract whose boundary the change touches.
2. Change the code and the contract in the same commit; the contract cites the
   code and does not restate the implementation.
3. Keep the check pointed at a command that actually runs.

## Outputs
- `token.md` — request/response, TTL, room, participants, dispatch, failure codes.
- `session.md` — worker/session invariants and limits.

## Check
`make verify` from the repo root, which runs
`python3 -m unittest discover -s tests -p test_local_endpoint.py -v`.
