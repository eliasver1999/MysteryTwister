AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def alphabet(keyword):
    seen = []
    for ch in keyword.upper():
        if ch not in seen:
            seen.append(ch)
    return seen + [c for c in AZ if c not in seen]


def run(text, kw1, kw2, sign):
    a = alphabet(kw2)
    kw1 = kw1.upper()
    out = []
    for i, ch in enumerate(text):
        shift = AZ.index(kw1[i % len(kw1)]) + 1 + AZ.index(a[0]) + 1
        here = a.index(ch)
        there = (here + sign * shift) % 26
        other = a[there]
        a[here], a[there] = other, ch
        out.append(other)
    return "".join(out)


def encrypt(pt, kw1, kw2):
    return run(pt, kw1, kw2, +1)


def decrypt(ct, kw1, kw2):
    return run(ct, kw1, kw2, -1)


if __name__ == "__main__":
    ct = encrypt("MEETMEATTHEGREENMANATTHREE", "FEDORA", "JUPITER")
    print(ct, ct == "RSBIENXONGQYTMWQVWXWIOKXKU")
    print(decrypt(ct, "FEDORA", "JUPITER"))
