import re

ct = open("files/mtc3-esslinger-15-cipher-en.txt", encoding="utf-8").read().strip()


def decrypt(text, key):
    k = [int(d) - 1 for d in key]
    out = []
    for i in range(0, len(text), len(k)):
        block = text[i:i + len(k)]
        if len(block) < len(k):
            out.append(block)
            continue
        plain = [""] * len(k)
        for pos, src in enumerate(k):
            plain[src] = block[pos]
        out.append("".join(plain))
    return "".join(out)


print("length", len(ct), "\n")
for key in ("12", "21"):
    print(f"key {key}: {decrypt(ct, key)[:80]}")

pt = decrypt(ct, "21")
print("\nfull plaintext:\n" + pt)
