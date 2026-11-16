# Assembly Point – Part 1 (Lars Adolph, Bernhard Esslinger, 2026)

**Answer: `A7FFE595B483`**

| Part | Value | Hex |
|---|---|---|
| s_8 (state before clock 1) | `10100111` | `A7` |
| p (period) | 255 | `FF` |
| z_32 (outputs of clocks 1–32) | `11100101 10010101 10110100 10000011` | `E595B483` |

Full period (255 bits, from clock 1):

```
111001011001010110110100100000110001101011000101010100110000010111010111110110111011000010100101
111010011111111010100001110011110000110110011010001111011100011101000000011111000100101000100010
110101011100100011001001001110000001000010011011110011001110111
```

## The idea: the register shows itself, then you walk backwards

**1. Eight output bits are the whole register.** Each clock outputs bit 0 and shifts everything one place right. So the bit now in position k comes out exactly k clocks later. That means the outputs of clocks 41–48 are just the register before clock 41, read from bit 0 up to bit 7:

```
outputs 41..48 : 1 1 0 0 0 1 0 1
state before 41: 10100011   (bit 7 … bit 0)
```

No search is needed: 8 bits of output give an 8-bit state directly.

**2. The register can be stepped backwards.** Going forward, the new bit 7 is b7 ⊕ b3 ⊕ b2 ⊕ b0 of the old state (mask 0x8D), and the rest shifts right. Going back, the old bits 7…1 are the current bits 6…0. The only missing bit is the old b0, which went out as output. Because bit 0 is one of the taps, it can be solved for:

```
old b0 = current b7 ⊕ old b7 ⊕ old b3 ⊕ old b2
```

Every step is reversible, so 40 steps back from the state before clock 41 gives **s_8 = 10100111 = 0xA7**.

**3. Check.** Running forward from 0xA7 reproduces all 48 captured bits (clocks 41–88). The first 8 bits fix the state; the other 40 are an independent check, and all of them match.

**4. Period.** Clocking from 0xA7 until the state repeats takes **255 steps**, which is 2⁸ − 1, the most an 8-bit LFSR can have (every non-zero state appears once). So 0x8D's feedback polynomial is primitive. With a full period, any non-zero starting state gives the same cycle, just shifted.

**5. z_32.** These are the first 32 outputs from clock 1, written first bit first: `E595B483`.

Run it: `python solve.py`
