TABLE = [
    "A 1 AL AN AND AR ARE AS AT ATE",
    "ATI B 2 BE C 3 CA CE CO COM",
    "D 4 DA DE E 5 EA ED EN ENT",
    "ER ERE ERS ES EST F 6 G 7 H",
    "8 HAS HE I 9 IN ING ION IS IT",
    "IVE J 0 K L LA LE M ME N",
    "ND NE NT O OF ON OR OU P Q",
    "R RA RE RED RES RI RO S SE SH",
    "ST STO T TE TED TER TH THE THI THR",
    "TI TO U V VE W WE X Y Z",
]

ROW_KEY = "1234567890"
COL_KEY = "1234567890"

cell = {}
for r, line in enumerate(TABLE):
    for c, item in enumerate(line.split()):
        cell[ROW_KEY[r] + COL_KEY[c]] = item

ct = "".join(ch for ch in open("files/Ciphertext1.txt").read() if ch.isdigit())
pairs = [ct[i:i + 2] for i in range(0, len(ct), 2)]
pieces = [cell[p] for p in pairs]
plain = "".join(pieces)

print("digits:", len(ct), " symbols:", len(pairs))
print("\n" + " ".join(f"{p}={s}" for p, s in zip(pairs[:16], pieces[:16])), "...")
print("\nplaintext:\n" + plain)
print("\nanswer (first 29 characters):", plain[:29])
