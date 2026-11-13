import math, os, re, sys
from itertools import permutations

ct = open("files/mtc3-esslinger-17-cipher-en.txt", encoding="utf-8").read().strip()
W = 7

corpus = re.sub(r"[^a-z]", "", open(os.path.join(sys.base_prefix, "Lib", "pydoc_data", "topics.py"), encoding="utf-8").read().lower())
pairs = {}
for a, b in zip(corpus, corpus[1:]):
    pairs[a + b] = pairs.get(a + b, 0) + 1
total = sum(pairs.values())


def logp(a, b):
    return math.log10(pairs.get((a + b).lower(), 0.5) / total)


blocks = [ct[i:i + W] for i in range(0, len(ct), W)]
S = [[sum(logp(b[i], b[j]) for b in blocks) if i != j else None for j in range(W)] for i in range(W)]

print("best right-hand neighbour of each ciphertext column:")
for i in range(W):
    j = max((j for j in range(W) if j != i), key=lambda j: S[i][j])
    print(f"  column {i + 1} -> column {j + 1}  ({S[i][j]:.0f})")

order = max(permutations(range(W)), key=lambda o: sum(S[o[k]][o[k + 1]] for k in range(W - 1)))
key = [0] * W
for plain_pos, cipher_col in enumerate(order):
    key[plain_pos] = cipher_col + 1
key = "".join(map(str, key))


def encrypt(text, key):
    k = [int(d) - 1 for d in key]
    out = []
    for i in range(0, len(text), len(k)):
        block = text[i:i + len(k)]
        c = [""] * len(k)
        for pos, dest in enumerate(k):
            c[dest] = block[pos]
        out.append("".join(c))
    return "".join(out)


def decrypt(text, key):
    k = [int(d) - 1 for d in key]
    return "".join("".join(text[i + k[p]] for p in range(len(k))) for i in range(0, len(text), len(k)))


print("\nexample check:", encrypt("postalcustomer", "7531426"), decrypt("tlsaocpoetmsru", "7531426"))
print("best column order:", [c + 1 for c in order], "-> key", key)
pt = decrypt(ct, key)
print("re-encrypts to ciphertext:", encrypt(pt, key) == ct)
print("\nplaintext:\n" + pt)
