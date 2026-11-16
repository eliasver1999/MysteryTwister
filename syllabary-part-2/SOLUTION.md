# The Syllabary Cipher – Part 2 (Nils Kopal, 2022)

**Answer: `DIFFIEHELLMANKEYEXCHANGE`** (the first 24 characters)

> DIFFIE–HELLMAN KEY EXCHANGE [nb 1] IS A METHOD OF SECURELY EXCHANGING CRYPTOGRAPHIC KEYS OVER A PUBLIC CHANNEL AND WAS ONE OF THE FIRST PUBLIC-KEY PROTOCOLS AS CONCEIVED BY RALPH MERKLE AND NAMED AFTER WHITFIELD DIFFIE AND MARTIN HELLMAN. [1][2] DH IS ONE OF THE EARLIEST PRACTICAL EXAMPLES OF PUBLIC KEY EXCHANGE IMPLEMENTED WITHIN THE FIELD OF CRYPTOGRAPHY. PUBLISHED IN 1976 BY DIFFIE AND HELLMAN, THIS IS THE EARLIEST PUBLICLY KNOWN WORK THAT PROPOSED THE IDEA OF A PRIVATE KEY AND A CORRESPONDING PUBLIC KEY.

The stray "NB1" and "12" are Wikipedia's footnote markers.

**Digit key:** `91028357645673910248`, which means:

| | |
|---|---|
| column labels | `9 1 0 2 8 3 5 7 6 4` (written over columns 1 to 10 of the table) |
| row labels | `5 6 7 3 9 1 0 2 4 8` (written next to rows 1 to 10) |

For example, the ciphertext starts with `79`. Row label 7 is the 3rd row of the table and column label 9 is the 1st column, so `79` = **D**. `solve.py` prints the key in the same format the PDF uses (columns first, then rows).

## Why this is small

The table itself is known (no keyword), so the only secret is how the digits 0–9 are written on the rows and on the columns. That's two separate shuffles of 10 digits:

- rows: 10! = 3.6 million
- columns: 10! = 3.6 million

Together 1.3·10¹³ keys, too many to try, but the two shuffles barely interfere with each other: fixing one row label correctly already makes a whole row of the table decrypt to the right cells wherever it appears. That gives the search a slope to climb.

## Method

1. Cut the 612 digits into **306 pairs** (first digit = row label, second = column label).
2. Start with random row and column labelings. Swap two row labels or two column labels and keep the swap if the decrypted text looks more English (four-letter frequencies from Python's docstrings). When nothing helps, shake 1–3 labels and climb again; repeat from several random starts.
3. **The trap, and the fix.** The table also holds the digits 0–9. With a weak penalty the search "cheated": it decoded symbols into digits so that the letters on either side joined into nice English four-letter groups (the first run read `…INTERNETHAS…` mixed with junk like `0O77OLOU998`). Real text contains very few digits, so each decoded digit now costs 12 points. With that the key comes out cleanly.

Run it: `python solve.py` (about 15 seconds).
