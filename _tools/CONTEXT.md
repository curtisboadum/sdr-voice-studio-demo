# _tools — the checks that keep the catalog honest

One job: fail the build when a local link or a tracked file is unaccounted for.

## Inputs
- `links.py`: every Markdown file under the repo (excluding `.git`, `.venv`,
  `node_modules`, `.next`, `__pycache__`), plus `../docs/index.html` and
  `../NOTICE`.
- `index.py`: `git ls-files` and `../CONTEXT.md`.

## Process
1. `python3 _tools/links.py` resolves every relative link and asset.
2. `python3 _tools/index.py` fails if a tracked file has no row in the index.

## Outputs
- Exit 0 with a count; exit 1 with the missing paths.

## Check
`make verify` runs both from the repo root; CI repeats them on every push and
pull request.
