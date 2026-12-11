import json

from nova_lab.runlog import check_runs, make_row


def write_ledger(tmp_path, lines):
    ledger = tmp_path / "ledger"
    ledger.mkdir()
    (ledger / "calls.jsonl").write_text(lines)
    return ledger


def test_null_cost_row_with_usage_passes(tmp_path):
    row = make_row(
        "2026-12-13T00:00:00Z",
        "amazon.nova-pro-v1:0",
        {"input_tokens": 5316, "output_tokens": 47},
        None,
    )
    ledger = write_ledger(tmp_path, json.dumps(row) + "\n")
    assert check_runs(str(ledger)) == []


def test_missing_cost_key_fails(tmp_path):
    row = {"ts": "2026-12-13T00:00:00Z", "model": "amazon.nova-pro-v1:0", "usage": None}
    ledger = write_ledger(tmp_path, json.dumps(row) + "\n")
    errors = check_runs(str(ledger))
    assert any("missing key cost_usd" in e for e in errors)


def test_bad_json_fails(tmp_path):
    ledger = write_ledger(tmp_path, "{not json\n")
    errors = check_runs(str(ledger))
    assert any("bad json" in e for e in errors)
