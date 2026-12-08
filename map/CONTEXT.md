# map — walk the system without reading the tree

One job: answer "what is this" and "what else moves" from three tables that
cite the files owning each fact.

## Inputs
- `SYSTEM.md` — objects, process, effects.
- `../contracts/token.md`, `../contracts/session.md` — the invariants the map
  points at.
- Do NOT load: the source tree, `../docs/media/`, prior reviews.

## Process
1. Find the noun in `SYSTEM.md` → Objects.
2. Read its `Where` path only when the row is not enough.
3. Before changing anything with a cost, privacy or persistence effect, read
   the Effects row and the contract it names.

## Outputs
- None. The map is a catalog: it cites source and never becomes a second spec.
- One card (`SYSTEM.md`), not `objects/`, `processes/` and `effects/` folders:
  the tree is small enough for one table, and the method says to stop at the
  catalog when it is.

## Check
`python3 _tools/links.py` (every link resolves). Walk test: from `../AGENTS.md`,
a cold agent reaches an object row in two reads.
