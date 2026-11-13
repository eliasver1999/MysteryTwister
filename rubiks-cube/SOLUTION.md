# Twisting the Rubik's Cube (Rezek, Rademacher, 2025)

**Answer (all 16 bytes): `b2b22aee02138f5744a2f120fd666003`**

The challenge asks for at least 12 of 16 bytes. All 16 are recovered, and the key reproduces the ciphertext exactly.

## Weakness 1: two Feistel rounds show their inside

Plaintext = (L0, R0). Round 1: R1 = L0 ⊕ F(k₀, R0). Round 2: R2 = R0 ⊕ F(k₁, R1). Output = **(R2, R1)**.

R1 is printed as the second half of the ciphertext, so both round-function evaluations are fully known:

- F(k₀, R0) = L0 ⊕ R1
- F(k₁, R1) = R0 ⊕ R2

with k₀ = key and k₁ = key rotated right by one byte.

(The plaintext is 100 bytes, padded with eight `0x08` bytes to the 108-byte block.)

## Weakness 2: cube centres never move

F scrambles the 54 bytes with 16 face turns, then XORs key byte (i mod 16) onto position i. A face turn never moves the **centre** of any face: positions 4, 13, 22, 31, 40, 49. There, output = input ⊕ key byte, so:

key byte = input ⊕ output (no search at all)

6 centres × 2 rounds = **12 key bytes** (indices 0, 1, 3, 4, 5, 6, 7, 8, 12, 13, 14, 15). The two rounds never disagree, which confirms the setup.

## The last 4 bytes (2, 9, 10, 11)

Every output byte is *some* input byte ⊕ its key byte, because the turns only move bytes around. So a key byte v is only possible if, for every position it covers, output ⊕ v is a byte that occurs in the input. In both rounds that leaves 1, 2, 1 and 1 candidates. The 2 remaining combinations are checked by encrypting the plaintext; exactly one gives the ciphertext.

## Code

`solve.py` is self-contained. It reads the plaintext and ciphertext from `challenge.py` as data only and has its own cube and Feistel implementation, so it never runs the downloaded code. Run it: `python solve.py`.
