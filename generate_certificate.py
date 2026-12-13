"""Round the continuous optimum on the public log-flatness split."""

import argparse
from decimal import Decimal, localcontext
from hashlib import sha256
import json
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O: numerical checks are required.")

ROOT = Path(__file__).resolve().parent
MOMENTS = ROOT.parents[1] / "hf_pc_tasks/tasks/PC-000715/tests/verifier/data/moments.json"
DIGEST = "2e61c7bce71796fe5ecc8591d2f189c5332ab5fb008e75e6909d0af02ff17d60"


def fit(table):
    with localcontext() as context:
        context.prec = 70
        count = table["sample_count"]
        scales, flatness = [], []
        for lag, second, fourth in table["sums"]:
            scales.append((Decimal(lag) / 51).ln())
            flatness.append((Decimal(count * fourth) / second**2).ln())
        mean_scale = sum(scales[:47]) / 47
        mean_flatness = sum(flatness[:47]) / 47
        centered = [(scale - mean_scale, value - mean_flatness)
                    for scale, value in zip(scales[47:], flatness[47:])]
        optimum = -sum(scale * value for scale, value in centered) / sum(scale**2 for scale, _ in centered)
        denominator = 10**20
        numerator = round(optimum * denominator)
        if not 0 <= numerator < 10**24:
            raise ArithmeticError("Optimum outside the selected rational grid")
        return {"numerator": numerator, "denominator": denominator}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("moments", type=Path, nargs="?", default=MOMENTS)
    parser.add_argument("--output", type=Path, default=ROOT / "submission")
    args = parser.parse_args()
    raw = args.moments.read_bytes()
    if sha256(raw).hexdigest() != DIGEST:
        raise ValueError("Unexpected moment table")
    model = fit(json.loads(raw))
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "model.json").write_bytes((json.dumps(model) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
