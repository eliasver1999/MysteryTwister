# Alice's Birthday Party – Part 1 (RUB, 2010/2014)

**Plaintext:** *"Einladung zu meiner Geburtstagsparty. Die Party findet am 11.11.2011 in Cryptonia statt."*
("Invitation to my birthday party. The party takes place on 11.11.2011 in Cryptonia.")

## The weakness

Bob and Bertha share the same modulus N, and Alice sent the **same message m** to both:

- c1 = m^e1 mod N, with e1 = 3
- c2 = m^e2 mod N, with e2 = 65537

## The maths (common modulus attack, no search)

1. gcd(3, 65537) = 1, so the extended Euclidean algorithm finds whole numbers a, b with **a·e1 + b·e2 = 1**.
   Here: **21846·3 + (−1)·65537 = 65538 − 65537 = 1**.
2. Then
   c1^a · c2^b = m^(a·e1) · m^(b·e2) = m^(a·e1 + b·e2) = **m¹ = m** (mod N).
3. b is negative, so c2^b means (c2⁻¹)^1, where c2⁻¹ is the modular inverse of c2 mod N (found with the same Euclidean algorithm).

N is never factored and no private key is needed. It takes milliseconds.

## Undo the encoding

m → hexadecimal → ASCII characters (a base64 string) → base64 decode → the German text above.

Check: m³ mod N = c1 and m^65537 mod N = c2, both true.

Run it: `python solve.py data.txt`
