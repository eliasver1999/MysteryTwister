from mac import ALLOWED_CHARS, string_to_code, code_to_string, mac, INTERCEPTED_COMMAND, INTERCEPTED_TAG

I = string_to_code(INTERCEPTED_COMMAND)
M = INTERCEPTED_TAG
n = len(I)
V = range(len(ALLOWED_CHARS))


def chains():
    found = []

    def extend(ke):
        i = len(ke) - 1
        a = ke[i] ^ I[i]
        rest = M[i] - ke[i]
        if i == n - 1:
            if rest == a * (ke[0] ^ I[0]):
                found.append(ke)
            return
        for k in V:
            if a * (k ^ I[i + 1]) == rest:
                extend(ke + [k])

    for k0 in V:
        extend([k0])
    return found


def shortest_period(ke):
    for L in range(1, n + 1):
        if all(ke[i] == ke[i % L] for i in range(n)):
            return L


if __name__ == "__main__":
    full = chains()
    print(len(full), "of 68 starting guesses give a consistent chain of", n, "key characters")
    for ke in full:
        L = shortest_period(ke)
        key = code_to_string(ke[:L])
        print(f"period {L:2}  key {key!r}  check_mac: {mac(I, ke[:L]) == M}")
