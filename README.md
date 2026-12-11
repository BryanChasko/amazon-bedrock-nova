# amazon bedrock nova lab

decision: use this repo to price and bench the nova family on amazon
bedrock (micro, lite, pro, 2-lite, premier, titan embeddings, nova
embeddings, nova act) before spending on any of them at volume. nova
is hosted only: there are no open weights to self-host, so this lab
measures rates, token volumes, and verdicts through the bedrock api.
today exactly one arm carries a sourced price (nova act at usd 4.75
per agent hour); every per-token rate is null until a published
source is cited, and unknown costs stay null in the ledger, never
zero. do not quote a projection from here as a measurement.

the lab follows the [ergo](https://github.com/BryanChasko/ergo)
shape: small fixture tasks, a run ledger with unknown as null, and
`bin/check` gating every change.

## the family

| model                  | bedrock id                         | kind       | rate today          |
| ---------------------- | ---------------------------------- | ---------- | ------------------- |
| nova micro             | amazon.nova-micro-v1:0             | text       | null (unpublished)  |
| nova lite              | amazon.nova-lite-v1:0              | multimodal | null (unpublished)  |
| nova pro               | amazon.nova-pro-v1:0               | multimodal | null (unpublished)  |
| nova 2 lite            | amazon.nova-2-lite-v1:0            | multimodal | null (unpublished)  |
| nova premier           | amazon.nova-premier-v1:0           | multimodal | pending, unlisted   |
| titan embeddings text  | amazon.titan-embed-text-v2:0       | embeddings | null (unpublished)  |
| titan embeddings image | amazon.titan-embed-image-v1:0      | embeddings | null (unpublished)  |
| nova multimodal embed  | owed                               | embeddings | absent from listing |
| nova act               | nova-act (agent hours, not tokens) | agent      | usd 4.75/agent hour |

ids checked against `aws bedrock list-foundation-models` in
us-west-2 on 2026-12-13. premier and nova multimodal embeddings were
absent from that listing; see [docs/references/official.md](docs/references/official.md).

## what is measured already (inherited bench)

the signs repo benched one composite across arms (merged pr 235):
nova-pro passed in 1.65s, nova-2-lite passed on a rebuilt composite,
nova-lite failed two scorecard points on the same input, and premier
stays pending. token volumes and the lesson (cheap arms disagree, so
paired benches come first) live in
[docs/cost-and-usage-projections.md](docs/cost-and-usage-projections.md)
and [docs/fleet-field-notes.md](docs/fleet-field-notes.md). no live
run has landed in this repo yet.

## run the offline check

```bash
python3 -m venv .venv && .venv/bin/pip install pytest ruff
bin/check
```

tests run fully offline against a fake transport. live bedrock calls
are execute-gated (see [evals/tasks.json](evals/tasks.json) rules)
and never happen inside `bin/check`.

## layout

| path                                 | what it is                                                   |
| ------------------------------------ | ------------------------------------------------------------ |
| `nova_lab/pricing.py`                | per-model rates; unpriced and unknown models return None     |
| `nova_lab/client.py`                 | converse/embed request shapes with an injected transport     |
| `nova_lab/runlog.py`                 | ledger rows and the check `bin/check` runs over `runs/`      |
| `evals/tasks.json`                   | three tracks: fixture, paired vision bench, embeddings smoke |
| `docs/references/`                   | one section per source, with conflicts named                 |
| `docs/cost-and-usage-projections.md` | act priced; token volumes sourced; rates null                |
| `runs/`                              | run ledgers; unknown is null, never zero                     |

## housekeeping

the `.kiro/` steering scaffold and `GEMINI.md` predate this lab. the
docs here supersede the steering notes where they conflict (rates
and listing status especially). the scaffold stays for reference.
