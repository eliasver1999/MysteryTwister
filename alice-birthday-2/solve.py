import base64, re, sys
from math import gcd


def crt(remainders, moduli):
    total, prod = 0, 1
    for n in moduli:
        prod *= n
    for r, n in zip(remainders, moduli):
        rest = prod // n
        total += r * rest * pow(rest, -1, n)
    return total % prod, prod


def iroot(x, k):
    lo, hi = 0, 1 << (x.bit_length() // k + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** k <= x:
            lo = mid
        else:
            hi = mid - 1
    return lo


def to_text(m):
    return base64.b64decode(bytes.fromhex(format(m, "x"))).decode("utf-8", errors="replace")


if __name__ == "__main__":
    v = {k.lower(): int(x) for k, x in re.findall(r"\b(N\d|e|c\d)\s*=\s*(\d+)", open(sys.argv[1] if len(sys.argv) > 1 else "data.txt").read())}
    N = [v["n1"], v["n2"], v["n3"]]
    C = [v["c1"], v["c2"], v["c3"]]
    e = v["e"]
    print("moduli share a factor:", any(gcd(a, b) > 1 for a, b in [(N[0], N[1]), (N[0], N[2]), (N[1], N[2])]))
    m_cubed, prod = crt(C, N)
    m = iroot(m_cubed, e)
    print("m^3 rebuilt by CRT, exact cube:", m ** e == m_cubed)
    print("checks m^3 mod Ni = ci:", all(pow(m, e, n) == c for n, c in zip(N, C)))
    print("plaintext:", to_text(m).strip())
