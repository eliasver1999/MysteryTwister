from itertools import product

AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
T1 = dict(zip(AZ, "FZBVKJXAYMEPLSDHGORGNQCUTW"))
T2 = dict(zip(AZ, "GOXBFWTHQJLAPZGDESVYCRKUHN"))

ANAGRAMS = [("TERRA IFF IN", "RAFFINIERT"), ("DE TERRORS TIGHT", "IST DER HERRGOTT"),
            ("SABBATH FORE", "ABER BOSHAFT"), ("CHRIST NITE", "IST ER NICHT"), ("SEE SIGN", "GENESIS")]

for scrambled, word in ANAGRAMS:
    same = sorted(scrambled.replace(" ", "")) == sorted(word.replace(" ", ""))
    print(f"{scrambled:18} -> {word:18} same letters: {same}")


def atbash(c):
    return AZ[25 - AZ.index(c)]


def decrypt(ct):
    choices = []
    for i, c in enumerate(ct):
        table = T1 if i % 2 == 0 else T2
        choices.append([atbash(p) for p in AZ if table[p] == c])
    return ["".join(x)[::-1] for x in product(*choices)]


for line in ("YAOVQO", "AAXPWHLRXPWWM"):
    print(line, "->", decrypt(line))
