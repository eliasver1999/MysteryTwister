from collections import Counter

MORSE = {'.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E', '..-.': 'F', '--.': 'G', '....': 'H',
         '..': 'I', '.---': 'J', '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O', '.--.': 'P',
         '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T', '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X',
         '-.--': 'Y', '--..': 'Z'}

groups = open("ciphertext.txt").read().split()

as_morse = "".join(MORSE[g] for g in groups)
n = len(as_morse)
ic = sum(v * (v - 1) for v in Counter(as_morse).values()) / (n * (n - 1))
print("Morse reading :", as_morse[:60], "...")
print(f"IC {ic:.4f}, letters never used: {''.join(c for c in MORSE.values() if c not in as_morse)}")

bits = "".join(groups).replace(".", "0").replace("-", "1")
print("dots+dashes   :", len(bits), "=", len(bits) // 5, "x 5")

plain = "".join("ABCDEFGHIJKLMNOPQRSTUVWXYZ"[int(bits[i:i + 5], 2)] for i in range(0, len(bits), 5))
print("Bacon reading :", plain)
