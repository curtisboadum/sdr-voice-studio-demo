# Phone agent template — agent entry

The template behind FlowAudit's phone agents: a Next.js studio in `web/` and a
Python LiveKit worker in `agent.py`. This is an ICM system map, not a numbered
pipeline: each folder does one job, and its `CONTEXT.md` is the contract.

## Where things live

| Folder | What it holds |
| --- | --- |
| [`contracts/`](contracts/CONTEXT.md) | token and session invariants, with their checks |
| [`map/`](map/AGENTS.md) | objects, process and effects; start at the map entry |
| [`web/`](web/CONTEXT.md) | browser studio and token route |
| [`tests/`](tests/CONTEXT.md) | offline config and boundary tests |
| [`docs/`](docs/CONTEXT.md) | static evidence page and media |
| [`_tools/`](_tools/CONTEXT.md) | link and file-index checks |
| [`_templates/`](_templates/CONTEXT.md) | blank folder contract; new folders are copies |

## Route by task

| If | Read | Then stop at |
| --- | --- | --- |
| understand what runs | [`CONTEXT.md`](CONTEXT.md), then [`map/AGENTS.md`](map/AGENTS.md) | one map row, not the tree |
| change the token boundary | [`contracts/token.md`](contracts/token.md) | `make verify` |
| change the voice session | [`contracts/session.md`](contracts/session.md) | `make verify` |
| change the evidence page | [`docs/CONTEXT.md`](docs/CONTEXT.md) | `make verify`, then the live check |
| add or change a check | [`_tools/CONTEXT.md`](_tools/CONTEXT.md), `Makefile` | `make verify` |
| add a folder | [`_templates/folder-CONTEXT.md`](_templates/folder-CONTEXT.md) | `make verify` |
| security or claims | [`SECURITY.md`](SECURITY.md), [`VERIFICATION.md`](VERIFICATION.md) | the stated limits |

## Verify

```sh
make verify          # config + typecheck + build + endpoint tests + links + index
make audit           # npm audit for the web app
```

A fresh clone needs Node 20.9+ and Python 3.9+ for the config tests. `make verify`
installs web dependencies with `npm ci` when needed.

## Boundaries

Local development only. The loopback checks are development safeguards, not
authentication. `record=False` is not a provider-retention statement. No phone
dialing, calendar, CRM, booking, or persistence. The prompt forbids claiming a
booking or record update; the model can still be wrong, so test the behaviour.

Make only the claims traced in `README.md`, `VERIFICATION.md` and the
contracts. Do not claim production readiness, provider retention,
authentication, or a completed booking.
