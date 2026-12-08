# System context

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

No database, no queue, no CRM, no calendar, no phone line. The only state is the
LiveKit room and the browser session.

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

## File index

| Path | Purpose |
| --- | --- |
| `.env.example` | Worker environment template; no secrets. |
| `.gitignore` | Ignores env files, venvs, build output, generated agent files. |
| `AGENTS.md` | Short agent entry point. |
| `CONTEXT.md` | This file. |
| `LICENSE` | MIT for the original code. |
| `NOTICE` | Third-party and media notices. |
| `PROVENANCE.md` | Owner statement: the template behind FlowAudit's phone agents. |
| `README.md` | Human overview and 90-second verification path. |
| `SECURITY.md` | Threat model and residual risks. |
| `agent.py` | LiveKit worker: STT, LLM, TTS, VAD, interruption. |
| `check_services.py` | Optional provider credential smoke test. |
| `config.py` | Environment validation and model/voice defaults. |
| `prompt.md` | Conversation boundaries; no booking/CRM claims. |
| `requirements.txt` | Top-level Python worker dependencies. |
| `requirements.lock.txt` | Resolved Python versions. |
| `test_room.py` | Optional end-to-end synthetic room test; provider calls. |
| `tests/test_config.py` | Offline settings validation tests. |
| `tests/test_local_endpoint.py` | Starts the server; token and boundary tests. |
| `Makefile` | `make verify`, `make audit`, `make bootstrap`. |
| `contracts/token.md` | Token endpoint contract and check. |
| `contracts/session.md` | Worker/session contract and check. |
| `map/SYSTEM.md` | Object/process/effect map. |
| `_tools/links.py` | Checks local links in Markdown and docs HTML. |
| `_tools/index.py` | Checks every tracked file is indexed here. |
| `docs/index.html` | Static project/evidence page for GitHub Pages. |
| `docs/.nojekyll` | Disables Jekyll on Pages. |
| `docs/media/studio-demo.mp4` | 102-second actual-studio demo; repository owner on a real microphone. |
| `docs/media/studio-demo-poster.jpg` | Poster for the demo. |
| `docs/media/studio-demo.vtt` | Captions for the demo. |
| `docs/media/studio-demo-transcript.txt` | Speaker-labelled transcript and method. |
| `docs/media/agile-tech-demo.mp4` | 3:29 privacy-edited Agile Tech Solutions deployment demo. |
| `docs/media/agile-tech-poster.jpg` | Poster for the Agile Tech demo. |
| `docs/media/agile-tech.vtt` | Captions for the Agile Tech demo. |
| `docs/media/agile-tech-transcript.txt` | Transcript and privacy-edit notes for the Agile Tech demo. |
| `docs/media/SHA256SUMS` | Hashes for both sets of demo assets. |
| `.github/workflows/ci.yml` | Clean-runner verification and secret scan. |
| `.github/workflows/pages.yml` | Deploys `docs/` to GitHub Pages. |
| `.github/dependabot.yml` | Weekly npm and pip update checks. |
| `VERIFICATION.md` | Exact commands, outputs, hashes, limits. |
| `web/.env.example` | Studio environment template. |
| `web/app/api/connect/route.ts` | Token minting and loopback boundary. |
| `web/app/globals.css` | Studio styling. |
| `web/app/layout.tsx` | Metadata and root layout. |
| `web/app/page.tsx` | Studio UI and LiveKit states. |
| `web/next-env.d.ts` | Next.js generated type references. |
| `web/next.config.ts` | Next.js config; disables generated agent/upgrade files. |
| `web/package-lock.json` | Resolved npm versions. |
| `web/package.json` | Studio scripts and dependencies. |
| `web/tsconfig.json` | TypeScript config. |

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
