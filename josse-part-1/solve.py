import os, random, re, sys
import numpy as np
from josse import A25, decrypt

ct = "".join(ch for ch in open("ciphertext.txt").read() if ch.isalpha())
C = np.array([A25.index(ch) for ch in ct])
E = A25.index("E")

corpus_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(sys.base_prefix, "Lib", "pydoc_data", "topics.py")
text = re.sub(r"[^A-Z]", "", open(corpus_path, encoding="utf-8").read().upper()).replace("W", "VV")
idx = np.array([A25.index(ch) for ch in text])
Q = np.zeros((25, 25, 25))
np.add.at(Q, (idx[:-2], idx[1:-1], idx[2:]), 1)
Q = np.log10((Q + 0.01) / Q.sum())


def plain_idx(val, inv):
    x = val[C]
    p = np.empty(len(C), dtype=int)
    p[0] = (25 - x[0]) % 25
    p[1] = (x[1] - p[0]) % 25
    p[2:] = (x[2:] - x[1:-1]) % 25
    return inv[p]


def score(val, inv):
    L = plain_idx(val, inv)
    return Q[L[:-2], L[1:-1], L[2:]].sum()


PAIRS = [(i, j) for i in range(1, 25) for j in range(i + 1, 25)]


def swap(val, inv, i, j):
    inv[i], inv[j] = inv[j], inv[i]
    val[inv[i]], val[inv[j]] = i, j


def climb(seed):
    rnd = random.Random(seed)
    others = [i for i in range(25) if i != E]
    rnd.shuffle(others)
    inv = np.array([E] + others)
    val = np.empty(25, dtype=int)
    val[inv] = np.arange(25)
    best = score(val, inv)
    while True:
        cand = None
        for i, j in PAIRS:
            swap(val, inv, i, j)
            s = score(val, inv)
            if s > best + 1e-9 and (cand is None or s > cand[0]):
                cand = (s, i, j)
            swap(val, inv, i, j)
        if cand is None:
            return best, "".join(A25[inv[k % 25]] for k in range(1, 26))
        best, i, j = cand
        swap(val, inv, i, j)


if __name__ == "__main__":
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    results = sorted({climb(seed) for seed in range(runs)}, reverse=True)
    for s, order in results[:5]:
        pt = decrypt(ct, {ch: k + 1 for k, ch in enumerate(order)})
        print(f"{s:8.1f}  {order}  {pt[:60]}")

