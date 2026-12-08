# The template for building phone agents

[![CI](https://github.com/curtisboadum/sdr-voice-studio-template/actions/workflows/ci.yml/badge.svg)](https://github.com/curtisboadum/sdr-voice-studio-template/actions/workflows/ci.yml)

The template behind FlowAudit's phone agents. A Next.js browser studio and a
small Python LiveKit worker provide the token boundary, room session, voice
pipeline and provider wiring. Each deployment adds its own prompt, voice,
telephony, calendar and CRM integration.


[![The browser studio: a conversation starts here, with the agent connected](docs/media/studio-demo-poster.jpg)](https://curtisboadum.github.io/sdr-voice-studio-template/)

*The local studio. Both recordings are on the [evidence page](https://curtisboadum.github.io/sdr-voice-studio-template/).*

## The 90-second review

| Step | What to run or read | What it proves |
| --- | --- | --- |
| 1 | `make verify` | Config tests, TypeScript, production build, self-starting endpoint/token tests, links, file index. |
| 2 | [`SECURITY.md`](SECURITY.md) | The trust model: who can mint a token, what leaves the machine, and what the loopback checks cover. |
| 3 | [`contracts/token.md`](contracts/token.md) | Exact token request/response, TTL, room, participants, agent dispatch, failure codes. |
| 4 | [Live evidence page](https://curtisboadum.github.io/sdr-voice-studio-template/) · [docs/index.html](docs/index.html) | The same evidence as a static page, including the architecture and verified commands. |
| 5 | [`VERIFICATION.md`](VERIFICATION.md) | Exact commands, outputs, CI run, Pages headers, and the technical limits behind the evidence. |

If you only read one thing, read the token contract and [`SECURITY.md`](SECURITY.md).

## Repository map

This is an ICM workspace: [`AGENTS.md`](AGENTS.md) routes by task, each working
folder's `CONTEXT.md` is its contract, and [`map/AGENTS.md`](map/AGENTS.md)
walks the system. There are no numbered stages because this is a system map,
not a pipeline; see [`CONTEXT.md`](CONTEXT.md) for the reason and the file index.

## What it provides

- A 10-minute LiveKit token for one randomly named, two-participant room, with
  dispatch for the configured agent name.
- Rejection of production mode, non-loopback `Host`, and a present mismatched
  `Origin` (`web/app/api/connect/route.ts`).
- Deepgram Nova-3 speech-to-text, LiveKit Inference `gpt-4o-mini`, and Cartesia
  Sonic-3 speech synthesis, with Silero VAD and interruption handling
  (`agent.py`).
- Connecting, listening, thinking, speaking, and disconnected states in the
  browser (`web/app/page.tsx`).
- A prompt boundary that never claims a booking, a record update, or a send when
  no calendar or CRM tool is connected (`prompt.md`).

## Demos

The [live evidence page](https://curtisboadum.github.io/sdr-voice-studio-template/)
carries two recordings of the same foundation.

**1. Live voice studio (1:42).** The actual browser studio. The prospect is the
repository owner speaking into a real microphone; the agent is the real Cartesia
Sonic-3 voice from the LiveKit room. It shows the greeting, discovery, the
prospect talking over the agent's cut-off question at 0:29, the agent refusing
to book a meeting, and the agent declining CRM access, inbound and outbound
calls, and candidate qualification. No customer call is used.

**2. Agile Tech Solutions (3:29).** A deployment of the same foundation for a
web-design and hosting business. Ava collects the contact details, captures the
brief, offers Tuesday callback slots and fills a live team handover record.
Personal details are obscured visually and muted in the audio; call timing is
retained. The intake is marked partial; a completed booking, ticket and team
delivery are not shown.

These are some of the things you can build with this foundation. The pipeline
stays the same; the persona, intake fields, calendar logic and handover record
change with the job.

## Built from this template

This is the foundation behind FlowAudit's phone agents. Each deployment supplies
its own prompt, voice, telephony, calendar and CRM integration; the token
boundary and voice pipeline are the common starting point. See
[`PROVENANCE.md`](PROVENANCE.md) for the owner's dated statement.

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

## What is verified

- The settings parser fails closed on missing or malformed values.
- The token has a 10-minute TTL, one random `sdr-test-` room, two participants,
  the configured agent name, and the expected publish/subscribe grants.
- A loopback request with a matching Origin returns 200; an external Host,
  external Origin, or mismatched local Origin returns 403.
- Production mode returns 403 by design.
- Missing LiveKit secrets return 503.
- The production build and TypeScript check pass.
- Local links and the file index are consistent.

## License

MIT for the original code. See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).
Third-party dependencies retain their licenses.
