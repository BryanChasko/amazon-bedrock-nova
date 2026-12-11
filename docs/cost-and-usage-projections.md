# cost and usage projections: nova family

status: scenario-only for token models. no live run has landed in
this repo, so token volumes below come from the signs bench record
and rates stay null until a published source is cited in
[references/official.md](references/official.md). nova act is priced.

## nova act (priced)

- rate: usd 4.75 per agent hour, billed per second (4.75/3600 per
  second). agent hours are elapsed working time; parallel agents
  bill separately; human-in-the-loop wait is excluded.
- worked examples (arithmetic on the checked rate):
  - 40.9s of agent time = usd 0.053965 (the heraldstack-mcp spot
    check).
  - one agent-hour = usd 4.75.
  - a 10-agent fleet running 30 wall minutes with every agent busy
    bills 5 agent-hours = usd 23.75, however the wall clock reads.
- unknown: per-task agent seconds stay null until a run ledger row
  records them. `nova_lab act-cost <seconds>` prints the priced
  figure for a recorded duration.

## nova text models (volumes sourced, rates null)

from the signs vision-judge bench (same thank-you composite and
scorecard; see references/official.md):

| model        | input tokens | output tokens | secs | verdict         |
| ------------ | ------------ | ------------- | ---- | --------------- |
| nova-lite    | 5316         | 56            | 2.62 | fail (2 points) |
| nova-pro     | 5316         | 47            | 1.65 | pass            |
| nova-2-lite  | 1992         | 156           | 3.19 | pass (rebuilt)  |
| nova-premier | -            | -             | -    | pending         |
| nova-micro   | -            | -             | -    | not benched     |

cost per bench call = input_tokens x in_rate + output_tokens x
out_rate, all over 1M. with in_rate and out_rate unpublished in local
sources, every cost cell here is null, not zero. the token columns
are the projection input: once a rate page is cited, cost per call is
one multiplication away and the nulls here get replaced, per call,
by ledger rows in this repo.

## embeddings (unpriced)

- titan text v2 is the default embed arm in the eval tracks.
  dimensions and latency are unmeasured in this repo (null).
- nova multimodal embeddings: absent from the us-west-2 foundation
  model listing checked 2026-12-13, so no arm exists to price yet.

## rules for replacing estimates

- one change per run; a first live run fixes the profile id, the
  region, and the seed, and records wall time, tokens, and cost.
- unknown stays null. a projection is never quoted as a measurement.
- fleet spend sums agent seconds per agent, never wall seconds.
