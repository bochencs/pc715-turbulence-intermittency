"""Certify the global integer optimum using only integer and rational arithmetic."""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O: proof checks are required.")

ROOT = Path(__file__).resolve().parent
MOMENTS = ROOT.parents[1] / "hf_pc_tasks/tasks/PC-000715/tests/verifier/data/moments.json"
DIGEST = "2e61c7bce71796fe5ecc8591d2f189c5332ab5fb008e75e6909d0af02ff17d60"
SCALE = 10**55
TERMS = 72


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    require(len(dict(pairs)) == len(pairs), "Repeated model key")
    return dict(pairs)


def read_model(path):
    raw = path.read_bytes()
    require(len(raw) <= 512, "Oversized model")
    model = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    require(type(model) is dict and set(model) == {"numerator", "denominator"}, "Wrong model keys")
    require(all(type(value) is int and 0 <= value < 10**24 for value in model.values()), "Invalid integer")
    require(model["denominator"] > 0, "Nonpositive denominator")
    return Fraction(model["numerator"], model["denominator"])


def unit_log(numerator, denominator):
    """Enclose SCALE*log(r) on [1,2] by a positive atanh series."""
    require(denominator <= numerator <= 2 * denominator, "Log range reduction failed")
    top, bottom = numerator - denominator, numerator + denominator
    power, divisor = top, bottom
    lower = 0
    for index in range(TERMS):
        lower += (2 * SCALE * power) // ((2 * index + 1) * divisor)
        power *= top**2
        divisor *= bottom**2
    return lower, lower + TERMS + 1


def logarithm(numerator, denominator, log_two):
    require(numerator >= denominator > 0, "Expected a ratio of at least one")
    shifts = 0
    while numerator > 2 * denominator:
        denominator *= 2
        shifts += 1
    low, high = unit_log(numerator, denominator)
    return low + shifts * log_two[0], high + shifts * log_two[1]


def centered(samples):
    low = sum(item[0] for item in samples[:47])
    high = sum(item[1] for item in samples[:47])
    return [(47 * left - high, 47 * right - low) for left, right in samples[47:]]


def inner(left, right):
    low = high = 0
    for first, second in zip(left, right, strict=True):
        products = [one * other for one in first for other in second]
        low += min(products)
        high += max(products)
    divisor = 88 * (47 * SCALE)**2
    return Fraction(low, divisor), Fraction(high, divisor)


def coefficients(path):
    raw = path.read_bytes()
    require(sha256(raw).hexdigest() == DIGEST, "Unexpected moment table")
    table = json.loads(raw)
    count, rows = table["sample_count"], table["sums"]
    require(count == 192 * 4095 and [row[0] for row in rows] == list(range(51, 186)), "Wrong split")
    require(18 * SCALE < 8 * (2 * TERMS + 1) * 3**(2 * TERMS + 1), "Series remainder exceeds one tick")
    log_two = unit_log(2, 1)
    scales = centered([logarithm(lag, 51, log_two) for lag, _, _ in rows])
    values = centered([logarithm(count * fourth, second**2, log_two) for _, second, fourth in rows])
    return inner(scales, scales), inner(scales, values), inner(values, values)


def enclose(name, interval):
    low, high = interval
    require(0 < low <= high, f"Invalid {name} enclosure")
    ticks = 10**30
    print(f"{name} in [{low * ticks // 1}, {-((-high * ticks) // 1)}] * 10^-30")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("moments", type=Path, nargs="?", default=MOMENTS)
    parser.add_argument("--model", type=Path, default=ROOT / "submission/model.json")
    args = parser.parse_args()
    candidate = read_model(args.model)
    quadratic, mixed, constant = coefficients(args.moments)
    require(quadratic[0] > 0 and mixed[1] < 0, "No positive, strictly convex minimum")
    slopes = (-mixed[1] / quadratic[1], -mixed[0] / quadratic[0])
    minimum = (10**12 * (constant[0] - mixed[0]**2 / quadratic[0]),
               10**12 * (constant[1] - mixed[1]**2 / quadratic[1]))

    def scaled_loss(exponent):
        return tuple(10**12 * (square * exponent**2 + 2 * cross * exponent + offset)
                     for square, cross, offset in zip(quadratic, mixed, constant))

    submitted = scaled_loss(candidate)
    baseline = scaled_loss(Fraction(925, 6996))
    enclose("minimizer", slopes)
    enclose("scaled minimum", minimum)
    enclose("scaled submission", submitted)
    require(73_923_351 < baseline[0] <= baseline[1] <= 73_923_352, "Incorrect reference")
    optimum = -((-minimum[0]) // 1)
    require(optimum - 1 < minimum[0] <= minimum[1] <= optimum, "Unresolved minimum ceiling")
    require(optimum - 1 < submitted[0] <= submitted[1] <= optimum, "Model misses global optimum")
    require(optimum < 73_923_352, "No record improvement")
    print(f"Global minimum ceiling = submitted ceiling = {optimum}")


if __name__ == "__main__":
    main()
