# Token endpoint contract

`POST /api/connect`

## Inputs

| Input | Required | Rule |
| --- | --- | --- |
| HTTP method | yes | `POST` only. |
| `Host` header | yes | `localhost` or `127.0.0.1`, optional `:port`. |
| `Origin` header | no | If present, must equal `http://<Host>`. |
| `NODE_ENV` | yes | Must not be `production`. |
| `LIVEKIT_URL` | yes | `wss://…`; returned to the browser. |
| `LIVEKIT_API_KEY` | yes | Signs the token; never returned. |
| `LIVEKIT_API_SECRET` | yes | Signs the token; never returned. |
| `AGENT_NAME` | no | Default `ai-sdr`. |

## Outputs

| Status | Body | Meaning |
| --- | --- | --- |
| `200` | `{"token": "<jwt>", "serverUrl": "wss://…"}` | Token minted. `Cache-Control: no-store`. |
| `403` | `{"error": "This test endpoint is available locally only."}` | Production, non-loopback Host, or mismatched Origin. |
| `503` | `{"error": "LiveKit environment variables are missing on the server."}` | One or more server secrets absent. |
| `500` | `{"error": "Could not create a LiveKit session."}` | Token construction failed. |

## Token invariants

- `video.room` starts with `sdr-test-` and is randomly generated per request.
- `video.roomJoin`, `canPublish`, `canSubscribe`, `canPublishData` are true.
- `roomConfig.maxParticipants` is `2`.
- `roomConfig.agents[0].agentName` equals `AGENT_NAME` (default `ai-sdr`).
- `exp - nbf` is `600` seconds.
- `sub` starts with `tester-`.
- The response does not contain `LIVEKIT_API_SECRET`.

## Check

```sh
cd web && npm run build
python3 -m unittest discover -s tests -p test_local_endpoint.py -v
```

The test starts its own dev and production servers on free ports. It does not need
a worker or real provider keys.

## Failure modes

- If the server is run with `npm run start`, every request returns `403` by design.
- If `web/.env.local` exists, the missing-secret test is skipped because Next loads it.
- The checks are not authentication. Do not expose the route.
