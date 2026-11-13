# Alice's Birthday Party – Part 2 (RUB)

**Plaintext:** *"Einladung zu meiner Geburtstagsparty. Die Party findet am 20.12.2012 in Bletchley statt."*
→ **when: 20.12.2012, where: Bletchley**

## The weakness

Alice sends the **same message m** to three people, each with a different modulus but the **same small exponent e = 3**:

c1 = m³ mod N1, c2 = m³ mod N2, c3 = m³ mod N3

## The maths (Håstad's broadcast attack, no search)

1. **Chinese Remainder Theorem.** Knowing m³'s remainder modulo N1, N2 and N3 fixes m³ modulo N1·N2·N3. (The three N share no factor, which I checked.)
2. **No wrap-around.** m < each Ni, so m³ < N1·N2·N3. The CRT result is therefore **m³ itself**, as an ordinary whole number, not a remainder.
3. **Ordinary cube root.** Take the integer cube root (binary search). Unlike modular roots, this is easy.

Nothing is factored and no private key is needed. Checks: the CRT value is an exact cube, and m³ mod Ni = ci for all three.

Then undo the encoding as in Part 1: m → hex → ASCII (base64) → decode.

Run it: `python solve.py data.txt`
