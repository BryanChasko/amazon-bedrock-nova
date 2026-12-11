"""per-model pricing for the nova family on amazon bedrock.

rates stay None until a published source is recorded in
docs/references/official.md. an unpriced or unknown model prices None
(unknown in the ledger), never a guessed table and never zero.

nova act is the one priced arm today: usd 4.75 per agent hour billed
per second, agent hours are real-world elapsed time while the agent
works, parallel agents bill separately, human-in-the-loop wait is
excluded. sources: heraldstack-mcp nova act fix (pr 114) and the
steering note in .kiro/steering/nova-models.md.
"""

ACT_USD_PER_HOUR = 4.75

# model_id -> (family, modality, usd per 1M input tokens, usd per 1M output tokens)
# ids checked against aws bedrock list-foundation-models, us-west-2,
# 2026-12-13 (read-only). premier and nova multimodal embeddings were
# absent from that listing; they stay listed here with status notes in
# docs/references/official.md and price None like every unpriced model.
MODELS = {
    "amazon.nova-micro-v1:0": ("nova text", "text", None, None),
    "amazon.nova-lite-v1:0": ("nova text", "multimodal", None, None),
    "amazon.nova-pro-v1:0": ("nova text", "multimodal", None, None),
    "amazon.nova-2-lite-v1:0": ("nova text", "multimodal", None, None),
    "amazon.nova-premier-v1:0": ("nova text", "multimodal", None, None),
    "amazon.titan-embed-text-v2:0": ("titan embeddings", "embeddings", None, None),
    "amazon.titan-embed-text-v1:2:8k": ("titan embeddings", "embeddings", None, None),
    "amazon.titan-embed-image-v1:0": ("titan embeddings", "embeddings", None, None),
    "nova-act": ("nova act", "agent", None, None),
}

# cross-region inference profile ids used by the signs bench
# (us.amazon.*, see docs/references/official.md). they price through
# the base model entry.
PROFILE_ALIASES = {
    "us.amazon.nova-lite-v1:0": "amazon.nova-lite-v1:0",
    "us.amazon.nova-pro-v1:0": "amazon.nova-pro-v1:0",
    "us.amazon.nova-2-lite-v1:0": "amazon.nova-2-lite-v1:0",
    "us.amazon.nova-premier-v1:0": "amazon.nova-premier-v1:0",
}


def canonical(model_id):
    return PROFILE_ALIASES.get(model_id, model_id)


def price_for(model_id):
    """(input, output) usd per 1M tokens, or None when unpublished or unknown."""
    entry = MODELS.get(canonical(model_id))
    if entry is None or entry[2] is None:
        return None
    return (entry[2], entry[3])


def estimate_cost(model_id, usage):
    """usd for one reply from its usage, or None when the rate is unknown.

    usage may be None (no reply landed): that is no usage, cost None,
    never zero. a priced model with zero tokens costs zero.
    """
    prices = price_for(model_id)
    if prices is None or usage is None:
        return None
    in_rate, out_rate = prices
    return (
        (usage.get("input_tokens", 0) or 0) * in_rate
        + (usage.get("output_tokens", 0) or 0) * out_rate
    ) / 1e6


def act_cost_usd(elapsed_s):
    """nova act cost: usd 4.75 per agent hour billed per second."""
    return round(elapsed_s * (ACT_USD_PER_HOUR / 3600.0), 6)
