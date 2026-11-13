from collections import Counter
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"

def table(keyword):
    row1 = []
    for ch in keyword:
        if ch not in row1:
            row1.append(ch)
    rest = [c for c in A25 if c not in row1]
    w = len(row1)
    grid = [row1] + [rest[i:i + w] for i in range(0, len(rest), w)]
    order = [r[c] for c in range(w) for r in grid if c < len(r)]
    return {ch: i + 1 for i, ch in enumerate(order)}

def m(x):
    x %= 25
    return 25 if x == 0 else x

def encrypt(pt, num):
    let = {v: k for k, v in num.items()}
    p = [num[c] for c in pt]
    c = [m(25 - p[0]), m(p[1] + p[0])]
    for i in range(2, len(p)):
        c.append(m(p[i] + c[i - 1]))
    return "".join(let[v] for v in c)

def decrypt(ct, num):
    let = {v: k for k, v in num.items()}
    x = [num[ch] for ch in ct]
    p = [m(25 - x[0]), 0]
    p[1] = m(x[1] - p[0])
    for i in range(2, len(x)):
        p.append(m(x[i] - x[i - 1]))
    return "".join(let[v] for v in p)


if __name__ == "__main__":
    t = table("SECRETKEY")
    print("example:", encrypt("HELLOVVORLD", t), "(expect USVNCTQOLFI)", decrypt("USVNCTQOLFI", t))

