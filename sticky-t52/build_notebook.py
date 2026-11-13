"""Builds sticky_t52.ipynb from the cells below. Run once: python build_notebook.py"""
import nbformat as nbf

cells = []
md = lambda s: cells.append(nbf.v4.new_markdown_cell(s.strip()))
code = lambda s: cells.append(nbf.v4.new_code_cell(s.strip()))

md("""
# Sticky T52A — solving one bit stream at a time

The permutation relays are stuck, so every ciphertext bit column is **one plaintext bit XORed with one wheel**.
We find each column's wheel and start position on its own (no brute force over full keys), then put the five
bits back in order.
""")

md("## Step 1 — Load the files")
code(r'''
import json, itertools
from collections import Counter

SYM = "/E4A9SIU3DRJNFCKTZLWHYPQOBG+MXV8"   # index = b1 + 2*b2 + 4*b3 + 8*b4 + 16*b5

WHEELS = json.load(open("wheels.json"))
TV     = json.load(open("testvector.json"))
CT     = "".join(c for c in open("ciphertext.txt").read() if c in SYM)

print("ciphertext length:", len(CT))                     # expect 1817
print({k: len(v) for k, v in WHEELS.items()})            # A=73 ... K=47
''')

md("## Step 2 — The damaged machine, checked against the test vector")
code(r'''
def wheel_bit(name, start, t):
    """Pin of wheel `name` at step t, when it started at position `start` (1-based)."""
    pins = WHEELS[name]
    return int(pins[(start - 1 + t) % len(pins)])

def encrypt(text, xor_wheels, starts, perm):
    out = []
    for t, ch in enumerate(text):
        v = SYM.index(ch)
        bits_in = [(v >> i) & 1 for i in range(5)]                         # input lines 1..5
        x = [bits_in[i] ^ wheel_bit(xor_wheels[i], starts[i], t) for i in range(5)]
        bits_out = [0] * 5
        for i in range(5):
            bits_out[perm[i] - 1] = x[i]                                  # input line i+1 -> output line perm[i]
        out.append(SYM[sum(b << i for i, b in enumerate(bits_out))])
    return "".join(out)

def decrypt(text, xor_wheels, starts, perm):
    out = []
    for t, ch in enumerate(text):
        v = SYM.index(ch)
        bits_out = [(v >> i) & 1 for i in range(5)]
        bits_in = [bits_out[perm[i] - 1] ^ wheel_bit(xor_wheels[i], starts[i], t) for i in range(5)]
        out.append(SYM[sum(b << i for i, b in enumerate(bits_in))])
    return "".join(out)

ct_tv = encrypt(TV["plaintext"], TV["xor_wheels"], TV["start_positions"], TV["permutation"])
print(ct_tv)
print("encrypt matches test vector:", ct_tv == TV["ciphertext"])
print("decrypt round-trips:        ", decrypt(ct_tv, TV["xor_wheels"], TV["start_positions"], TV["permutation"]) == TV["plaintext"])
''')

md("""
## Step 3 — What English looks like, bit by bit

The hint: Baudot English bits are **not** 50/50. We encode a short English sample and measure how often each bit is 1.
""")
code(r'''
SAMPLE = ("THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG AND THEN IT RAN INTO THE WOODS WHERE "
          "IT WAS QUIET AND THE TREES WERE TALL. IN THE EVENING THE PEOPLE OF THE TOWN WOULD "
          "WALK ALONG THE RIVER AND TALK ABOUT THE WEATHER, THE HARVEST AND THE NEWS OF THE DAY.")
LETTERS = {c: c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"}
LETTERS[" "] = "9"
sample_syms = "".join(LETTERS.get(c, "9") for c in SAMPLE)

english_ones = [sum((SYM.index(c) >> i) & 1 for c in sample_syms) / len(sample_syms) for i in range(5)]
for i, f in enumerate(english_ones):
    print(f"b{i+1}: {f:.2f} ones")
''')

md("""
## Step 4 — Find the wheel for each ciphertext column separately

For each column: XOR it with every wheel at every start position and count the ones.
A wrong guess gives ~50 % (noise). The right one gives back a biased English bit.
The score is the distance from 50 %, in standard deviations.
""")
code(r'''
N = len(CT)
cols = [[(SYM.index(c) >> j) & 1 for c in CT] for j in range(5)]   # output lines 1..5
sigma = (N * 0.25) ** 0.5

ranking = []
for j in range(5):
    scores = []
    for name, pins in WHEELS.items():
        L = len(pins)
        for s in range(1, L + 1):
            ones = sum(cols[j][t] ^ int(pins[(s - 1 + t) % L]) for t in range(N))
            scores.append((abs(ones - N / 2) / sigma, ones / N, name, s))
    scores.sort(reverse=True)
    ranking.append(scores)
    print(f"output line {j+1}: " + " | ".join(f"{n}@{s}  z={z:5.1f}  ones={f:.2f}" for z, f, n, s in scores[:3]))

strong = [j for j in range(5) if ranking[j][0][0] >= 8]   # clear peaks, far above noise
weak   = [j for j in range(5) if j not in strong]
best   = {j: ranking[j][0] for j in strong}
print("\nconfident columns:", [j + 1 for j in strong], "->", [best[j][2] for j in strong])
print("no clear peak    :", [j + 1 for j in weak], "(that plaintext bit is ~50/50 in English, see step 3)")
''')

