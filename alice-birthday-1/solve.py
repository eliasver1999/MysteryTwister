import base64, re, sys
from math import gcd


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def power(c, k, n):
    return pow(c, k, n) if k >= 0 else pow(pow(c, -1, n), -k, n)


def common_modulus(n, e1, e2, c1, c2):
    g, a, b = egcd(e1, e2)
    assert a * e1 + b * e2 == g
    m = power(c1, a, n) * power(c2, b, n) % n
    return m, g, a, b


def to_text(m):
    raw = bytes.fromhex(format(m, "x"))
    return base64.b64decode(raw).decode("utf-8", errors="replace")


def from_text(text):
    return int(base64.b64encode(text.encode()).hex(), 16)


if __name__ == "__main__":
    assert from_text("Beispieltext") == 108235181207639582495826983402300008496
    data = open(sys.argv[1] if len(sys.argv) > 1 else "data.txt").read()
    v = {k.lower(): int(x) for k, x in re.findall(r"\b(N|e1|e2|c1|c2)\s*[=:]\s*(\d+)", data, re.I)}
    m, g, a, b = common_modulus(v["n"], v["e1"], v["e2"], v["c1"], v["c2"])
    print(f"gcd(e1, e2) = {g}")
    print(f"{a} * e1 + {b} * e2 = {g}")
    print(f"m = {m}")
    print("plaintext:", to_text(m))
