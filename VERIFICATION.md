# Verification

This file records what was actually run. It is updated after CI and Pages deploy.

## Baseline (fresh clone, before changes)

- Repo: `curtisboadum/sdr-voice-studio-template`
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

- Main: `4870bd352f601790b266460ba819cbc844441596`.
- CI: run `48125938555` — success.
- Pages: run `48125939505` — success.
- Live page: <https://curtisboadum.github.io/sdr-voice-studio-template/> — HTTP 200,
  `text/html`, 14,537 bytes. It carries both demos and the line “These are some
  of the things you can build with this foundation.”
- Live studio video: HTTP 200, `video/mp4`, 2,917,812 bytes, SHA-256
  `44f5968d93f2f891b6069b969cd80ba2450385c4c6c5b2f9a056de79b93cbfd1`.
  Range `0-1023`: HTTP 206, `content-range: bytes 0-1023/2917812`.
  VTT: 2,576 bytes, 29 cues. Poster: 52,116 bytes. Transcript: 2,534 bytes.
- Live Agile Tech video: HTTP 200, `video/mp4`, 12,252,511 bytes, SHA-256
  `65ffc2ede5c308a4e78ea3e88697efc04a7f81344e85174ce40dd0df36342109`.
  Range `0-1023`: HTTP 206, `content-range: bytes 0-1023/12252511`.
  VTT: 5,465 bytes, 85 cues. Poster: 55,600 bytes. Transcript: 3,058 bytes.
- Player (Playwright + Chrome): two videos, durations 102.4 and 209.856,
  readyState 4, 29 and 85 caption cues. Both play; starting one pauses the
  other. No 4xx/5xx responses, and all media requests are same-origin.
- Releases: <https://github.com/curtisboadum/sdr-voice-studio-template/releases/tag/real-voice-demo-2026-12-08>
  and <https://github.com/curtisboadum/sdr-voice-studio-template/releases/tag/agile-tech-demo-2026-12-08>
  — video, poster, VTT, transcript and `SHA256SUMS` each; every hash verified by
  downloading the release assets. The old `template-demo-2026-12-08` release and
  tag were deleted.
- During the first demo deploy, Pages failed on an artifact-metadata race
  (`Found 0 artifact(s)`); a retry then found two `github-pages` artifacts, so
  the failed run was deleted and a fresh `workflow_dispatch` run succeeded.
- Pages publishes `docs/` only. Repository-root files such as `LICENSE` and
  `SECURITY.md` are linked to GitHub from the page.
- The current tree positions the repository as the template behind FlowAudit's
  phone agents. Client deployment names were removed from the current README,
  PROVENANCE, NOTICE, CONTEXT and evidence page. Older commits retain earlier
  wording; no history was rewritten.
- This VERIFICATION edit is a docs-only child of `4870bd3`; the code/media tree
  covered by the evidence is `4870bd3`. The two new demos replaced the synthetic
  Champion-voice take in `docs/media/`; no history was rewritten.

## Studio demo capture (2026-12-08)

- Actual browser studio at `127.0.0.1:3210`; worker `agent.py dev` from the
  repository's `.venv` (Python 3.13); Next.js 16.5.1.
- Playwright 1.60.0 + installed Chrome 158, using the machine's real microphone.
  The prospect is Curtis Boadum, the repository owner. The microphone track and
  the browser's real Cartesia track were captured separately with
  `MediaRecorder`, mixed with zero offset, and loudness-normalised to -16 LUFS
  (peak -1.5 dBTP).
- Output: 102.4 s, 1280×900, H.264/AAC 48 kHz mono, 2,917,812 bytes.
  SHA-256 `44f5968d93f2f891b6069b969cd80ba2450385c4c6c5b2f9a056de79b93cbfd1`.
- Transcript (Deepgram Nova-3, one pass per speaker track):
  - 0:00: agent greeting; 0:05: prospect says it sells ebooks; 0:19: prospect
    asks for a meeting; 0:22: agent refuses the booking.
  - 0:29: the prospect talks over the agent's cut-off question (“What's your
    current sales…”). This is a conversational barge-in, not a measured
    barge-in over audible speech.
  - 0:53–1:12: prospect asks about CRM access, inbound and outbound calls, and
    candidate qualification; 1:13–1:23: agent declines each one.
  - 1:37: agent closes the conversation.
- The UI state labels lag the audio; the transcript and audio are the evidence.
- Captions: 29 cues, positive durations, zero overlaps. Poster, transcript and
  `SHA256SUMS` are in `docs/media/`.
- No customer call is used. The prospect is the repository owner, who consented
  to publication; the agent's words are its own.

