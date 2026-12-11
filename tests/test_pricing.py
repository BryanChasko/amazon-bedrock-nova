from nova_lab.pricing import act_cost_usd, estimate_cost, price_for


def test_act_cost_bills_per_second_at_4_75_per_agent_hour():
    # spot check carried from the heraldstack-mcp act fix: 40.9s -> 0.053965
    assert act_cost_usd(40.9) == 0.053965
    assert act_cost_usd(3600) == 4.75
    assert act_cost_usd(0) == 0


def test_unpriced_models_return_none_not_zero():
    usage = {"input_tokens": 5316, "output_tokens": 56}
    assert price_for("amazon.nova-lite-v1:0") is None
    assert estimate_cost("amazon.nova-lite-v1:0", usage) is None


def test_unknown_model_returns_none():
    usage = {"input_tokens": 10, "output_tokens": 5}
    assert price_for("amazon.nova-9.9") is None
    assert estimate_cost("amazon.nova-9.9", usage) is None


def test_missing_usage_is_unknown_not_free():
    assert estimate_cost("amazon.nova-pro-v1:0", None) is None


def test_profile_alias_prices_through_base_model():
    assert price_for("us.amazon.nova-pro-v1:0") == price_for("amazon.nova-pro-v1:0")
