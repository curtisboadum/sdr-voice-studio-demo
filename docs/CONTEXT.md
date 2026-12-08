# docs — the evidence page

One job: publish the same verified claims as a static GitHub Pages page.

## Inputs
- Working: `index.html`, `media/` (see `media/CONTEXT.md`).
- Reference: `../VERIFICATION.md` (numbers and limits), `../README.md`,
  `../contracts/token.md`, `../SECURITY.md`.
- Do NOT load: the whole repo; take each claim from the file that owns it.

## Process
1. Edit `index.html`; keep the two demo cards, the build note and the limits.
2. Match every number to `../VERIFICATION.md`; do not add an unverified claim.
3. Run `make verify`, push, and let `../.github/workflows/pages.yml` deploy.

## Outputs
- `index.html`, `media/`, `.nojekyll`.

## Check
`python3 _tools/links.py` plus a live check: page 200, media 206, captions
present. Record the result in `../VERIFICATION.md`.
