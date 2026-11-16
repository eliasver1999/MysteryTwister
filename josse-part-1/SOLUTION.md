# The Josse Challenge – Part 1 (Nils Kopal, 2023)

**Answer: `THEDOMESTICCAT`**

> THE DOMESTIC CAT HAS A SMALLER SKULL AND SHORTER BONES THAN THE EUROPEAN WILDCAT. MALES ARE LARGER THAN FEMALES. THE CAT SKULL IS UNUSUAL AMONG MAMMALS IN HAVING VERY LARGE EYE SOCKETS AND A POWERFUL SPECIALIZED JAW. WITHIN THE JAW, CATS HAVE TEETH…

(W is written as VV, because the Josse alphabet has no W.)

**Lookup order** (numbers 1–25): `FUEYPBHTVZQGDIOMRJSNLCXKA`

## The cipher in numbers

Every letter is a number from 1 to 25, and 25 counts as 0. Decryption is just subtraction:

```
P1 = −C1
P2 = C2 − P1        (the second letter uses P1, not C1)
Pi = Ci − Ci−1      (i ≥ 3)
```

The earlier attempts failed partly by reading rule 2 as C2 = P2 + C1. The worked example in the PDF (04 → 01) shows it's P2 + P1.

## Free letters before any search

1. **Doubled cipher letters.** If Ci = Ci−1, then Pi = 0, which counts as 25. So every double stands for the same plaintext letter, whichever one has number 25. The ciphertext has 26 doubles in 207 letters (12.6%), so that letter is very common. It's **A**. The earlier work assumed E, which is why it never converged.
2. **The letter after a cipher A.** Cipher A has number 25, which counts as 0, so Pi = Ci − 0 = Ci. The plaintext letter is the same as the cipher letter.

Together these give 36 of the 207 letters with no guessing, all correct:

```
cipher: ROJBLGOVRBEAATOOVVESSOQIBAKFCJJDFNURVRNGJTEBATOOZJAEBTAONXXJUQALVBBIPP
free:   ............AT.A.A..A.....K...A..............T.A...E...O..A....L..A..A
plain:  THEDOMESTICCATHASASMALLERSKULLANDSHORTERBONESTHANTHEEUROPEANVVILDCATMA
```

## Why one number can be chosen freely

Every equation has the form "letter = letter − letter" (25 counts as 0). Multiplying **all** numbers by the same factor (not a multiple of 5) keeps every equation true and decrypts to the same text. So the key is only fixed up to these 20 scalings: setting one letter to 1 loses nothing. You get an equivalent table that isn't necessarily Josse's original one.

## Search

`solve.py` fixes the number-25 letter (it tries E, A, T and S) and searches the other 24 positions. It swaps pairs of letters and keeps any swap that makes the decryption score better on English four-letter frequencies (counted from Python's docstrings, with W changed to VV). When it gets stuck, it scrambles 2–4 letters and climbs again. Plain annealing and plain steepest ascent both got stuck; the scramble-and-climb loop is what finds it.

Run it: `python solve.py` (several minutes). `josse.py` holds the cipher itself and checks it against the PDF's example (`HELLOVVORLD` → `USVNCTQOLFI`).
