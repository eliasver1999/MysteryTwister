# A Disguised Code (M. Mertens, 2023)

**Answer: `JATRAVARTIDS`**

Plaintext (Douglas Adams, *The Hitchhiker's Guide to the Galaxy*):

> THE JATRAVARTIDS ARE SMALL BLUE CREATURES WITH MORE THAN FIFTY ARMS EACH, WHO ARE THEREFORE UNIQUE IN BEING THE ONLY RACE IN HISTORY TO HAVE INVENTED THE AEROSOL DEODORANT BEFORE THE WHEEL.

The question "Who or what is so unique here?" points at the Jatravartids.

## How it was solved (no brute force)

**1. Read it as Morse.** The 209 groups decode to letters like `XDOFUFHXZLVR…`.

**2. Measure, don't guess.** The index of coincidence is 0.066, which is English's value (random text is 0.038), so it looks like a simple substitution. But three facts contradict that:
- **No doubled letters** in 209 letters. English normally has several (LL, EE, SS…).
- **E, T, A, N, M, K and W never appear.** These are exactly the *short* Morse codes, and E and T are the most common English letters.
- **Almost every group is 4 symbols long.** All 12 of the 4-symbol Morse letters appear, but almost no short ones.

Together these mean the Morse **letter boundaries are fake**: the spaces were inserted as camouflage.

**3. Count the raw symbols.** Ignoring the spaces there are 780 dots and dashes. 780 = 5 × 156, and the best-known 5-symbol code built from two signs is **Bacon's cipher** (each letter is 5 binary digits).

**4. Decode.** Dot = 0, dash = 1, groups of 5, value 0–25 = A–Z (the 26-letter Bacon alphabet). It reads as English from the first letter, with no bits left over.

This took 4 checks, not a search: the statistics excluded substitution, and the count 780 = 5 × 156 pointed straight at Bacon.

## Files

- `disguised_code_solved.ipynb`: the notebook with every step's results already shown.
- `disguised_code.ipynb`: the same notebook, clean. Use Run → Run All Cells.
- `solve.py`: the same solution as one script (`python solve.py`).
