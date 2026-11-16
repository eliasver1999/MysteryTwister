import ast
import glob
import math
import os
import random
from collections import Counter

TABLE = [
    "A 1 AL AN AND AR ARE AS AT ATE",
    "ATI B 2 BE C 3 CA CE CO COM",
    "D 4 DA DE E 5 EA ED EN ENT",
    "ER ERE ERS ES EST F 6 G 7 H",
    "8 HAS HE I 9 IN ING ION IS IT",
    "IVE J 0 K L LA LE M ME N",
    "ND NE NT O OF ON OR OU P Q",
    "R RA RE RED RES RI RO S SE SH",
    "ST STO T TE TED TER TH THE THI THR",
    "TI TO U V VE W WE X Y Z",
]
CELLS = [line.split() for line in TABLE]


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
    return "".join(c for c in " ".join(parts).upper() if "A" <= c <= "Z")


corpus = english_corpus()
counts = Counter(corpus[i:i + 4] for i in range(len(corpus) - 3))
total = sum(counts.values())
FLOOR = math.log10(0.01 / total)
QUAD = {q: math.log10(n / total) for q, n in counts.items()}

ct = "".join(ch for ch in open("files/Ciphertext2.txt").read() if ch.isdigit())
PAIRS = [(int(ct[i]), int(ct[i + 1])) for i in range(0, len(ct), 2)]


def decrypt(row_of, col_of):
    return "".join(CELLS[row_of[r]][col_of[c]] for r, c in PAIRS)


def score(text):
    letters = "".join(ch for ch in text if ch.isalpha())
    digits = len(text) - len(letters)
    return sum(QUAD.get(letters[i:i + 4], FLOOR) for i in range(len(letters) - 3)) - 12 * digits


def climb(row_of, col_of):
    best = score(decrypt(row_of, col_of))
    improved = True
    while improved:
        improved = False
        for perm in (row_of, col_of):
            for a in range(10):
                for b in range(a + 1, 10):
                    perm[a], perm[b] = perm[b], perm[a]
                    s = score(decrypt(row_of, col_of))
                    if s > best:
                        best, improved = s, True
                    else:
                        perm[a], perm[b] = perm[b], perm[a]
    return best


def shake_and_climb(rnd, row_of, col_of, stall_limit=40):
    best = (climb(row_of, col_of), row_of, col_of)
    stall = 0
    while stall < stall_limit:
        rows, cols = best[1][:], best[2][:]
        for _ in range(rnd.randint(1, 3)):
            perm = rnd.choice((rows, cols))
            a, b = rnd.sample(range(10), 2)
            perm[a], perm[b] = perm[b], perm[a]
        s = climb(rows, cols)
        if s > best[0]:
            best, stall = (s, rows, cols), 0
        else:
            stall += 1
    return best


def solve(rnd, starts=6):
    best = None
    for _ in range(starts):
        trial = shake_and_climb(rnd, rnd.sample(range(10), 10), rnd.sample(range(10), 10))
        if best is None or trial[0] > best[0]:
            best = trial
    return best


def key_string(perm):
    digit_at = [""] * 10
    for digit, index in enumerate(perm):
        digit_at[index] = str(digit)
    return "".join(digit_at)


def main():
    print("digits:", len(ct), " symbols:", len(PAIRS))
    first = Counter(r for r, _ in PAIRS)
    second = Counter(c for _, c in PAIRS)
    print("first-digit counts :", dict(sorted(first.items())))
    print("second-digit counts:", dict(sorted(second.items())))

    s, row_of, col_of = solve(random.Random(1))
    plain = decrypt(row_of, col_of)
    rows, cols = key_string(row_of), key_string(col_of)
    print("\nscore:", round(s, 1))
    print("digit key (columns + rows):", cols + rows)
    print("\nplaintext:\n" + plain)
    print("\nanswer (first 24 characters):", plain[:24])


main()
