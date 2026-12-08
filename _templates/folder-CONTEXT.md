# {folder} — {the job in five words}

One job: {the single thing this folder does}.

## Inputs
- Working (this change): `{exact/path}`.
- Reference (every run): `{exact/path}`.
- Do NOT load: {what an eager agent would wrongly pull in}.

## Process
1. If an input is missing or empty, stop and say which.
2. {The change, in numbered steps; a step that is code names its command.}
3. {Hard limits worth restating.}

## Outputs
- `{artifact}` -> `{where it lives}`.

## Check
{One concrete act: a person reads it, a script exits non-zero, or a small
model answers a question. A check that is not a person writes `check.md`
beside the output, first line `pass` or `fail: <why>`. This repo's checks are
executable, so no `check.md` is committed.}
