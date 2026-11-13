# Sticky T52A (madness, 2026)

**Answer: `670258`** (plaintext near the end: `+++YUPWTI888` → 6 7 0 2 5 8)

Plaintext: a mill manual, starting *"THE FACE OF THE BED STONE MUST BE KEPT LEVEL AND THE SPINDLE IN PERFECT TRAM WITH IT…"* and ending *"FROM DESCRIPTIVE PAMPHLET OF THE RICHMOND MILL FURNISHING WORKS BY NORDYKE, MARMON & CO."* followed by the number.

## Key

| Input line | XOR wheel | Start | → Output line |
|---|---|---|---|
| 1 | J | 19 | 4 |
| 2 | D | 3 | 5 |
| 3 | B | 8 | 3 |
| 4 | H | 39 | 1 |
| 5 | F | 43 | 2 |

Permutation `[4, 5, 3, 1, 2]`. It re-encrypts to the exact ciphertext.

## How it was solved (no brute force)

**The idea.** Each character is 5 bits, so the message is 5 rows of bits. The machine XORs each row with a wheel, then shuffles the rows. Because the shuffle is stuck, it only *renames* the rows. So every ciphertext row = one plaintext row XOR one wheel, and the 5 rows can be broken **one at a time**. That's about 650 guesses per row instead of ~10¹⁶ full keys.

**The maths.** English Baudot bits are not 50/50. Space `00100`, E `10000` and T `00001` are common, so most bits are 1 only ~26–37 % of the time:

| bit | b1 | b2 | b3 | b4 | b5 |
|---|---|---|---|---|---|
| ones | 36 % | 29 % | 49 % | 26 % | 37 % |

For one row, XOR out a guessed wheel at a guessed start and count the 1s:
- Wrong guess: still random-looking, so about 50 % ones.
- Right guess: the wheel cancels and the English row returns, so about 35 % ones.

Over 1,817 characters, random noise is σ = √(1817 × 0.25) ≈ 21. A 35 % row sits about 13σ from the middle, so it can't be chance.

**Steps.**
1. Load the files (1,817 symbols).
2. Build the machine and check it reproduces the test vector exactly.
3. Measure the English bit biases (table above).
4. For each ciphertext row, try 10 wheels × all starts and score by distance from 50 %. Rows 1, 2, 4 and 5 give clear peaks (z ≈ 11–13, next best ≈ 5).
5. Row 3 carries b3, which is 49 %, so it has no bias to find. But given the other four bits it is predictable (e.g. `0?000` is almost surely space, not NUL). So try the 6 unused wheels × starts × the 120 row orders and keep the most English-looking text. B@8 wins clearly.
6. Re-encrypt with the key: identical to the ciphertext.
7. Decode letters/figures (`+` = figures, `8` = letters, `9` = space, `43` = line break).
8. Read the number between `+++` and `888`.

## Files

- `sticky_t52_solved.ipynb`: the notebook with every step's results already shown. Open it and read.
- `sticky_t52.ipynb`: the same notebook, clean. Open it and use Run → Run All Cells to solve it yourself.

Start Jupyter with `python -m notebook` in this folder.