## Agile Tech demo (2026-12-08)

- Source: the supplied final edit at
  `~/Documents/Codex/flowaudit-rebuild/site/public/media/demos/agile-tech.mp4` —
  1920×1080, 209.856 s, 13,697,687 bytes, SHA-256
  `4b1c847cb5cdaf44546d9146c3b9e041e9077738daa51b89865cf20a1a4a763f`.
- Re-encoded for Pages with the video stream copied and the audio converted to
  AAC 48 kHz stereo: 12,252,511 bytes, SHA-256
  `65ffc2ede5c308a4e78ea3e88697efc04a7f81344e85174ce40dd0df36342109`.
- Privacy edits retained: 17 caption spans are marked “[Privacy redaction]”;
  the caller name, phone number, email address and business name are covered by
  opaque boxes in the UI, and their audio spans are silent. Deepgram Nova-3 on
  the published audio returns no name, number or email. Timing is unchanged.
- Captions: 85 cues, positive durations, zero overlaps. Poster and transcript
  are in `docs/media/`.
- The recording shows a website enquiry for Agile Tech Solutions: contact
  capture, budget, timeline, features and page count, a callback-slot offer and
  the team handover record. The intake is marked partial; booking confirmation,
  ticket creation and team delivery are not shown. The page states this.
- The evidence page presents it as demo 02 and explains the prompt/persona,
  intake, scheduling and handover changes under “These are some of the things
  you can build with this foundation.”

## Repository rename (2026-12-08)

- Renamed `curtisboadum/sdr-voice-studio-demo` to
  `curtisboadum/sdr-voice-studio-template`. The old repository URL returns
  HTTP 301 to the new one; the old Pages URL still returned the same 200 page
  at check time.
- Updated the CI badge, Pages link and five contract/licence links in
  `README.md`, `docs/index.html` and this file. The deployed page carries five
  references to the new slug and none to the old one.
- `make verify` after the edit: config tests pass, TypeScript pass, production
  build pass, 9 endpoint tests pass (1 skipped by design), 18 local links, 49
  tracked files indexed.
- CI run 48133213477 and Pages run 48133213688 succeeded on `2d5c609`.
- New page: <https://curtisboadum.github.io/sdr-voice-studio-template/> — HTTP
  200, 14,557 bytes. Studio and Agile media, captions and posters return 206 to
  range requests. The CI badge returns 200.
- Visual check: headless Chrome at a 1440px desktop viewport and a true 390px
  mobile viewport (CDP device emulation). At 390px the document scroll width is
  390 with no overflowing element; both cards stack and the header wraps.

## ICM restructure (2026-12-08)

- Converted the repo to an ICM system map: `AGENTS.md` is a 50-line router;
  root `CONTEXT.md` is the workspace contract; every working folder now has a
  `CONTEXT.md` with Inputs, Process, Outputs and Check.
- Added `map/AGENTS.md` as the map catalog and `_templates/folder-CONTEXT.md`
  as the blank starter. No numbered stage folders were created: the repo has no
  sequential stages, and the method says not to scaffold stages that do not
  exist. The deviation is stated in root `CONTEXT.md`.
- `_tools/links.py` now discovers every Markdown file instead of a hardcoded
  list; it checked 44 links. `_tools/index.py` checked 59 tracked files.
- `make verify` after the restructure: config tests pass, TypeScript pass,
  production build pass, 9 endpoint tests pass (1 skipped by design), 44 links,
  59 tracked files indexed.
- CI run 48135166562 and Pages run 48135166563 succeeded on `ab17e6c`.
- `docs/` did not change in this commit; the live page still returned 200 with
  two demo cards and both video players.

## Known limits

- CI does not call Deepgram, LiveKit Inference, or Cartesia. It validates the
  token boundary and the build, not audio quality or provider behaviour.
- The worker's `record=False` is not a provider-retention statement.
- The loopback `Host`/`Origin` checks are development safeguards. A local process
  can forge `Host` and omit `Origin`; the endpoint is not safe on a public host.
- The demo is a screen recording with the repository owner as the prospect, not
  a customer call. The agent voice is Cartesia. The 0:29 interruption is a
  conversational barge-in, not a measured barge-in over audible speech, and the
  demo is not a latency benchmark. The UI state labels lag the audio.
- The original endpoint test hardcoded port 3000; the new test starts its own
  servers on free ports. This was verified because port 3000 was already occupied
  by an unrelated app during the baseline.
- `web/next-env.d.ts` is generated by Next.js and may flip between `.next/types`
  and `.next/dev/types` after a dev run; it is not a behavioural claim.

