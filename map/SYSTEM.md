# System map

## Objects

| Object | Where | What it is |
| --- | --- | --- |
| Studio page | `web/app/page.tsx` | Browser UI; start button, LiveKit room, state label, controls. |
| Token route | `web/app/api/connect/route.ts` | Mints a short-lived LiveKit token for one room. |
| Worker | `agent.py` | LiveKit agent session with STT, LLM, TTS, VAD. |
| Prompt | `prompt.md` | Conversation boundaries; no booking/CRM. |
| Config | `config.py` | Validates env and resolves names/defaults. |
| Room | LiveKit | Ephemeral audio transport, max two participants. |
| Providers | Deepgram / LiveKit Inference / Cartesia | STT / LLM / TTS. |

## Process

```mermaid
sequenceDiagram
    participant B as Browser
    participant R as Token route
    participant L as LiveKit
    participant W as Worker
    participant P as Providers
    B->>R: POST /api/connect (loopback Host + Origin)
    R->>R: validate local/dev + secrets
    R-->>B: 10-min token + serverUrl
    B->>L: join random 2-person room
    L->>W: dispatch AGENT_NAME
    W->>P: STT / LLM / TTS
    P-->>W: transcript / reply / audio
    W-->>L: assistant audio
    L-->>B: speaker audio + state
```

## Effects

| Effect | Evidence | Limit |
| --- | --- | --- |
| Audio leaves the machine | worker → providers | Provider retention unknown. |
| Cost per session | provider usage | No local cap or estimate. |
| Short-lived access | 10-minute token | No revocation; local process can mint. |
| No persistence | no database/CRM/calendar | Browser and LiveKit state only. |
| Interruption | VAD + `interruption.enabled` | Model behaviour is not guaranteed. |

## Not in this map

Phone dialing, SIP, CRM, calendar, booking, payments, recording, analytics, auth,
multi-tenant isolation. Adding any of those changes the threat model and the claims.
