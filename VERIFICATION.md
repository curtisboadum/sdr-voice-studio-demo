# Verification

This file records what was actually run. It is updated after CI and Pages deploy.

## Baseline (fresh clone, before changes)

- Repo: `curtisboadum/sdr-voice-studio-demo`
- Commit: `175fac4e59ef88d927aff30489bb25775991e7b4`
- Python: 3.9.6 (system); Node: 26.13.1; npm: 11.20.0
- `python3 -m unittest discover -s tests -p test_config.py -v`: **3/3 pass**
- `cd web && npm ci`: pass
- `cd web && npm run typecheck`: pass
- `cd web && npm run build`: **first run exits 1** after the build because
  `next@16.4.2` emits a security upgrade nudge; an immediate retry passes. The
  app was in the affected range `16.0.0 - 16.4.4`.
- `npm audit --omit=dev`: one moderate advisory (`GHSA-mfr8-8qww-v76h`).
- The documented endpoint test hardcodes port 3000. On this machine port 3000 was
  already owned by an unrelated app, so the baseline endpoint result was measured
  on a shifted port and is not a valid check of this repo.
- Missing at baseline: `LICENSE`, `SECURITY.md`, CI, `Makefile`, link/index checks,
  token-claim assertions, self-starting endpoint tests.

Raw baseline evidence: `/Users/curtis/Code/_review/2026-12-07-public-repos/evidence/phase1/sdr/`.

## Changes verified

- `next` upgraded from `16.4.2` to `16.5.1`; `npm audit --omit=dev` reports zero
  vulnerabilities.
- `web/next.config.ts` disables generated `web/AGENTS.md` and the agent-upgrade
  nudge. The repo-level `AGENTS.md` is the authoritative context.
- Endpoint tests now start their own development, production and missing-env
  servers on free ports. They no longer depend on port 3000 or an unrelated app.
- Token claims, production rejection, missing-secret 503, external Host/Origin
  rejection and mismatched local Origin rejection are asserted.
- MIT license, `SECURITY.md`, `AGENTS.md`, `CONTEXT.md`, contracts, map, link
  checker, file index, CI and Pages workflow are added.

## Post-change commands

Run in the hardening worktree on 2026-12-07:

- `make verify`: **exit 0**
  - 8 config tests pass.
  - `npm run typecheck` passes.
  - `npm run build` passes on Next.js 16.5.1.
  - 10 endpoint/token tests pass (dev 200, token claims, localhost, external
    Host/Origin 403, mismatched Origin 403, missing Origin documented, GET 405,
    production 403, missing-secret 503).
  - `_tools/links.py`: 8 local links checked.
  - `_tools/index.py`: 39 tracked files indexed.
- `make audit`: `found 0 vulnerabilities` after the Next.js 16.5.1 upgrade.
- Raw log: `evidence/phase1/sdr/post-change-make-verify.log`, SHA-256
  `fdca8c2d432d9137eaa32a6f58131625a71689e83152cc2555bc8284129d3419`.
- Audit log: `evidence/phase1/sdr/post-change-audit.log`, SHA-256
  `e1f1eef8b42074f17e9bd154103228d5e470a4665ef1ff1e4c65f017f936f168`.

## Final evidence (2026-12-08)

- Main: `b0d76b0ab5b17e9c96cb92358c275281c4c98641`.
- CI: run `48055487640` — success.
- Pages: run `48055487546` — success.
- Live page: <https://curtisboadum.github.io/sdr-voice-studio-demo/> — HTTP 200,
  `text/html`, title “The template for building phone agents — evidence”.
- Live video: HTTP 200, `video/mp4`, 1,537,959 bytes, SHA-256
  `540237fa47b58b852c873c8ebedda45dbc2a5ea6c094ac985fa23e0036ff8ca6`.
  Range `0-1023`: HTTP 206, `content-range: bytes 0-1023/1537959`.
- Live VTT: HTTP 200, 1,294 bytes, 14 cues. Poster: HTTP 200, 52,381 bytes.
- Player (Playwright + Chrome): duration 60.5, readyState 4, 14 caption cues,
  play/pause works, and the only media requests are same-origin.
- Release: <https://github.com/curtisboadum/sdr-voice-studio-demo/releases/tag/template-demo-2026-12-08>
  — source video, poster, VTT, transcript and `SHA256SUMS`; all hashes verified
  by downloading the release assets.
- Pages publishes `docs/` only. Repository-root files such as `LICENSE` and
  `SECURITY.md` are linked to GitHub from the page.
- The current tree positions the repository as the template behind FlowAudit's
  phone agents. Client deployment names were removed from the current README,
  PROVENANCE, NOTICE, CONTEXT and evidence page. Older commits retain earlier
  wording; no history was rewritten.
- This VERIFICATION edit is a docs-only child of `b0d76b0`; the code/media tree
  covered by the evidence is `b0d76b0`.

## Demo capture (2026-12-08)

- Actual browser studio at `127.0.0.1:3210`; worker `agent.py dev` from the
  `~/ai-sdr/.venv` Python 3.13 environment; Next.js 16.5.1.
- Playwright 1.65.2 + Chrome; fake microphone from `/tmp/prospect-final3.wav`.
  The prospect voice is the local VoiceStudio Champion profile (OmniVoice,
  profile `51db45a9`, instruct “male, young adult, high pitch, american
  accent”). The agent audio is the browser's real Cartesia track captured with
  `MediaRecorder`; both tracks were mixed with a 1.5 s offset.
- Output: 60.5 s, 1280×900, H.264/AAC 48 kHz, 1,537,959 bytes.
  SHA-256 `540237fa47b58b852c873c8ebedda45dbc2a5ea6c094ac985fa23e0036ff8ca6`.
- Transcript (Deepgram Nova-3 on the mixed audio):
  - 9.5 s: prospect says it sells accounting software; 15.0 s: agent asks about
    typical clients.
  - 23.5 s: prospect asks “Can you book a meeting for me?”
  - 26.0 s: prospect interrupts the booking turn (“Sorry to interrupt, we also
    work with enterprise clients”). The agent never answers the 23.5 s request.
  - 29.4 s: agent responds to the interruption.
  - 47.5 s: prospect re-asks the boundary; 49.5 s: “That's correct. I can't book
    meetings in this demo environment.”
- This is a conversational turn interruption, not a measured barge-in over
  audible speech. The UI state labels lag the audio; the transcript and audio
  are the evidence.
- Captions: 14 cues, positive durations, zero overlaps. Poster, transcript and
  `SHA256SUMS` are in `docs/media/`.
- No real caller is in the recording. The agent's words are its own.

## Known limits

- CI does not call Deepgram, LiveKit Inference, or Cartesia. It validates the
  token boundary and the build, not audio quality or provider behaviour.
- The worker's `record=False` is not a provider-retention statement.
- The loopback `Host`/`Origin` checks are development safeguards. A local process
  can forge `Host` and omit `Origin`; the endpoint is not safe on a public host.
- The demo is a synthetic-prospect screen recording, not a customer call. The
  prospect voice is the local VoiceStudio Champion profile (OmniVoice
  `51db45a9`); the agent voice is Cartesia. The interruption is a conversational
  turn interruption, not a measured barge-in over audible speech. The UI state
  labels lag the audio; the demo is not a latency benchmark.
- The original endpoint test hardcoded port 3000; the new test starts its own
  servers on free ports. This was verified because port 3000 was already occupied
  by an unrelated app during the baseline.
- `web/next-env.d.ts` is generated by Next.js and may flip between `.next/types`
  and `.next/dev/types` after a dev run; it is not a behavioural claim.

