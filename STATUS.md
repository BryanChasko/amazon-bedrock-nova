# status

## 2026-12-13 nova lab scaffolded to the ergo shape

- made the repo public (was private) after a secrets scan of the
  nine scaffold files came back clean; visibility verified with
  `gh repo view`.
- added `nova_lab/` (pricing with null-unknown semantics, offline
  client shapes, runlog ledger gate), `evals/` (three tracks plus the
  hello-world fixture), `tests/`, `bin/check` with a pre-push hook,
  `docs/references/official.md`, projections, and fleet field notes.
- grounded prices: nova act usd 4.75 per agent hour billed per
  second (heraldstack-mcp pr 114); per-token rates for micro, lite,
  pro, 2-lite, premier, and both embedding families are unpublished
  in every local source checked, so they are null here, owed a cited
  re-read, never guessed.
- grounded bench: signs vision-judge rows (lite 5316/56 fail, pro
  5316/47 pass, 2-lite 1992/156 pass on a rebuilt composite,
  premier pending) carried into the projections doc with sources.
- grounded listing: `aws bedrock list-foundation-models` read-only
  in us-west-2 on 2026-12-13 shows the nova text ids and titan embed
  ids in `nova_lab/pricing.py`; premier and nova multimodal embeddings
  are absent, recorded as pending and owed, not zero-filled.
- no live bedrock call has run in this repo. first live run stays
  execute-gated behind the eval tracks.
- deletions: none. the `.kiro/` scaffold and `GEMINI.md` stay; lab
  docs supersede steering notes where they conflict.
