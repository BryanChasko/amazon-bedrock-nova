from nova_lab.client import NovaClient, build_converse_request, parse_converse_reply


def converse_response(text="hello nova", in_tok=5316, out_tok=56, stop="end_turn"):
    return {
        "output": {"message": {"role": "assistant", "content": [{"text": text}]}},
        "stopReason": stop,
        "usage": {"inputTokens": in_tok, "outputTokens": out_tok},
    }


def test_build_converse_request_shape():
    req = build_converse_request("hi", max_tokens=16)
    assert req["messages"][0]["content"] == [{"text": "hi"}]
    assert req["inferenceConfig"]["maxTokens"] == 16


def test_parse_reply_text_usage_stop():
    text, usage, stop = parse_converse_reply(converse_response())
    assert text == "hello nova"
    assert usage == {"input_tokens": 5316, "output_tokens": 56}
    assert stop == "end_turn"


def test_parse_reply_tool_use_has_no_text_and_no_zero_fill():
    resp = {
        "output": {"message": {"content": [{"toolUse": {"toolUseId": "t1"}}]}},
        "stopReason": "tool_use",
    }
    text, usage, stop = parse_converse_reply(resp)
    assert text is None
    assert usage is None
    assert stop == "tool_use"


def test_client_roundtrip_cost_null_until_rate_sourced():
    def transport(model_id, request):
        assert model_id == "amazon.nova-pro-v1:0"
        return converse_response()

    client = NovaClient("amazon.nova-pro-v1:0", transport)
    out = client.converse_text("hello nova")
    assert out["text"] == "hello nova"
    assert out["usage"]["input_tokens"] == 5316
    assert out["cost_usd"] is None


def test_embed_text_reports_dimensions_cost_null():
    def transport(model_id, request):
        assert request == {"inputText": "hello nova"}
        return {"embedding": [0.1, 0.2, 0.3]}

    client = NovaClient("amazon.titan-embed-text-v2:0", transport)
    out = client.embed_text("hello nova")
    assert out["dimensions"] == 3
    assert out["cost_usd"] is None
