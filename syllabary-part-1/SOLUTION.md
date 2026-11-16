# The Syllabary Cipher – Part 1 (Nils Kopal, 2022)

**Answer: `THEADVANCEDENCRYPTIONSTANDARD`** (the first 29 characters)

> THE ADVANCED ENCRYPTION STANDARD (AES), ALSO KNOWN BY ITS ORIGINAL NAME RIJNDAEL (DUTCH PRONUNCIATION RINDAL [3]), IS A SPECIFICATION FOR THE ENCRYPTION OF ELECTRONIC DATA ESTABLISHED BY THE U.S. NATIONAL INSTITUTE OF STANDARDS AND TECHNOLOGY (NIST) IN 2001.

The "3" is a digit straight from the table: it's the footnote marker [3] from the Wikipedia sentence.

## Method

Nothing has to be broken here. Both keys are given:

- **Digit key** `12345678901234567890`: rows are numbered 1234567890 and columns 1234567890, the same as the printed table.
- **Keyword**: none, so the table isn't permuted.

So decryption is a plain lookup:

1. Cut the 282 digits into **141 pairs**. The first digit picks the row and the second picks the column.
2. Look up each pair in the table. A cell can hold a letter, a digit or a whole syllable:

```
98=THE 11=A 31=D 04=V 14=AN 28=CE 34=DE 60=N 25=C 81=R 09=Y 79=P 01=TI 76=ON 91=ST 15=AND ...
 THE    A    D    V    AN    CE    DE    N    C    R    Y    P    TI    ON    ST    AND
```

3. Join the pieces: THE ADVANCED ENCRYPTION STANDARD…

That's why the ciphertext is so short for the text: 141 symbols carry 208 characters, because syllables like THE, AND and ING take one symbol each. Later parts of the series hide the digit key and/or the table order, and then real cryptanalysis is needed.

Run it: `python solve.py`
