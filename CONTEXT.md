# Workspace contract

One job: keep one phone-agent template, its token boundary, its voice session
and its evidence page verifiable as a single system.

This is an ICM **system map**, not a numbered pipeline. Folder names are nouns
(`contracts/`, `map/`, `web/`, `tests/`, `docs/`), not stages: no step's output
is the next step's input, so numbering would encode an order that does not
exist. Order lives in the request flow below and in each folder's check.

## Where things live
The folder map and the route by task live in [`AGENTS.md`](AGENTS.md); each
folder's contract is named there. This file holds the workspace-level inputs,
process, output and check.

## What runs

```
Browser (web/app/page.tsx)
  │  POST /api/connect  (Host + Origin must be loopback)
  ▼
Next.js route (web/app/api/connect/route.ts)
  │  LiveKit AccessToken: 10 min, one random room, max 2 participants,
  │  dispatches AGENT_NAME (default ai-sdr)
  ▼
LiveKit room ──────────────► Python worker (agent.py)
  ▲                              │
  │  assistant audio             ├─ Deepgram Nova-3 STT
  └──────────────────────────────┤  LiveKit Inference GPT-4o-mini
                                 ├─ Cartesia Sonic-3 TTS
                                 └─ Silero VAD + interruption (record=False)
```

The only state is the LiveKit room and the browser session.

## Inputs
- Working (this change): the files named in the request.
- Reference (every run): `AGENTS.md`, `SECURITY.md`, `contracts/token.md`,
  `contracts/session.md`, `map/SYSTEM.md`.
- Do NOT load: `docs/media/*.mp4`, `web/node_modules/`, `web/.next/`, `.venv/`.
  A change to one folder reads that folder's contract, not the whole tree.

## Process
1. Route from `AGENTS.md` to the folder contract that owns the change.
2. Read the contract and only the inputs it names.
3. Change code, contract and check together; keep one home per fact.
4. Run `make verify`.
5. If `docs/` or media changed, push and check the live URL; record the result
   in `VERIFICATION.md`.

## Outputs
- The app: `web/`, `agent.py`, `config.py`, `prompt.md`.
- The invariants: `contracts/`, `map/`.
- The evidence: `docs/`, `VERIFICATION.md`, `README.md`.

## Check
`make verify` — config tests, TypeScript, production build, self-starting
endpoint tests, local links, file index. CI repeats it on every push and PR.

Deliberate deviations:
- No `check.md` is committed. Every check here is executable, and CI keeps the
  verdict; a checked-in verdict would duplicate the run log and go stale.
- The file index below is hand-maintained but machine-checked:
  `_tools/index.py` fails if a tracked file is missing. A generated index would
  need a purpose for every file, which git cannot supply.

A red check stops the change.

## Factory and product
- Factory (stable across deployments): `_templates/`, `contracts/`, `map/`,
  `_tools/`, `SECURITY.md`.
- Product (this deployment): `web/`, `agent.py`, `prompt.md`, `docs/`,
  `VERIFICATION.md`.
- A deployment copies the repo and changes the persona, intake, telephony and
  integrations; it does not change the token boundary.

## Trust boundaries
1. **Browser → route.** Loopback `Host`, matching `Origin` when present, development
   mode only. This is not authentication; a local process can forge headers.
2. **Route → LiveKit.** The API secret signs the token server-side. The browser
   receives the token, not the secret.
3. **Worker → providers.** Audio/text leaves the machine to Deepgram, LiveKit
   Inference, and Cartesia under their terms. `record=False` is not a retention
   statement.
4. **Local workspace.** `.env` and `web/.env.local` are gitignored; no app data is
   persisted.

## Effects
- **Audio:** microphone → STT → LLM → TTS → speaker.
- **Cost:** provider usage per session; no local estimate is enforced.
- **Privacy:** provider retention is unknown; do not use real customer audio.
- **Availability:** requires LiveKit, Deepgram, Cartesia, and a working microphone.

## Unknowns
- Provider retention windows and subprocessors.
- Whether the configured voice/model will behave consistently across sessions.
- Whether a future browser or Next.js release changes the microphone or token flow.

## Verification map
| Claim | Check |
| --- | --- |
| Settings validate and fail closed | `python3 -m unittest discover -s tests -p test_config.py -v` |
| Token and loopback boundary | `python3 -m unittest discover -s tests -p test_local_endpoint.py -v` |
| TypeScript and production build | `cd web && npm run typecheck && npm run build` |
| Dependency audit | `cd web && npm audit --omit=dev --audit-level=high` |
| Links and file index | `python3 _tools/links.py && python3 _tools/index.py` |

