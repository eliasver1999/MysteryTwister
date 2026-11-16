import re

text = open("files/assembly-point-part-1-log.txt").read()
bits = [int(b) for b in "".join(re.findall(r"[01]{8}", text.split("output_bits =")[1]))]
FIRST, LAST, MASK, N = 41, 88, 0x8D, 8


def step(state):
    out = state & 1
    fb = bin(state & MASK).count("1") & 1
    return (state >> 1) | (fb << (N - 1)), out


def step_back(state):
    upper = (state << 1) & 0xFF
    fb = state >> (N - 1)
    b0 = fb ^ (bin(upper & MASK & 0xFE).count("1") & 1)
    return upper | b0


def outputs(state, n):
    out = []
    for _ in range(n):
        state, o = step(state)
        out.append(o)
    return out


state41 = sum(b << k for k, b in enumerate(bits[:N]))
print("captured bits     :", len(bits), f"(clocks {FIRST}..{LAST})")
print("state before 41   :", format(state41, "08b"), "(bit 0 = output of clock 41, bit 7 = output of clock 48)")

s = state41
for _ in range(FIRST - 1):
    s = step_back(s)
s8 = s
print("s_8 (40 steps back):", format(s8, "08b"), f"= 0x{s8:02X}")

check = outputs(s8, LAST)[FIRST - 1:]
print("regenerates all", len(bits), "captured bits:", check == bits)

period, t = 1, step(s8)[0]
while t != s8:
    t, period = step(t)[0], period + 1
print("period p          :", period, "(maximum for 8 bits is 255)")

z = outputs(s8, period)
z32 = int("".join(map(str, z[:32])), 2)
print("z_32              :", "".join(map(str, z[:32])), f"= 0x{z32:08X}")
print("full period       :", "".join(map(str, z)))
print("\nanswer:", f"{s8:02X}{period:02X}{z32:08X}")
