# Verification log · PC-000715

2026-12-13 · Python 3.13.13, mpmath 1.3.0 for the unmodified checker.

- Verified all 135 lag indices and the sample count. The rational proof and the checker's 60-digit interval computation gave 34,465,169. The checker reported L3 with identical lower and upper objective bounds.
- Regenerated the 74-byte model in a new directory; model bytes and official stdout both matched. Both scripts refused `python -O` and a copy of the table with one byte appended.
- The official checker scored the reference 925/6996 at 73,923,352 (L2), 1/7 at 35,264,502 (L3), and 0/1 at 9,147,164,281 (L1). The standalone proof rejected all three as nonoptimal, including the improving exponent.
- A zero denominator and a duplicate `numerator` key each produced L0 and were also rejected by the independent verifier.

SHA-256:

```text
2e61c7bce71796fe5ecc8591d2f189c5332ab5fb008e75e6909d0af02ff17d60  data/moments.json
4ea1f4aadfa901e8a632fea4bae6df714f101b8c3fc623606219d26b97a9174f  check.py
35fae850758e5073b8bdd8b9eb8fa2d09725cf1cf76e8536c45c173238ebc43f  submission/model.json
3b9e056a71b9763fd0d1fbea0c93cec0751d526e4a866c4be87e119368dbb65e  check_output.txt
```
