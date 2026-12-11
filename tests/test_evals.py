import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_tasks():
    return json.loads((ROOT / "evals" / "tasks.json").read_text())


def test_tasks_schema_rules_and_tracks():
    doc = load_tasks()
    assert doc["version"] == 1
    rules = doc["rules"]
    assert rules["no_live_calls_in_check"] is True
    assert rules["live_calls_require_execute"] is True
    assert rules["run_once"] is True
    assert rules["task_qualification"] == "base-fail-reference-pass"
    track_ids = {track["id"] for track in doc["tracks"]}
    assert track_ids == {
        "nova-fixture-hello-world",
        "nova-vision-paired-bench",
        "nova-embeddings-smoke",
    }
    for track in doc["tracks"]:
        assert track["acceptance"]
        assert "cost_usd" in track["metrics"]


def test_every_track_task_resolves_to_fixture_files():
    doc = load_tasks()
    for track in doc["tracks"]:
        for task in track["tasks"]:
            base = ROOT / "evals" / task
            assert (base / "prompt.txt").is_file(), task
            assert (base / "reference.txt").is_file(), task


def test_fixture_prompt_and_reference_agree():
    base = ROOT / "evals" / "fixture" / "hello-world"
    assert "hello nova" in (base / "prompt.txt").read_text()
    assert (base / "reference.txt").read_text().strip() == "hello nova"
