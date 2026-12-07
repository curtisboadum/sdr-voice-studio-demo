# Worker session contract

## Inputs

| Input | Required | Rule |
| --- | --- | --- |
| `LIVEKIT_URL` | yes | `wss://…`. |
| `LIVEKIT_API_KEY` | yes | LiveKit API key. |
| `LIVEKIT_API_SECRET` | yes | LiveKit API secret. |
| `DEEPGRAM_API_KEY` | yes | Deepgram STT. |
| `CARTESIA_API_KEY` | yes | Cartesia TTS. |
| `LLM_MODEL` | no | Default `openai/gpt-4o-mini`; a slash is preserved. |
| `CARTESIA_VOICE_ID` | no | Default voice. |
| `AGENT_NAME` | no | Default `ai-sdr`; must match the token dispatch. |
| `prompt.md` | yes | Conversation boundaries. |

## Outputs

- One LiveKit room participant with the configured agent name.
- A short greeting that identifies the assistant as an AI demo.
- Listening/thinking/speaking state changes in the browser.
- Interruption handling through Silero VAD; `interruption.enabled=true`, `mode=vad`.
- No booking, calendar, CRM write, phone call, or persistence.

## Invariants

- `record=False` in `AgentSession.start`.
- The prompt says: no calendar or CRM tools; never claim to have booked, updated,
  or sent anything; no payment or sensitive data requests.
- The default model uses LiveKit Inference, so no separate OpenAI key is required.
- A real session sends audio/text to Deepgram, LiveKit Inference, and Cartesia.

## Check

Offline:

```sh
python3 -m unittest discover -s tests -p test_config.py -v
```

Optional, provider calls and cost:

```sh
.venv/bin/python check_services.py
.venv/bin/python test_room.py   # worker + studio running
```

`test_room.py` is not part of CI. It needs real credentials and a live room; it
checks greeting audio, a synthetic caller turn, and a spoken reply.

## Failure modes

- Missing or malformed `LIVEKIT_URL` fails fast in `config.py`.
- A model name without `/` is prefixed with `openai/`.
- A mismatched `AGENT_NAME` leaves the room without the expected worker.
- Provider quotas or outages surface as failed audio, not as a local fallback.
