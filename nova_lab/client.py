"""stdlib bedrock converse client shape, transport injected for tests.

the transport is a callable (model_id, request) -> response dict. the
real transport wraps boto3 bedrock-runtime converse; it is built
lazily in cli/botocore code paths only, never at import, so tests and
bin/check run fully offline."""

from nova_lab.pricing import estimate_cost


def build_converse_request(text, max_tokens=1024):
    return {
        "messages": [{"role": "user", "content": [{"text": text}]}],
        "inferenceConfig": {"maxTokens": max_tokens},
    }


def build_embed_request(text):
    """titan text embeddings invoke body."""
    return {"inputText": text}


def parse_converse_reply(response):
    """(text or None, usage dict or None, stop reason or None).

    a reply with no text block (for example a tool_use stop) yields
    text None; usage absent yields None, never zero-filled tokens."""
    text = None
    for block in (response.get("output") or {}).get("message", {}).get("content") or []:
        if isinstance(block, dict) and "text" in block:
            text = block["text"]
            break
    raw_usage = response.get("usage") or None
    usage = None
    if raw_usage is not None:
        usage = {
            "input_tokens": raw_usage.get("inputTokens"),
            "output_tokens": raw_usage.get("outputTokens"),
        }
    stop = response.get("stopReason")
    return text, usage, stop


class NovaClient:
    """one model, one injected transport. cost comes from pricing;
    unpriced models return a reply with cost_usd None."""

    def __init__(self, model_id, transport):
        self.model_id = model_id
        self.transport = transport

    def converse_text(self, text, max_tokens=1024):
        request = build_converse_request(text, max_tokens=max_tokens)
        response = self.transport(self.model_id, request)
        reply_text, usage, stop = parse_converse_reply(response)
        return {
            "model": self.model_id,
            "text": reply_text,
            "usage": usage,
            "stop_reason": stop,
            "cost_usd": estimate_cost(self.model_id, usage),
        }

    def embed_text(self, text):
        request = build_embed_request(text)
        response = self.transport(self.model_id, request)
        embedding = response.get("embedding")
        return {
            "model": self.model_id,
            "embedding": embedding,
            "dimensions": len(embedding) if isinstance(embedding, list) else None,
            "cost_usd": None,
        }
