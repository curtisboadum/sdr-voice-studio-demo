# SDR Voice Studio

[![CI](https://github.com/curtisboadum/sdr-voice-studio-demo/actions/workflows/ci.yml/badge.svg)](https://github.com/curtisboadum/sdr-voice-studio-demo/actions/workflows/ci.yml)

A local browser test bench for a LiveKit sales-discovery agent. A Next.js studio
and a small Python worker let you hear how the agent listens, thinks, speaks,
handles an interruption, and refuses to invent a booking.

**It is not a phone line, calendar, CRM, or booking product.** There is no
dialing, persistence, calendar, or CRM write. The prompt says so; the code says so.

## The 90-second review

| Step | What to run or read | What it proves |
| --- | --- | --- |
| 1 | `make verify` | Config tests, TypeScript, production build, self-starting endpoint/token tests, links, file index. |
| 2 | [`SECURITY.md`](SECURITY.md) | The real trust model: loopback checks are not authentication; provider retention is unknown. |
| 3 | [`contracts/token.md`](contracts/token.md) | Exact token request/response, TTL, room, participants, agent dispatch, failure codes. |
| 4 | [Live evidence page](https://curtisboadum.github.io/sdr-voice-studio-demo/) · [docs/index.html](docs/index.html) | The same evidence as a static page; the demo section is explicit about what is not included. |
| 5 | [`VERIFICATION.md`](VERIFICATION.md) | Exact commands, outputs, CI run, Pages headers, known limits. |

If you only read one thing, read the “What this does not prove” section below.

## What it does

- Mints a 10-minute LiveKit token for one randomly named, two-participant room
  and dispatches the configured agent name.
- Rejects production mode, non-loopback `Host`, and a present mismatched
  `Origin` (`web/app/api/connect/route.ts`).
- Connects Deepgram Nova-3 speech-to-text, LiveKit Inference `gpt-4o-mini`, and
  Cartesia Sonic-3 speech synthesis, with Silero VAD and interruption handling
  (`agent.py`).
- Renders connecting, listening, thinking, speaking, and disconnected states in
  the browser (`web/app/page.tsx`).
- Keeps the prompt honest: no calendar or CRM tools, never claim a booking, do
  not ask for payment or sensitive data (`prompt.md`).

## Architecture

```text
Browser (web/app/page.tsx)
  │  POST /api/connect  (loopback Host; matching Origin when present)
  ▼
Next.js token route (web/app/api/connect/route.ts)
  │  10-minute token, one random room, max 2 participants, AGENT_NAME
  ▼
LiveKit room ──────────────► Python worker (agent.py)
  ▲                              │
  │  assistant audio             ├─ Deepgram Nova-3
  └──────────────────────────────┤  LiveKit Inference gpt-4o-mini
                                 ├─ Cartesia Sonic-3
                                 └─ Silero VAD + interruption (record=False)
```

See [`map/SYSTEM.md`](map/SYSTEM.md) for objects, process and effects, and
[`CONTEXT.md`](CONTEXT.md) for the file index and unknowns.

## Run locally

Requires **Python 3.13** for the worker, **uv**, and **Node.js 20.9+**:

```sh
uv venv --python 3.13
uv pip install --python .venv/bin/python -r requirements.lock.txt
cp .env.example .env
cp web/.env.example web/.env.local
(cd web && npm ci)
```

Set `LIVEKIT_URL`, `LIVEKIT_API_KEY`, `LIVEKIT_API_SECRET` and `AGENT_NAME`
consistently in both env files. Add `DEEPGRAM_API_KEY` and `CARTESIA_API_KEY` to
the root `.env`. The default model uses LiveKit Inference, so no separate OpenAI
key is used.

Run the two processes in separate terminals:

```sh
.venv/bin/python agent.py dev
cd web && npm run dev
```

Open <http://127.0.0.1:3000>. Use fictional inputs: a real session sends audio
through the configured providers and can incur usage charges.

## Verify

```sh
make verify
```

This runs:

- `python3 -m unittest discover -s tests -p test_config.py -v`
- `cd web && npm run typecheck`
- `cd web && npm run build`
- `python3 -m unittest discover -s tests -p test_local_endpoint.py -v`
- `python3 _tools/links.py`
- `python3 _tools/index.py`

The endpoint suite starts its own development and production servers on free
ports. It does **not** need a worker, LiveKit project, or provider keys. It checks
the token claims, the loopback boundary, production rejection, missing-secret
503, and the absence of the API secret in the response.

`make audit` runs `npm audit --omit=dev --audit-level=high`. The app pins
`next@^16.5.1`; the earlier `16.4.2` pin was in the affected range
`16.0.0 - 16.4.4` and has been upgraded.

## What is actually verified

- The settings parser fails closed on missing or malformed values.
- The token has a 10-minute TTL, one random `sdr-test-` room, two participants,
  the configured agent name, and the expected publish/subscribe grants.
- A loopback request with a matching Origin returns 200; an external Host,
  external Origin, or mismatched local Origin returns 403.
- Production mode returns 403 by design.
- Missing LiveKit secrets return 503.
- The production build and TypeScript check pass.
- Local links and the file index are consistent.

## What this does not prove

- That the agent will behave consistently. The prompt guides the model; it does
  not guarantee wording, latency, or interruption behaviour.
- That a booking can be made. There is no calendar or CRM, and the prompt forbids
  claiming one.
- That provider retention is safe. `record=False` tells LiveKit not to record the
  room; it says nothing about Deepgram, LiveKit Inference, or Cartesia retention.
- That the endpoint is secure on a public host. The loopback checks are
  development safeguards. A local process can forge `Host` and omit `Origin`.
- That a real customer call was recorded. This repository contains no real-call
  media.

## Demo

No screen recording is included yet. The browser studio is a local, credential-
dependent app; a recording will be added only if it shows the actual UI and the
actual agent, with a synthetic prospect and a clear label. A UI animation would
not be a demo.

The separate [`video-to-agent-engine`](https://github.com/curtisboadum/video-to-agent-engine)
case study, when published, uses a synthetic-prospect recording of this studio.
It is not a customer call and it is not a FlowAudit phone-agent recording.

## License

MIT for the original code. See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).
Third-party dependencies retain their licenses.
