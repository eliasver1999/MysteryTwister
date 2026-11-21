# Bigram Substitution – Part 1 (Tutorial) (Bernhard Esslinger & Lillin Modi, 2025)

**Answer:** the key in `solution.txt`: 676 ciphertext bigrams on one line, in plaintext order AA, AB, …, ZZ, with `??` for the 454 pairs the text never uses. The file is 2028 bytes, the size the PDF predicts.

```
FI KC VH SQ ?? RO QX ?? YG ?? LE JC ?? RN ?? XS ?? EE UJ UW XX HT XD ?? ?? ?? ... WK ?? ?? BY ?? ?? ??
```

## Method

This is a known-plaintext attack, and nothing has to be guessed:

1. The cipher replaces each plaintext letter pair with one of 676 ciphertext pairs (a fixed permutation).
2. `bgs_cleanedPT.txt` (the lyrics of "Take This Waltz", letters only) and `bgs_ciphertext.txt` are both 1568 letters long, so they line up as 784 bigram pairs.
3. Walk through both texts two letters at a time and record `PT bigram -> CT bigram`.
4. Check that the mapping is consistent in both directions. It is: no plaintext bigram maps to two ciphertext bigrams, and no ciphertext bigram comes from two plaintext bigrams.
5. That gives **222 distinct pairs**. Write the key as 26×26 entries in PT order and fill the gaps with `??`.

The output matches the example in the PDF: it starts `FI KC VH SQ ?? RO QX ?? YG ?? LE …` and ends `… WK ?? ?? BY ?? ?? ??`.

The rest of the key can't be recovered, because those plaintext bigrams never appear in the text. Later parts of the series give less known plaintext, so real cryptanalysis is needed there.

Run it (the input files come from the challenge's "Additional files" zip):

```
python solve.py bgs_cleanedPT.txt bgs_ciphertext.txt > solution.txt
```
