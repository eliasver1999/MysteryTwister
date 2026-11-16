# Monoalphabetic substitution with a Nostradamus hint (George Theofanidis)

**Answer: `ALAN TURING`**

The text is a set of sentences from Alan Turing's biography. His name never appears, but the clues do: Enigma, the Polish bombe method, his conviction for homosexuality, the inquest into his death, and his mother Ethel's family, the Stoneys.

> DESPITE THESE ACCOMPLISHMENTS HE WAS NEVER FULLY RECOGNIZED IN HIS HOME COUNTRY DURING HIS LIFETIME DUE TO HIS HOMOSEXUALITY WHICH WAS THEN A CRIME IN THE UK. HERE HE DEVISED A NUMBER OF TECHNIQUES FOR SPEEDING THE BREAKING OF GERMAN CIPHERS INCLUDING IMPROVEMENTS TO THE PREWAR POLISH BOMBE METHOD, AN ELECTROMECHANICAL MACHINE THAT COULD FIND SETTINGS FOR THE ENIGMA MACHINE. AN INQUEST DETERMINED HIS DEATH AS SUICIDE BUT IT HAS BEEN NOTED THAT THE KNOWN EVIDENCE IS ALSO CONSISTENT WITH ACCIDENTAL POISONING. THE STONEYS WERE A PROTESTANT AGLOIRISH GENTRY FAMILY FROM BOTH COUNTY TIPPRARY AND COUNTY LONGFORD WHILE ETHEL HERSELF HAD SPENT MUCH OF HER CHILDHOOD IN COUNTY CLARE.

"AGLOIRISH" and "TIPPRARY" are spelled that way in the plaintext itself (the author's typos), not decryption errors.

## Key

```
cipher: ABCDEFGHIJKLMNOPQRSTUVWXYZ
plain:  GRNSKMFQDTUHIELPVCJABWXYOZ
```

Cipher letters S, Z and others that never or almost never occur are set by elimination. Only the ones that appear in the ciphertext matter.

## The twist: every second word is written backwards

Decrypted as-is, the text reads:

```
DESPITE ESEHT ACCOMPLISHMENTS EH WAS REVEN FULLY DEZINGOCER IN SIH HOME YRTNUOC ...
```

Words 1, 3, 5, … read normally. Words 2, 4, 6, … are reversed: ESEHT = THESE, EH = HE, REVEN = NEVER, DEZINGOCER = RECOGNIZED. That's the Nostradamus hint: Nostradamus was said to hide his writing, for example by mirror-writing.

## Method

1. **Is it really one alphabet?** The index of coincidence (the chance that two random letters of the text are equal) is **0.0647**. English is 0.0667 and random letters are 0.0385. A single substitution keeps the letter frequencies of English intact, just relabelled, so the IC stays at the English value.

2. **Frequency analysis gives a start.** Cipher N is the most common letter (75 of 568, 13%), so it's very likely E. The script sorts cipher letters by frequency and maps them to English's order (E T A O I N S R H …). That's only a rough first key.

3. **Improve the key with four-letter statistics.** The script scores a key by how English its four-letter groups look (log-frequencies counted from Python's own documentation, so no download is needed). It swaps pairs of letters in the key, keeps swaps that raise the score, and shakes the key and climbs again until nothing improves.

4. **Why the first attempt stalled.** With ordinary scoring the search got stuck on "…ENIGMA…IMPROVEMENT…" mixed with nonsense, because half the words are backwards. The fix: count each four-letter group as English **if it reads well forwards or backwards** (`two_way_table`). With that, the key comes out cleanly.

5. **One letter decided by context.** Cipher W occurs only **once**, in HOMOSE?UALITY. With a single occurrence, the statistics can't tell X from J (both are rare). The word itself says X.

6. **Read it.** Turning every second word back round gives the text above, which describes Alan Turing.

Run it: `python solve.py` (about 20 seconds).