## File index

| Path | Purpose |
| --- | --- |
| `.env.example` | Worker environment template; no secrets. |
| `.github/dependabot.yml` | Weekly npm and pip update checks. |
| `.github/workflows/ci.yml` | Clean-runner verification and secret scan. |
| `.github/workflows/pages.yml` | Deploys `docs/` to GitHub Pages. |
| `.gitignore` | Ignores env files, venvs, build output, generated agent files. |
| `AGENTS.md` | Entry catalog: where things live, route by task. |
| `CONTEXT.md` | This workspace contract and file index. |
| `LICENSE` | MIT for the original code. |
| `Makefile` | `verify`, `audit`, `bootstrap`, `clean`. |
| `NOTICE` | Third-party and media notices. |
| `PROVENANCE.md` | Owner statement: the template behind FlowAudit's phone agents. |
| `README.md` | Human overview and 90-second verification path. |
| `SECURITY.md` | Threat model and residual risks. |
| `VERIFICATION.md` | Exact commands, outputs, hashes, limits. |
| `_templates/CONTEXT.md` | Contract for the blank starters. |
| `_templates/folder-CONTEXT.md` | Blank contract for a new working folder. |
| `_tools/CONTEXT.md` | Contract for the link and index checks. |
| `_tools/index.py` | Checks every tracked file is indexed here. |
| `_tools/links.py` | Checks local links in every Markdown file and docs HTML. |
| `agent.py` | LiveKit worker: STT, LLM, TTS, VAD, interruption. |
| `check_services.py` | Optional provider credential smoke test. |
| `config.py` | Environment validation and model/voice defaults. |
| `contracts/CONTEXT.md` | Contract for the invariant shelf. |
| `contracts/session.md` | Worker/session contract and check. |
| `contracts/token.md` | Token endpoint contract and check. |
| `docs/.nojekyll` | Disables Jekyll on Pages. |
| `docs/CONTEXT.md` | Contract for the evidence page. |
| `docs/index.html` | Static project/evidence page for GitHub Pages. |
| `docs/media/CONTEXT.md` | Contract for the recordings and sums. |
| `docs/media/SHA256SUMS` | Hashes for both sets of demo assets. |
| `docs/media/agile-tech-demo.mp4` | 3:29 privacy-edited Agile Tech Solutions deployment demo. |
| `docs/media/agile-tech-poster.jpg` | Poster for the Agile Tech demo. |
| `docs/media/agile-tech-transcript.txt` | Transcript and privacy-edit notes for the Agile Tech demo. |
| `docs/media/agile-tech.vtt` | Captions for the Agile Tech demo. |
| `docs/media/studio-demo-poster.jpg` | Poster for the live studio demo. |
| `docs/media/studio-demo-transcript.txt` | Speaker-labelled transcript and method. |
| `docs/media/studio-demo.mp4` | 102-second actual-studio demo. |
| `docs/media/studio-demo.vtt` | Captions for the studio demo. |
| `map/AGENTS.md` | Map catalog: object, process, effect. |
| `map/CONTEXT.md` | Contract for walking the map. |
| `map/SYSTEM.md` | Object/process/effect map. |
| `prompt.md` | Conversation boundaries; no booking/CRM claims. |
| `requirements.lock.txt` | Resolved Python versions. |
| `requirements.txt` | Top-level Python worker dependencies. |
| `test_room.py` | Optional end-to-end synthetic room test; provider calls. |
| `tests/CONTEXT.md` | Contract for the offline proof. |
| `tests/test_config.py` | Offline settings validation tests. |
| `tests/test_local_endpoint.py` | Starts the server; token and boundary tests. |
| `web/.env.example` | Studio environment template. |
| `web/CONTEXT.md` | Contract for the browser studio. |
| `web/app/api/connect/route.ts` | Token minting and loopback boundary. |
| `web/app/globals.css` | Studio styling. |
| `web/app/layout.tsx` | Metadata and root layout. |
| `web/app/page.tsx` | Studio UI and LiveKit states. |
| `web/next-env.d.ts` | Next.js generated type references. |
| `web/next.config.ts` | Next.js config; disables generated agent/upgrade files. |
| `web/package-lock.json` | Resolved npm versions. |
| `web/package.json` | Studio scripts and dependencies. |
| `web/tsconfig.json` | TypeScript config. |
