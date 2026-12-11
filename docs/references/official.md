# official sources: nova family on bedrock

one section per source. each says what it is, where it was checked,
and where it conflicts with the readme or another source.

## aws bedrock foundation model listing (us-west-2)

- what: `aws bedrock list-foundation-models` read-only, profile
  jitsi-video-hosting, region us-west-2, checked 2026-12-13.
- found: amazon.nova-micro-v1:0, amazon.nova-lite-v1:0,
  amazon.nova-pro-v1:0, amazon.nova-2-lite-v1:0,
  amazon.titan-embed-text-v2:0, amazon.titan-embed-text-v1:2:8k,
  amazon.titan-embed-image-v1:0 (plus v1 variants).
- absent: amazon.nova-premier-v1:0 and any nova multimodal embed
  model did not appear. premier absence agrees with the signs bench
  note below, rechecked there on 2026-12-10.
- conflicts: the steering table in `.kiro/steering/nova-models.md`
  lists premier and nova embeddings as family members. family yes,
  listable in us-west-2 today no. the lab prices premier through its
  bench profile id and keeps it pending until a listing shows it.

## signs vision-judge bench spec

- what: `scripts/qa/ergo-fleet/VISION-JUDGE-SPEC.md` in
  chasko-labs/blender-asl-cheremes-signs (merged pr 235), same jay
  thank-you composite and scorecard across arms.
- rows: nova-lite (us.amazon.nova-lite-v1:0) 5316/56 tokens, 2.62s,
  verdict fail on location and palm; nova-pro 5316/47, 1.65s, pass;
  nova-2-lite 1992/156, 3.19s, pass on the rebuilt composite;
  nova-premier pending, dashes, no ledger row.
- reading kept from that spec: lite and pro disagree on the identical
  composite, eye review leans pass with pro, and the cheap arm is not
  yet trusted to rank fits. amazon models only on bedrock.
- conflicts: token counts differ per arm because outputs differ; do
  not read the 2-lite row as the same composite volume as lite/pro
  (rebuilt composite, smaller input).

## heraldstack-mcp nova act pricing

- what: servers/nova-mcp in chasko-labs/heraldstack-mcp, act rate fix
  merged as pr 114 (2026-12-11). both code sites price agent time at
  usd 4.75 per agent hour billed per second; spot check 40.9s =
  usd 0.053965.
- billing basis: agent hours are real-world elapsed time while the
  agent works; parallel agents bill separately; human-in-the-loop
  wait is excluded. same basis in `.kiro/steering/nova-models.md`.
- conflicts: supersedes the older usd 0.006/min session figure still
  visible in bench-repo drafts. use 4.75 per agent hour.

## bedrock pricing tiers (owed)

- what: the steering note records Standard, Priority, and Flex tiers
  for nova text models, with no per-token numbers.
- status: owed. no per-1M-token rate for micro, lite, pro, 2-lite,
  premier, or either embedding family is recorded in any local source
  checked 2026-12-13, so `nova_lab/pricing.py` carries None for all
  of them and cost rows stay null until a published rate page is
  re-read and cited here.
