# fleet field notes: nova family

field lessons with sources. a note without a source does not land
here.

## cheap arms disagree, so paired benches come first

- signs bench: nova-lite and nova-pro judged the identical
  thank-you composite and disagreed (lite fail on location and
  palm, pro pass). eye review of the composite leaned pass, with the
  pro arm. source: VISION-JUDGE-SPEC.md in the signs repo, merged
  pr 235.
- rule kept: never let a cheap arm rank fits alone. run the paired
  arms (lite, pro, 2-lite, premier when listable) on the same input
  with the same scorecard before adopting any of them for bulk use.
  the eval track `nova-vision-paired-bench` encodes exactly that.

## rebuilt inputs are not the same bench

- the 2-lite arm ran on a rebuilt 1024x288 composite because the
  original composite was never committed (signs pr 235 reading).
  its input tokens (1992) are not comparable to the lite/pro rows
  (5316) as a like-for-like volume.
- rule kept: commit the bench input, or record that it was rebuilt
  and treat the row as its own arm, never merged into another arm's
  series.

## act fleet billing is per agent, not per wall clock

- nova act bills usd 4.75 per agent hour of elapsed working time;
  parallel agents bill separately and human-in-the-loop wait is
  excluded (heraldstack-mcp pr 114). a fleet dashboard that multiplies
  wall seconds by the rate understates a parallel run by the
  parallelism factor.
- rule kept: ledger rows record per-agent seconds; fleet totals sum
  agent seconds first, then price.

## missing models stay pending, visibly

- nova-premier has a bench row that is dashes and PENDING in the
  signs spec, and it was absent from the us-west-2 foundation model
  listing when rechecked 2026-12-10 there and again here on
  2026-12-13. no zero-filled row was invented for it.
- rule kept: an unlistable model gets a pending row with its absence
  dated, never a zero token count.
