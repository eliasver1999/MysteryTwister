from itertools import permutations

ct = open("files/mtc3-esslinger-16-cipher-en.txt", encoding="utf-8").read().strip()
COMMON = ["th", "he", "in", "er", "an", "re", "on", "at", "en", "nd", "ti", "es", "or", "te", "of", "ed", "is", "it", "al", "ar", "st", "to", "nt", "ng", "se", "ha", "as", "ou", "io", "le"]


def encrypt(text, key):
    k = [int(d) - 1 for d in key]
    out = []
    for i in range(0, len(text), len(k)):
        block = text[i:i + len(k)]
        if len(block) < len(k):
            out.append(block)
            continue
        c = [""] * len(k)
        for pos, dest in enumerate(k):
            c[dest] = block[pos]
        out.append("".join(c))
    return "".join(out)


def decrypt(text, key):
    k = [int(d) - 1 for d in key]
    out = []
    for i in range(0, len(text), len(k)):
        block = text[i:i + len(k)]
        if len(block) < len(k):
            out.append(block)
            continue
        out.append("".join(block[k[pos]] for pos in range(len(k))))
    return "".join(out)


def score(text):
    t = text.lower()
    return sum(t.count(bg) for bg in COMMON)


if __name__ == "__main__":
    print("example:", encrypt("messages", "3142"), decrypt("esmsgsae", "3142"))
    print("length", len(ct), "=", len(ct) // 4, "blocks of 4 +", len(ct) % 4, "left over\n")
    ranked = sorted((("".join(p), score(decrypt(ct, "".join(p)))) for p in permutations("1234")), key=lambda x: -x[1])
    for key, s in ranked[:4]:
        print(f"key {key}: {s:4} common pairs  {decrypt(ct, key)[:60]}")
    print(f"... worst key {ranked[-1][0]}: {ranked[-1][1]} common pairs")
    best = ranked[0][0]
    print("\nfull plaintext:\n" + decrypt(ct, best))
