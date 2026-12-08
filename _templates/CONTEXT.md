# _templates — blank starters

One job: hold the blank folder contract. A new working folder is a copy of
`folder-CONTEXT.md`, not a blank page.

## Inputs
- `../CONTEXT.md` — the workspace contract shape and index.
- `../AGENTS.md` — the routing table the new folder must be added to.

## Process
1. Copy `folder-CONTEXT.md` to `../<folder>/CONTEXT.md`.
2. Fill one job, exact input paths, outputs and one check.
3. Add the folder and its files to the index in `../CONTEXT.md`.

## Outputs
- One new `CONTEXT.md`; no other file is created by the template.

## Check
`python3 _tools/links.py && python3 _tools/index.py` from the repo root.
