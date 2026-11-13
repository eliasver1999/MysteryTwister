# The Einstein Enigma (Luis Hiker, 2018)

**Answer: `raffiniert ist der herrgott aber boshaft ist er nicht genesis yehi or quantensantos`**

## Lines 1–4: anagrams of an Einstein quote in German

| Line | Anagram of |
|---|---|
| Terra iff in | RAFFINIERT |
| De Terrors tight | IST DER HERRGOTT |
| Sabbath fore | ABER BOSHAFT |
| Christ nite | IST ER NICHT |

*"Raffiniert ist der Herrgott, aber boshaft ist er nicht"*: "Subtle is the Lord, but malicious He is not" (Einstein, Princeton 1921).

The challenge PDF shows line 1 as "Terra if n" because the PDF lost its "fi" ligatures (the same thing turned "first" into "rst"). The full line "Terra iff in" has exactly the letters of RAFFINIERT.

## Line 5: anagram of a Bible book

SEE SIGN → **GENESIS**.

## Lines 6 and 7: substitution + Atbash, read right to left

For each ciphertext letter:
1. Look it up in the **bottom** row of the table (table 1 for letters 1, 3, 5…; table 2 for 2, 4, 6…) and take the letter above it. This is the table used backwards.
2. Apply Atbash (A↔Z, B↔Y, …).
3. Reverse the word, because Hebrew is read right to left.

| Line | After steps 1–2 | Reversed |
|---|---|---|
| `!ya ovqo` | ROIHEY | **YEHI OR** ("let there be light", Genesis 1:3) |
| `AAXPWHLRXPWWM` | SOTNASNETNAUQ | **QUANTENSANTOS** |

Line 7 is a play on words: German *Quanten* (quanta, the novel's physics) + *Santos*, the author J. R. dos Santos.

Table 2 sends two letters to the same G, so one position of line 7 has two options (S or B). Only S gives a word.

## The trap

The challenge's own example (`aacc` → `FGBX` → `UTYC`) uses the tables forwards. Applying them forwards to line 6 gives nonsense (`GTWITT`, `ZNPFMA`, …). Only the backwards lookup gives Hebrew, so I tried each possible reading of the rules and kept the one that produced real words.

Run it: `python solve.py`
