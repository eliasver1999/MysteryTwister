import sys
import numpy as np

REGS = [(15, 0x4001), (16, 0xA011), (17, 0x4001)]
CT = np.frombuffer(open("files/assembly-point-encrypted.eps", "rb").read(), dtype=np.uint8)
CRIB = b"%!PS-Adobe-3.1 EPSF-3.0"
BYTES = 3000


def lfsr_bits(state, n, mask, count):
    out = np.empty(count, dtype=np.uint8)
    for t in range(count):
        out[t] = state & 1
        fb = bin(state & mask).count("1") & 1
        state = (state >> 1) | (fb << (n - 1))
    return out


def byte_bits(data, msb_first):
    bits = np.unpackbits(np.asarray(data, dtype=np.uint8))
    return bits if msb_first else bits.reshape(-1, 8)[:, ::-1].ravel()


def known_keystream(msb_first):
    """Keystream bits we know: all bits of the header, plus the top bit of every later byte (text is ASCII)."""
    ks = np.zeros(BYTES * 8, dtype=np.uint8)
    known = np.zeros(BYTES * 8, dtype=bool)
    ct_bits = byte_bits(CT[:BYTES], msb_first)
    pt_head = byte_bits(np.frombuffer(CRIB, dtype=np.uint8), msb_first)
    ks[:len(pt_head)] = ct_bits[:len(pt_head)] ^ pt_head
    known[:len(pt_head)] = True
    top = 0 if msb_first else 7
    for b in range(len(CRIB), BYTES):
        i = b * 8 + top
        ks[i] = ct_bits[i]
        known[i] = True
    return ks, known


def correlate(n, mask, ks, known):
    """Agreement of every possible register state with the known keystream bits, all states at once."""
    states = np.arange(1, 1 << n, dtype=np.uint32)
    agree = np.zeros(len(states), dtype=np.int32)
    taps = [i for i in range(n) if mask >> i & 1]
    for t in range(len(ks)):
        if known[t]:
            agree += ((states & 1) == ks[t])
        fb = np.zeros_like(states)
        for i in taps:
            fb ^= (states >> i) & 1
        states = (states >> 1) | (fb << (n - 1))
    return agree


def keystream(s, count):
    x = [lfsr_bits(st, n, m, count) for st, (n, m) in zip(s, REGS)]
    return ((x[0] & x[1]) | (x[0] & x[2]) | (x[1] & x[2])).astype(np.uint8)


if __name__ == "__main__":
    for msb_first in (True, False):
        ks, known = known_keystream(msb_first)
        total = int(known.sum())
        best = []
        print(f"bit order {'MSB' if msb_first else 'LSB'} first: {total} known keystream bits")
        for n, mask in REGS:
            agree = correlate(n, mask, ks, known)
            order = np.argsort(-agree)[:3]
            cand = [(int(i) + 1, agree[i] / total) for i in order]
            best.append(cand)
            print(f"  {n}-bit register: best states " + ", ".join(f"{s:0{n}b} ({a:.1%})" for s, a in cand))
        s = [c[0][0] for c in best]
        bits = keystream(s, len(CT) * 8)
        ks_bytes = np.packbits(bits if msb_first else bits.reshape(-1, 8)[:, ::-1].ravel())
        pt = (CT ^ ks_bytes[:len(CT)]).tobytes()
        print("  decrypted start:", pt[:40])
        if pt.startswith(b"%!PS"):
            open("assembly-point-decrypted.eps", "wb").write(pt)
            joined = "".join(f"{st:0{n}b}" for st, (n, _) in zip(s, REGS))
            answer = bytes(int(joined[i:i + 8], 2) for i in range(0, 48, 8))
            print("  states:", [f"{st:0{n}b}" for st, (n, _) in zip(s, REGS)])
            print("  answer:", answer.decode("utf-8", errors="replace"))
            break
