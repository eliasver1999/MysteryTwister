import os, re, sys, time
import numpy as np
from hutton import AZ, alphabet, decrypt

ct = open("ciphertext.txt").read().strip().upper()
PREFIX = 100
C = np.array([AZ.index(ch) for ch in ct[:PREFIX]])

corpus = open(os.path.join(sys.base_prefix, "Lib", "pydoc_data", "topics.py"), encoding="utf-8").read()
letters = np.array([AZ.index(ch) for ch in re.sub(r"[^A-Z]", "", corpus.upper())])
T = np.zeros((26, 26, 26))
np.add.at(T, (letters[:-2], letters[1:-1], letters[2:]), 1)
T = np.log10((T + 0.01) / T.sum())

extra = sys.argv[1] if len(sys.argv) > 1 else None
words = set(w.upper() for w in re.findall(r"\b[a-z]{3,9}\b", corpus))
if extra:
    words |= set(w.strip().upper() for w in open(extra) if w.strip().isalpha() and 3 <= len(w.strip()) <= 9)
words = sorted(words)
print(len(words), "candidate words")

kw1 = words
N = len(kw1)
K = np.array([[AZ.index(w[i % len(w)]) + 1 for i in range(PREFIX)] for w in kw1])

alphabets = {}
for w in words:
    alphabets.setdefault("".join(alphabet(w)), w)
print(len(alphabets), "different starting alphabets")

rows = np.arange(N)


def scores_for(start_alpha):
    S = np.tile(np.array([AZ.index(ch) for ch in start_alpha]), (N, 1))
    P = np.argsort(S, axis=1)
    out = np.empty((N, PREFIX), dtype=int)
    for i in range(PREFIX):
        c = C[i]
        shift = K[:, i] + S[:, 0] + 1
        here = P[:, c]
        there = (here - shift) % 26
        p = S[rows, there]
        S[rows, here] = p
        S[rows, there] = c
        P[rows, p] = here
        P[rows, c] = there
        out[:, i] = p
    return T[out[:, :-2], out[:, 1:-1], out[:, 2:]].sum(axis=1)


t0 = time.time()
best = []
for n, (alpha, w2) in enumerate(alphabets.items()):
    sc = scores_for(alpha)
    j = int(np.argmax(sc))
    best.append((sc[j], kw1[j], w2))
    if n % 1000 == 0:
        print(f"{n}/{len(alphabets)}  {time.time() - t0:.0f}s  best so far {max(best)[:3]}", flush=True)

best.sort(reverse=True)
for s, k1, k2 in best[:5]:
    print(f"{s:8.1f}  {k1:10} {k2:10} {decrypt(ct, k1, k2)[:70]}")
