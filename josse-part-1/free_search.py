import sys, os, re, random, numpy as np
lang = sys.argv[1]
sys.argv = ["x", "1"] + ([] if lang == "en" else [lang])
import solve
from josse import A25, decrypt
pairs = [(i, j) for i in range(25) for j in range(i + 1, 25)]
def climb(seed):
    rnd = random.Random(seed); inv = np.array(rnd.sample(range(25), 25))
    val = np.empty(25, dtype=int); val[inv] = np.arange(25)
    best = solve.score(val, inv)
    while True:
        cand = None
        for i, j in pairs:
            solve.swap(val, inv, i, j); s = solve.score(val, inv)
            if s > best + 1e-9 and (cand is None or s > cand[0]): cand = (s, i, j)
            solve.swap(val, inv, i, j)
        if cand is None: return best, "".join(A25[inv[k % 25]] for k in range(1, 26))
        best, i, j = cand; solve.swap(val, inv, i, j)
res = sorted({climb(s) for s in range(150)}, reverse=True)
for s, o in res[:3]:
    print(lang, round(s, 1), o, "25th letter:", o[-1], decrypt(solve.ct, {ch: k + 1 for k, ch in enumerate(o)})[:70])
