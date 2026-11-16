import ast
import glob
import os
import random

import numpy as np

from josse import A25, decrypt

ct = "".join(ch for ch in open("ciphertext.txt").read() if ch.isalpha())
C = np.array([A25.index(ch) for ch in ct])


def english_corpus():
    parts = []
    for f in glob.glob(os.path.dirname(os.__file__) + "/**/*.py", recursive=True):
        try:
            tree = ast.parse(open(f, encoding="utf-8").read())
        except Exception:
            continue
        for node in ast.walk(tree):
            if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef)):
                doc = ast.get_docstring(node)
                if doc:
                    parts.append(doc)
    text = "".join(c for c in " ".join(parts).upper() if "A" <= c <= "Z").replace("W", "VV")
    return np.array([A25.index(c) for c in text])


idx = english_corpus()
Q = np.zeros(25 ** 4)
np.add.at(Q, ((idx[:-3] * 25 + idx[1:-2]) * 25 + idx[2:-1]) * 25 + idx[3:], 1)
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
    return Q[((L[:-3] * 25 + L[1:-2]) * 25 + L[2:-1]) * 25 + L[3:]].sum()


PAIRS = [(i, j) for i in range(1, 25) for j in range(i + 1, 25)]


def swap(val, inv, i, j):
    inv[i], inv[j] = inv[j], inv[i]
    val[inv[i]], val[inv[j]] = i, j


def climb(val, inv):
    best = score(val, inv)
    improved = True
    while improved:
        improved = False
        for i, j in PAIRS:
            swap(val, inv, i, j)
            s = score(val, inv)
            if s > best + 1e-9:
                best, improved = s, True
            else:
                swap(val, inv, i, j)
    return best


def search(letter25, rnd, starts=3, stall_limit=40):
    best = None
    for _ in range(starts):
        others = [i for i in range(25) if i != A25.index(letter25)]
        rnd.shuffle(others)
        inv = np.array([A25.index(letter25)] + others)
        val = np.empty(25, dtype=int)
        val[inv] = np.arange(25)
        cur = climb(val, inv)
        stall = 0
        while stall < stall_limit:
            trial_inv = inv.copy()
            for _ in range(rnd.randint(2, 4)):
                i, j = rnd.sample(range(1, 25), 2)
                trial_inv[i], trial_inv[j] = trial_inv[j], trial_inv[i]
            trial_val = np.empty(25, dtype=int)
            trial_val[trial_inv] = np.arange(25)
            s = climb(trial_val, trial_inv)
            if s > cur:
                cur, inv, val, stall = s, trial_inv, trial_val, 0
            else:
                stall += 1
        if best is None or cur > best[0]:
            best = (cur, inv.copy())
    return best


def free_letters():
    out = ["."] * len(ct)
    for i in range(2, len(ct)):
        if ct[i] == ct[i - 1]:
            out[i] = "@"
        elif ct[i - 1] == "@":
            out[i] = ct[i]
    return out


if __name__ == "__main__":
    doubles = sum(ct[i] == ct[i - 1] for i in range(1, len(ct)))
    print("letters:", len(ct), " doubled cipher letters:", doubles, f"({doubles / len(ct):.1%})")
    print("a double means plaintext number 25, so that letter is very common: try E, A, T, S\n")

    rnd = random.Random(1)
    results = {}
    for letter in "EATS":
        s, inv = search(letter, rnd)
        order = "".join(A25[inv[k % 25]] for k in range(1, 26))
        results[letter] = (s, order)
        print(f"number 25 = {letter}:  score {s:8.1f}  {decrypt(ct, {ch: k + 1 for k, ch in enumerate(order)})[:50]}")

    letter, (s, order) = max(results.items(), key=lambda kv: kv[1][0])
    pt = decrypt(ct, {ch: k + 1 for k, ch in enumerate(order)})
    free = "".join(free_letters()).replace("@", letter)

    print(f"\nbest: number 25 = {letter}")
    print("lookup order (numbers 1..25):", order)
    print("\nfree letters :", free[:70])
    print("plaintext    :", pt[:70])
    print("\nfull plaintext:\n" + pt)
    print("\nanswer (first 14 letters):", pt[:14])
