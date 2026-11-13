# Letter to the Templars – Part 3 (Bernhard Esslinger, 2012)

**Answer: `ALERTNESS`** (key **7526134**)

*"Rely not on the help of others -- put your faith in the own **alertness** and may our Lord be with you."*

The letter warns that King Philipp IV signed arrest warrants on 14 September 1307 for "Black Friday", 13 October 1307.

(The challenge page link `level-1/letter-to-the-templars--part-3` returns 404. The ciphertext was downloaded directly from `/media/challenges/add/mtc3-esslinger-17-cipher-en.txt`.)

## Method

The same block transposition as Parts 1 and 2, now with a **7-digit key**: blocks of 7 letters, letters reordered inside each block. 7! = **5,040** possible keys, so this time the key is *rebuilt* from statistics instead of trying each one.

1. **Cut into columns.** 833 letters = exactly 119 blocks of 7. Write each block as a row: 7 columns, 119 letters each.
2. **Score every pair of columns.** For columns i and j, add up how English-like the letter pairs "row's letter in column i, then row's letter in column j" are, over all 119 rows (using English letter-pair frequencies). If j really followed i in the plaintext, those pairs are things like TH, HE, ER and the score is high.
3. **Chain the columns.** Find the order of the 7 columns with the best total score of neighbouring pairs. That order is the original letter order within each block: **7 → 5 → 2 → 6 → 1 → 3 → 4**, i.e. key `7526134`.

The pair table already points the way: column 7's best right-hand neighbour is column 5, column 5's is column 2, column 2's is column 6, and so on.

**Checks:** the code reproduces the challenge's example (`postalcustomer` + 7531426 → `tlsaocpoetmsru`), and re-encrypting the recovered plaintext with 7526134 gives the ciphertext exactly.

Run it: `python solve.py`
