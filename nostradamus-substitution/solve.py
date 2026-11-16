import ast
import glob
import math
import os
import random
from collections import Counter

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ENGLISH_ORDER = "ETAOINSRHLDCUMFPGWYBVKXJQZ"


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
    return "".join(c for c in " ".join(parts).upper() if c in ALPHA)


def quadgram_table(corpus):
    counts = Counter(corpus[i:i + 4] for i in range(len(corpus) - 3))
    total = sum(counts.values())
    floor = math.log10(0.01 / total)
    table = [floor] * 26 ** 4
    for q, n in counts.items():
        a, b, c, d = (ord(ch) - 65 for ch in q)
        table[((a * 26 + b) * 26 + c) * 26 + d] = math.log10(n / total)
    return table


def two_way_table(table):
    both = table[:]
    for a in range(26):
        for b in range(26):
            for c in range(26):
                for d in range(26):
                    i = ((a * 26 + b) * 26 + c) * 26 + d
                    j = ((d * 26 + c) * 26 + b) * 26 + a
                    both[i] = max(table[i], table[j])
    return both


def index_of_coincidence(text):
    n = len(text)
    return sum(k * (k - 1) for k in Counter(text).values()) / (n * (n - 1))


def decrypt(ct, key):
    return [key[c] for c in ct]


def score(p, table):
    return sum(table[((p[i] * 26 + p[i + 1]) * 26 + p[i + 2]) * 26 + p[i + 3]] for i in range(len(p) - 3))


def frequency_key(ct):
    ranked = [ord(c) - 65 for c, _ in Counter(chr(65 + x) for x in ct).most_common()]
    ranked += [x for x in range(26) if x not in ranked]
    key = [0] * 26
    for cipher_letter, plain_letter in zip(ranked, ENGLISH_ORDER):
        key[cipher_letter] = ord(plain_letter) - 65
    return key


def climb(ct, key, table):
    best = score(decrypt(ct, key), table)
    improved = True
    while improved:
        improved = False
        for a in range(26):
            for b in range(a + 1, 26):
                key[a], key[b] = key[b], key[a]
                s = score(decrypt(ct, key), table)
                if s > best:
                    best, improved = s, True
                else:
                    key[a], key[b] = key[b], key[a]
    return best, key


def perturb_and_climb(ct, start, table, stall_limit=30):
    best = climb(ct, start, table)
    stall = 0
    while stall < stall_limit:
        key = best[1][:]
        for _ in range(random.randint(2, 4)):
            a, b = random.sample(range(26), 2)
            key[a], key[b] = key[b], key[a]
        trial = climb(ct, key, table)
        if trial[0] > best[0]:
            best, stall = trial, 0
        else:
            stall += 1
    return best


def solve(ct, table, starts=6):
    best = perturb_and_climb(ct, frequency_key(ct), table)
    for _ in range(starts - 1):
        key = list(range(26))
        random.shuffle(key)
        trial = perturb_and_climb(ct, key, table)
        if trial[0] > best[0]:
            best = trial
    return best


def main():
    text = "".join(c for c in open("ciphertext.txt").read() if c in ALPHA)
    ct = [ord(c) - 65 for c in text]
    print("letters             :", len(text))
    print("index of coincidence:", round(index_of_coincidence(text), 4), "(English 0.0667, random 0.0385)")

    table = two_way_table(quadgram_table(english_corpus()))
    print("frequency guess     :", "".join(chr(65 + x) for x in decrypt(ct, frequency_key(ct)))[:80])

    random.seed(1)
    best, key = solve(ct, table, starts=3)
    print("W occurs", text.count("W"), "time(s) and decrypts to", chr(65 + key[22]), "-> context HOMOSE?UALITY says X")
    x = key.index(23)
    key[22], key[x] = 23, key[22]
    plain = "".join(chr(65 + x) for x in decrypt(ct, key))
    print("score               :", round(best, 1))
    print("cipher alphabet     :", ALPHA)
    print("plain  alphabet     :", "".join(chr(65 + key[i]) for i in range(26)))
    print("\nplaintext:\n" + plain)
    print("\nwith every second word turned back round:\n" + readable(plain))


def readable(plain):
    words = ("DESPITE ESEHT ACCOMPLISHMENTS EH WAS REVEN FULLY DEZINGOCER IN SIH HOME YRTNUOC DURING SIH LIFETIME EUD TO SIH "
             "HOMOSEXUALITY HCIHW WAS NEHT A EMIRC IN EHT UK EREH HE DESIVED A REBMUN OF SEUQINHCET FOR GNIDEEPS THE "
             "GNIKAERB OF NAMREG CIPHERS GNIDULCNI IMPROVEMENTS OT THE RAWERP POLISH EBMOB METHOD NA ELECTROMECHANICAL "
             "ENIHCAM THAT DLUOC FIND SGNITTES FOR EHT ENIGMA ENIHCAM AN TSEUQNI DETERMINED SIH DEATH SA SUICIDE TUB IT "
             "SAH BEEN DETON THAT EHT KNOWN ECNEDIVE IS OSLA CONSISTENT HTIW ACCIDENTAL GNINOSIOP THE SYENOTS WERE A "
             "PROTESTANT HSIRIOLGA GENTRY YLIMAF FROM HTOB COUNTY YRARPPIT AND YTNUOC LONGFORD ELIHW ETHEL FLESREH HAD "
             "TNEPS MUCH FO HER DOOHDLIHC IN YTNUOC CLARE").split()
    if "".join(words) != plain:
        return "(word split does not match this decryption)"
    return " ".join(w if i % 2 == 0 else w[::-1] for i, w in enumerate(words))


main()
