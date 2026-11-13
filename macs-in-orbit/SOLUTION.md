# MACs in Orbit

**Key: `!Super_Geheim!`** (14 characters; the reference `mac.py` prints "The key is correct.")

## The weakness

The tag is M[i] = A[i] · A[i+1] + KE[i] with A[i] = KE[i] ⊕ I[i]. The command I is known, so every A[i] depends on just one unknown key character, and each tag entry links two neighbouring key characters:

**M[i] − KE[i] = A[i] · A[i+1]**

## The maths (one guess, then everything follows)

1. Guess KE[0] (68 options). That gives A[0] = KE[0] ⊕ I[0].
2. A[1] must equal (M[0] − KE[0]) / A[0]. It has to divide exactly, and KE[1] = A[1] ⊕ I[1] has to be a valid character (0–67). Usually at most one KE[1] fits.
3. Repeat along the command: KE[1] gives KE[2], and so on up to KE[27].
4. The last entry wraps around: M[27] − KE[27] must equal A[27] · A[0], which closes the loop.

Only **1 of the 68 starting guesses** survives all 28 checks. The 28 key characters it gives repeat every 14, so the key is the first 14: `!Super_Geheim!`.

Work done: about 68 short chains, nothing like 68¹⁴ ≈ 5·10²⁵ possible keys. The design flaw is that the tag hands out exact products of key-dependent values, and anyone who knows the command can undo those products one by one.

Run it: `python solve.py`, then `python mac.py` to check with the official code.
