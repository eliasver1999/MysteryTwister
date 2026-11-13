import hashlib, re
from math import isqrt

v = {k: int(x) for k, x in re.findall(r"(e_\d|N_\d)\s*=\s*(\d+)", open("files/RSA_pairs.txt").read())}


def convergents(a, b):
    h0, h1, k0, k1 = 0, 1, 1, 0
    while b:
        q, (a, b) = a // b, (b, a % b)
        h0, h1 = h1, q * h1 + h0
        k0, k1 = k1, q * k1 + k0
        yield h1, k1


def wiener(N, e):
    for step, (k, d) in enumerate(convergents(e, N), 1):
        if k == 0 or (e * d - 1) % k:
            continue
        phi = (e * d - 1) // k
        s = N - phi + 1
        disc = s * s - 4 * N
        if disc >= 0 and isqrt(disc) ** 2 == disc:
            p = (s + isqrt(disc)) // 2
            q = N // p
            assert p * q == N
            return d, p, q, k, step
    return None


d = {}
for i in (1, 2, 3):
    N, e = v[f"N_{i}"], v[f"e_{i}"]
    found = wiener(N, e)
    if not found:
        print(f"key {i}: Wiener's attack failed")
        continue
    di, p, q, k, step = found
    d[i] = di
    m = 0x5EC12E7
    print(f"key {i}: d has {di.bit_length()} bits (found at convergent {step}), "
          f"p*q == N: {p * q == N}, e*d = 1 mod phi: {e * di % ((p - 1) * (q - 1)) == 1}, "
          f"sign/verify works: {pow(pow(m, di, N), e, N) == m}")

if len(d) == 3:
    z = pow(d[1], d[2], v["N_2"])
    r = pow(z, d[3], v["N_3"])
    digits = str(r)
    print("check example hash:", hashlib.sha256(b"12345").hexdigest())
    print("r has", len(digits), "digits")
    print("solution:", hashlib.sha256(digits.encode("ascii")).hexdigest())
