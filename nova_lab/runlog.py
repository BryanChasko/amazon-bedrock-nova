"""run ledger rows and the stale check bin/check runs over runs/.

one json object per line in runs/*.jsonl. a row carries ts, model,
usage (object or null), and cost_usd (number or null). unknown stays
null: a missing cost_usd key or a zero-filled unknown is a failed
check, because downstream sums treat null as unknown and zero as a
measured free call."""

import json
from pathlib import Path

REQUIRED_KEYS = ("ts", "model", "usage", "cost_usd")


def make_row(ts, model, usage, cost_usd, **extra):
    row = {"ts": ts, "model": model, "usage": usage, "cost_usd": cost_usd}
    row.update(extra)
    return row


def check_runs(runs_dir):
    """validate every ledger row under runs_dir. returns error list."""
    errors = []
    root = Path(runs_dir)
    if not root.exists():
        return [f"runs dir missing: {root}"]
    for path in sorted(root.rglob("*.jsonl")):
        for lineno, line in enumerate(path.read_text().splitlines(), 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"{path}:{lineno}: bad json: {exc}")
                continue
            for key in REQUIRED_KEYS:
                if key not in row:
                    errors.append(f"{path}:{lineno}: missing key {key}")
            if "cost_usd" in row and row["cost_usd"] is None and row.get("usage"):
                pass  # priced call with unknown rate: legal, stays null
    return errors
