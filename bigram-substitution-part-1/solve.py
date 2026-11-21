#!/usr/bin/env python3
"""MysteryTwister – Bigram Substitution Part 1 (Tutorial), Level 1.

Known-plaintext attack: align the cleaned plaintext with the ciphertext
bigram by bigram and record PT->CT pairs. Output is the key in single-line
form (676 CT bigrams in PT order AA, AB, ..., ZZ; unknown entries are '??').

Usage: python solve.py bgs_cleanedPT.txt bgs_ciphertext.txt > solution.txt
(The input files come from the challenge's "Additional files" zip.)
"""
import re
import string
import sys


def letters(path):
    with open(path, encoding="utf-8") as f:
        return re.sub(r"[^A-Z]", "", f.read().upper())


def kpa(pt, ct):
    if len(pt) != len(ct):
        raise ValueError(f"length mismatch: PT {len(pt)} vs CT {len(ct)}")
    fwd, inv = {}, {}
    for i in range(0, len(pt) - 1, 2):
        p, c = pt[i:i + 2], ct[i:i + 2]
        if fwd.setdefault(p, c) != c or inv.setdefault(c, p) != p:
            raise ValueError(f"inconsistent pair at {i}: {p}->{c}")
    return fwd


def key_line(fwd):
    A = string.ascii_uppercase
    return " ".join(fwd.get(a + b, "??") for a in A for b in A)


if __name__ == "__main__":
    fwd = kpa(letters(sys.argv[1]), letters(sys.argv[2]))
    line = key_line(fwd)
    toks = line.split()
    known = [t for t in toks if t != "??"]
    assert len(toks) == 676 and len(known) == len(set(known))
    print(line)
    print(f"{len(known)}/676 bigrams recovered", file=sys.stderr)
