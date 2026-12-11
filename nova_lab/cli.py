"""offline cli: ledger check and price lookup. no live bedrock calls."""

import json
import sys

from nova_lab.pricing import MODELS, act_cost_usd, price_for
from nova_lab.runlog import check_runs


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) == 2 and argv[0] == "check":
        errors = check_runs(argv[1])
        for error in errors:
            print(f"runlog: {error}")
        if errors:
            return 1
        print(f"runlog: ok ({argv[1]})")
        return 0
    if len(argv) == 2 and argv[0] == "price":
        prices = price_for(argv[1])
        print(json.dumps({"model": argv[1], "usd_per_1m": prices}))
        return 0
    if len(argv) == 2 and argv[0] == "act-cost":
        print(act_cost_usd(float(argv[1])))
        return 0
    if len(argv) == 1 and argv[0] == "models":
        for model_id, (family, modality, in_rate, out_rate) in sorted(MODELS.items()):
            print(f"{model_id}\t{family}\t{modality}\t{in_rate}\t{out_rate}")
        return 0
    print("usage: nova-lab check <runs-dir> | price <model-id> | act-cost <seconds> | models")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
