# Hill Cipher (Peter Uelkes, 2022)

**Answer: `PROPORTIONATE 5 11`** (last word, det(M) mod 26, trace(M) mod 26)

```
M = [ 2 17 24 23 10  4 15 18]
    [22  7  2 12 11  9  6 16]
    [15  0  6 25  0  6 13 16]
    [15 18 12  6 11  1 15  2]
    [ 7  5 15 23  3 14 22  8]
    [11  7 21  2  5 17 24 14]
    [11 25  3 25  5  3 25 19]
    [ 1 16  4 14 15 19  6 23]
```

The plaintext is a 512-letter passage from the Brown Corpus (letters only, from offset 945691 of the joined letter stream). It ends "…be prudentially weighed and found proportionate", followed by a comma in the corpus, so PROPORTIONATE is a whole word.

## Method

The PDF says brute force is hopeless (~10^90 invertible 8×8 matrices), and none is needed. The Hill cipher is linear, and the challenge says where the plaintext comes from:

1. Split the 512 ciphertext letters into 64 blocks of 8. Find 8 blocks C1..C8 whose 8×8 matrix is invertible mod 26.
2. Write other ciphertext blocks as combinations of them: C9 = Σ aᵢ·Cᵢ (mod 26). The coefficients aᵢ come straight from the ciphertext.
3. Since every block is encrypted as c = M·p, the **same** relation must hold for the plaintext: P9 = Σ aᵢ·Pᵢ. That doesn't involve M at all.
4. Join the Brown Corpus into one A–Z stream and test that relation (for 3 different target blocks) at every offset at once with numpy. Exactly **one** offset passes.
5. With plaintext and ciphertext known: M = C·P⁻¹ (mod 26). This M re-encrypts all 64 plaintext blocks to the given ciphertext.
6. det(M) ≡ 5 and trace(M) ≡ 11 (mod 26).

The whole run takes about 25 seconds and uses no key search.

Run it:

```
pip install numpy sympy nltk
python -c "import nltk; nltk.download('brown')"
python solve.py
```
