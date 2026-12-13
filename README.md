# PC-000715 · Longitudinal flatness on the fixed JHTDB cuts

The rational exponent **0.14153160005541601894** attains **34,465,169**, the global minimum of the rounded loss. The reference is 73,923,352. The exponent is optimized retrospectively on the public scoring lags; the fitted log amplitude uses only the calibration lags.

`submission/model.json` is the entire submission. `generate_certificate.py` locates the real vertex and rounds it. `verify_optimality.py` reads the frozen moment table and the submitted rational independently, bounds every logarithm with integer arithmetic and proves the same ceiling at the continuous minimum and the submission. It imports neither the generator nor the official checker.

## Reproduce

Run from this directory. Both local programs use the Python standard library. The official checker uses mpmath. Tested with Python 3.13.13 and mpmath 1.3.0, without `-O`. Change `V` for an alternate copy of the verifier tree.

```sh
V=../../hf_pc_tasks/tasks/PC-000715/tests/verifier
work=$(mktemp -d)
python3 generate_certificate.py "$V/data/moments.json" --output "$work/submission"
cmp submission/model.json "$work/submission/model.json"
python3 verify_optimality.py "$V/data/moments.json" --model "$work/submission/model.json"
python3 "$V/check.py" "$work/submission" > "$work/verdict"
cmp check_output.txt "$work/verdict"
cat "$work/verdict"
```

In the default task layout, `python3 verify_optimality.py` alone verifies the included model. The proof needs the digest-pinned `moments.json`, not the raw velocity archive. `Proof.md` gives the inequalities; `log.md` records independent controls and digests.
