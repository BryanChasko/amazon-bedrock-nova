# run logs

start with the [readme](../README.md). these files are evidence for
its measured figures, not a tutorial.

no runs yet. each run writes a folder under `runs/<run>/` with a
manifest and one jsonl ledger whose rows carry `ts`, `model`,
`usage`, and `cost_usd`. unknown is null, never zero: an unpriced
model records its tokens and a null cost, and `bin/check` fails any
row that drops the cost key or stops parsing.