md("""
## Step 5 — The weak column, and the order of the five bits

One plaintext bit (b3) is ~50/50 in English, so its column shows no bias on its own. But once the other four
bits are known, b3 is very predictable: e.g. if the other four bits are 0, the symbol is almost surely space
(`00100`), not NUL. So for the weak column we try every **unused** wheel and start position, and for each one
all 120 bit orders, and keep what reads most like English (scored on the first 400 symbols to keep it fast).
""")
code(r'''
COMMON = Counter({"9": 18, "E": 12, "T": 9, "A": 8, "O": 7.5, "I": 7, "N": 7, "S": 6.3,
                  "H": 6, "R": 6, "D": 4.2, "L": 4, "U": 2.8, "C": 2.8, "M": 2.4, "4": 1, "3": 1})

def english_score(syms):
    c = Counter(syms)
    return sum(c[k] * w for k, w in COMMON.items()) + 40 * sum(syms.count(w) for w in ("9THE9", "9AND9", "9OF9", "9TO9"))

def strip(j, name, s, n=N):
    return [cols[j][t] ^ wheel_bit(name, s, t) for t in range(n)]

def assemble(streams, order, n):
    # order[i] = which output line (0-based) holds plaintext bit b(i+1)
    return "".join(SYM[sum(streams[order[i]][t] << i for i in range(5))] for t in range(n))

PREFIX = 400
used = {best[j][2] for j in strong}
base = {j: strip(j, best[j][2], best[j][3], PREFIX) for j in strong}

top = []
for j in weak:                                     # normally exactly one column
    for name in WHEELS:
        if name in used:
            continue
        for s in range(1, len(WHEELS[name]) + 1):
            streams = dict(base); streams[j] = strip(j, name, s, PREFIX)
            for o in itertools.permutations(range(5)):
                top.append((english_score(assemble(streams, o, PREFIX)), j, name, s, o))
top.sort(reverse=True)
for sc, j, name, s, o in top[:3]:
    streams = dict(base); streams[j] = strip(j, name, s, PREFIX)
    print(f"{sc:7.0f}  line {j+1}: {name}@{s}  order {o}  {assemble(streams, o, 60)}")

_, j, name, s, order = top[0]
best[j] = (None, None, name, s)
''')

md("## Step 6 — The recovered key, and proof it is right")
code(r'''
key_wheels = [best[order[i]][2] for i in range(5)]   # wheel on input line i+1
key_starts = [best[order[i]][3] for i in range(5)]
key_perm   = [order[i] + 1 for i in range(5)]        # input line i+1 -> output line

print("xor_wheels:     ", key_wheels)
print("start_positions:", key_starts)
print("permutation:    ", key_perm)
print("all five wheels different:", len(set(key_wheels)) == 5)

PT = decrypt(CT, key_wheels, key_starts, key_perm)
print("re-encrypts to the ciphertext:", encrypt(PT, key_wheels, key_starts, key_perm) == CT)
''')

md("## Step 7 — Readable text (letters / figures)")
code(r'''
LTRS = {s: s for s in "EASIUDRJNFCKTZLWHYPQOBGMXV"}
LTRS.update({"/": "", "9": " ", "4": "", "3": "\n"})
FIGS = dict(LTRS)
FIGS.update({"T": "5", "E": "3", "Z": "+", "L": ")", "A": "-", "W": "2", "S": "'", "H": "£",
             "Y": "6", "I": "8", "P": "0", "U": "7", "Q": "1", "D": "[ENQ]", "O": "9", "R": "4",
             "B": "?", "J": "[BELL]", "G": "&", "N": ",", "M": ".", "F": "!", "X": "/", "C": ":",
             "K": "(", "V": ";"})

def to_text(syms):
    out, figs = [], False
    for s in syms:
        if s == "+": figs = True;  continue
        if s == "8": figs = False; continue
        out.append((FIGS if figs else LTRS)[s])
    return "".join(out)

print(to_text(TV["plaintext"]))   # sanity check on the test vector
print("-" * 60)
print(to_text(PT))
''')

md("""
## Step 8 — The number

It sits between three figure shifts and three letter shifts: `+++XXXXXX888`.
""")
code(r'''
i = PT.find("+++")
print("raw symbols:", PT[i:i+12])
print("number:     ", to_text(PT[i:i+12]))
''')

nb = nbf.v4.new_notebook()
nb["cells"] = cells
nb["metadata"]["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, "sticky_t52.ipynb")
print("wrote sticky_t52.ipynb")
