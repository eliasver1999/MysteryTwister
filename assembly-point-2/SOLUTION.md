# Assembly Point – Part 2 (Schmitt, Sá Diogo, Adolph, 2026)

**Answer: `Q7mP2x`**

| Register | Initial state |
|---|---|
| s15 | `010100010011011` |
| s16 | `1011011010101000` |
| s17 | `00011001001111000` |

s15‖s16‖s17 = 48 bits = bytes `51 37 6d 50 32 78` = **Q7mP2x**.

The decrypted file (`assembly-point-decrypted.eps`) is `Logo_RUB_blau_RGB.eps`, the blue logo of the **Ruhr-Universität Bochum**: the assembly point is RUB.

## The weakness: the majority function leaks each register

Z = MAJ(X0, X1, X2). If one register outputs X0, the other two agree with it, or split one-to-one, in 3 of the 4 equally likely cases, so **Z = X0 in 75% of clock steps** (same for X1, X2). So each register can be tested **on its own**: a wrong state matches the keystream about 50% of the time, the right one about 75%.

Work: 2¹⁵ + 2¹⁶ + 2¹⁷ ≈ 230,000 states instead of 2⁴⁸ ≈ 2.8·10¹⁴ for all three together.

## Known keystream bits (from the file format, no guessing)

1. **Header crib.** An EPS 3.1 file starts with `%!PS-Adobe-3.1 EPSF-3.0`: 23 bytes = 184 keystream bits.
2. **ASCII text.** EPS is text, so nearly every byte is < 128: its top bit is 0, and the matching ciphertext bit *is* the keystream bit. Using the first 3,000 bytes gives 3,161 known bits in total. The few non-ASCII bytes just add a little noise, which the statistics tolerate.

## Result of the correlation test

| Register | Best state | Agreement | 2nd best |
|---|---|---|---|
| 15-bit | 010100010011011 | **74.5%** | 54.1% |
| 16-bit | 1011011010101000 | **74.8%** | 53.7% |
| 17-bit | 00011001001111000 | **75.5%** | 54.1% |

With 3,161 bits, random noise is ±0.9% around 50%, so a 75% match is about 28 standard deviations away from chance. The three winners together regenerate the keystream, which decrypts the whole file to a valid EPS (keystream bits used most-significant-bit first in each byte).

Run it: `python solve.py`
