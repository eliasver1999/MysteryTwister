import io, contextlib
import nbformat as nbf

cells = []
md = lambda s: cells.append(nbf.v4.new_markdown_cell(s.strip()))
code = lambda s: cells.append(nbf.v4.new_code_cell(s.strip()))

md("""
# A Disguised Code — Morse on the outside, Bacon underneath

The text looks like Morse code. The statistics show the Morse letter boundaries are fake, and the dots and
dashes are really Bacon's 5-symbol code.
""")

md("## Step 1 — Read it as Morse")
code(r'''
from collections import Counter

MORSE = {'.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E', '..-.': 'F', '--.': 'G', '....': 'H',
         '..': 'I', '.---': 'J', '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O', '.--.': 'P',
         '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T', '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X',
         '-.--': 'Y', '--..': 'Z'}

groups = open("ciphertext.txt").read().split()
as_morse = "".join(MORSE[g] for g in groups)
print(len(as_morse), "letters")
print(as_morse)
''')

md("""
## Step 2 — Measure the letters

The index of coincidence (IC) is the chance that two random letters of the text are the same.
English gives about 0.066, random letters about 0.038.
""")
code(r'''
n = len(as_morse)
counts = Counter(as_morse)
ic = sum(v * (v - 1) for v in counts.values()) / (n * (n - 1))
print(f"IC = {ic:.4f}")
print("letter counts:", counts.most_common())
''')

md("""
## Step 3 — What doesn't fit a substitution

An English-like IC suggests a simple substitution, but:
""")
code(r'''
doubles = [as_morse[i:i + 2] for i in range(n - 1) if as_morse[i] == as_morse[i + 1]]
print("doubled letters:", doubles)
print("letters never used:", "".join(c for c in sorted(MORSE.values()) if c not in counts))
print("Morse group lengths:", dict(Counter(len(g) for g in groups)))
''')

md("""
- No doubled letters in 209 letters, where English normally has several (LL, EE, SS).
- E, T, A, N, M, K, W never appear: exactly the short Morse codes, and E and T are the most common English letters.
- Almost every group is 4 symbols long.

So the spaces between the Morse letters were put there as camouflage.
""")

md("## Step 4 — Count the raw dots and dashes")
code(r'''
bits = "".join(groups).replace(".", "0").replace("-", "1")
print(len(bits), "symbols =", len(bits) // 5, "x 5, leftover", len(bits) % 5)
''')

md("""
780 = 5 × 156 exactly. A code that writes each letter as 5 symbols of two kinds is **Bacon's cipher**:
the letter's number 0–25 written in binary.
""")

md("## Step 5 — Decode as Bacon (dot = 0, dash = 1)")
code(r'''
plain = "".join("ABCDEFGHIJKLMNOPQRSTUVWXYZ"[int(bits[i:i + 5], 2)] for i in range(0, len(bits), 5))
print(plain)
''')

md("""
## Answer

THE JATRAVARTIDS ARE SMALL BLUE CREATURES WITH MORE THAN FIFTY ARMS EACH, WHO ARE THEREFORE UNIQUE IN BEING
THE ONLY RACE IN HISTORY TO HAVE INVENTED THE AEROSOL DEODORANT BEFORE THE WHEEL.

"Who or what is so unique here?" → **JATRAVARTIDS**
""")


def make(path, with_outputs):
    nb = nbf.v4.new_notebook()
    nb["metadata"]["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    nb["cells"] = [nbf.from_dict(nbf.v4.new_code_cell(c.source)) if c.cell_type == "code"
                   else nbf.v4.new_markdown_cell(c.source) for c in cells]
    if with_outputs:
        g, n = {}, 0
        for c in nb["cells"]:
            if c.cell_type != "code":
                continue
            n += 1
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                exec(c.source, g)
            c.execution_count = n
            c.outputs = [nbf.v4.new_output("stream", name="stdout", text=buf.getvalue())]
    nbf.write(nb, path)
    print("wrote", path)


make("disguised_code.ipynb", with_outputs=False)
make("disguised_code_solved.ipynb", with_outputs=True)
