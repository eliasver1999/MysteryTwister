#!/usr/bin/env python3
"""MysteryTwister – Hill Cipher (Level 2, Peter Uelkes).

8x8 Hill cipher mod 26, ciphertext only; the plaintext is 512 letters from the
Brown Corpus. No key search: we use linearity.

1. Find 8 ciphertext blocks C1..C8 that are invertible mod 26 and express a
   9th block as C9 = sum a_i * C_i (mod 26).
2. Because c = M p, the same coefficients hold for the plaintext:
   P9 = sum a_i * P_i. Scan every offset of the Brown Corpus letter stream
   and keep the offsets that satisfy this (one vectorized dot product).
3. For the matching offset: M = C * P^-1 (mod 26), decrypt, report the last
   word, det(M) and trace(M) mod 26.

Needs: numpy, sympy, nltk with the 'brown' corpus downloaded.
"""
import re
import numpy as np
from sympy import Matrix
from nltk.corpus import brown

N = 8
ct = open("ciphertext.txt").read().strip()
cv = np.array([ord(ch) - 65 for ct_ in [ct] for ch in ct_], dtype=np.int64)
blocks = cv.reshape(-1, N)                       # 64 blocks of 8 letters


def inv_mod(m):
    try:
        return Matrix(m).inv_mod(26)
    except ValueError:
        return None


# 1. pick an invertible set of 8 CT blocks (columns) and a 9th block
idx = None
for s in range(len(blocks) - N):
    Cm = Matrix(blocks[s:s + N].T.tolist())
    Ci = inv_mod(Cm)
    if Ci is not None:
        idx = s
        break
assert idx is not None
basis = list(range(idx, idx + N))
targets = [b for b in range(len(blocks)) if b not in basis][:3]
coef = {t: np.array((Ci * Matrix(blocks[t].tolist())).applyfunc(lambda x: x % 26), dtype=np.int64).ravel()
        for t in targets}

# 2. Brown Corpus as one letter stream
text = re.sub(r"[^A-Z]", "", " ".join(brown.words()).upper())
L = np.frombuffer(text.encode(), dtype=np.uint8).astype(np.int64) - 65
n_off = len(L) - len(ct)
ok = np.ones(n_off, dtype=bool)
for t, a in coef.items():
    lhs = np.zeros((n_off, N), dtype=np.int64)
    for i, b in enumerate(basis):
        for k in range(N):
            lhs[:, k] += a[i] * L[b * N + k: b * N + k + n_off]
    rhs = np.stack([L[t * N + k: t * N + k + n_off] for k in range(N)], axis=1)
    ok &= ((lhs - rhs) % 26 == 0).all(axis=1)
hits = np.nonzero(ok)[0]
print("matching corpus offsets:", hits.tolist())

# 3. recover M and verify against all 64 blocks
for off in hits:
    P = L[off:off + len(ct)].reshape(-1, N)
    Pi = inv_mod(Matrix(P[basis].T.tolist()))
    if Pi is None:
        continue
    M = (Matrix(blocks[basis].T.tolist()) * Pi).applyfunc(lambda x: x % 26)
    Mn = np.array(M.tolist(), dtype=np.int64)
    if not ((Mn @ P.T) % 26 == blocks.T).all():
        continue
    pt = "".join(chr(65 + x) for x in P.ravel())
    det = int(M.det()) % 26
    tr = int(M.trace()) % 26
    print("M =\n", Mn)
    print("plaintext end:", pt[-60:])
    print(f"det={det} trace={tr}")
