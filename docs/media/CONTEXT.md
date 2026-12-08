# docs/media — the recordings and their sums

One job: hold two privacy-checked demo recordings and the hashes that prove
they are unchanged.

## Inputs
- Source recordings outside the repo; the exact paths are in
  `../../VERIFICATION.md`.
- Reference: `../../NOTICE` (provenance and media terms), `../../SECURITY.md`.

## Process
1. Redact visual PII and mute PII audio before import; keep call timing.
2. Encode a web-compatible MP4; add poster, captions and transcript.
3. Regenerate `SHA256SUMS` after any change.

## Outputs
- `studio-demo.*`, `agile-tech-*`, `SHA256SUMS`.

## Check
`shasum -a 256 -c SHA256SUMS` from this folder (all 8 lines `OK`), plus the
privacy notes in `../../VERIFICATION.md`.
