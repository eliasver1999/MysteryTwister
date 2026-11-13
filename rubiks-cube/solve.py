import ast
import re
from itertools import product

src = open("files/cube/challenge.py", encoding="utf-8").read()
plain = ast.literal_eval(re.search(r"^plain = (b.*)$", src, re.M).group(1))
cipher = ast.literal_eval(re.search(r"^cipher = (b.*)$", src, re.M).group(1))
plain = plain + bytes([108 - len(plain)] * (108 - len(plain)))

U, D, F, B, L, R = 0, 9, 18, 27, 36, 45


def face_cw(s, f):
    o = s[:]
    for dst, src_ in zip(range(9), [6, 3, 0, 7, 4, 1, 8, 5, 2]):
        o[f + dst] = s[f + src_]
    return o


def cycle(s, groups):
    """groups: list of 4 index-triples; content moves group[k+1] -> group[k], last <- first."""
    o = s[:]
    for k in range(4):
        dst, src_ = groups[k], groups[(k + 1) % 4]
        for a, b in zip(dst, src_):
            o[a] = s[b]
    return o


def turn(s, face):
    if face == "U":
        s = face_cw(s, U)
        return cycle(s, [[F + 0, F + 1, F + 2], [R + 0, R + 1, R + 2], [B + 0, B + 1, B + 2], [L + 0, L + 1, L + 2]])
    if face == "D":
        s = face_cw(s, D)
        return cycle(s, [[F + 6, F + 7, F + 8], [L + 6, L + 7, L + 8], [B + 6, B + 7, B + 8], [R + 6, R + 7, R + 8]])
    if face == "F":
        s = face_cw(s, F)
        return cycle(s, [[U + 6, U + 7, U + 8], [L + 8, L + 5, L + 2], [D + 2, D + 1, D + 0], [R + 0, R + 3, R + 6]])
    if face == "B":
        s = face_cw(s, B)
        return cycle(s, [[U + 0, U + 1, U + 2], [R + 2, R + 5, R + 8], [D + 8, D + 7, D + 6], [L + 6, L + 3, L + 0]])
    if face == "L":
        s = face_cw(s, L)
        return cycle(s, [[U + 0, U + 3, U + 6], [B + 8, B + 5, B + 2], [D + 0, D + 3, D + 6], [F + 0, F + 3, F + 6]])
    if face == "R":
        s = face_cw(s, R)
        return cycle(s, [[U + 2, U + 5, U + 8], [F + 2, F + 5, F + 8], [D + 2, D + 5, D + 8], [B + 6, B + 3, B + 0]])


MOVES = [f + str(r) for f in "UDFBLRR" for r in (1, 2, 3)]


def round_func(key, data):
    s = list(data)
    for b in key:
        m = MOVES[b % len(MOVES)]
        for _ in range(int(m[1])):
            s = turn(s, m[0])
    return [x ^ key[i % 16] for i, x in enumerate(s)]


def xor(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def encrypt_block(key, block, rounds=2):
    keys = [bytes(key)]
    for _ in range(rounds - 1):
        keys.append(keys[-1][-1:] + keys[-1][:-1])
    l, r = block[:54], block[54:]
    for k in keys:
        l, r = r, xor(l, bytes(round_func(k, r)))
    return r + l


if __name__ == "__main__":
    print("plaintext", len(plain), "bytes, ciphertext", len(cipher), "bytes")
    L0, R0 = plain[:54], plain[54:108]
    R2, R1 = cipher[:54], cipher[54:108]
    pairs = [(0, R0, xor(L0, R1)), (1, R1, xor(R0, R2))]

    key = [None] * 16
    for shift, inp, out in pairs:
        for c in (4, 13, 22, 31, 40, 49):
            j = (c % 16 - shift) % 16
            k = inp[c] ^ out[c]
            assert key[j] in (None, k)
            key[j] = k
    print("from the 12 cube centres:", "".join("??" if b is None else f"{b:02x}" for b in key))

    missing = [j for j in range(16) if key[j] is None]
    cands = {}
    for j in missing:
        cands[j] = [v for v in range(256) if all(
            out[i] ^ v in set(inp) for shift, inp, out in pairs for i in range(54) if (i - shift) % 16 == j)]
        print(f"byte {j:2}: {len(cands[j])} candidate values")

    found = []
    for combo in product(*(cands[j] for j in missing)):
        k = list(key)
        for j, v in zip(missing, combo):
            k[j] = v
        if encrypt_block(k, plain[:108]) == cipher[:108]:
            found.append(bytes(k).hex())
    print("full keys reproducing the ciphertext:", found)

