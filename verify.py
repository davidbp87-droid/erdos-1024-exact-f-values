#!/usr/bin/env python3
"""Stdlib verifier: linearity + exact independence number by enumeration.
Also cyclic Steiner triple systems STS(13), STS(15) with alpha=6."""
import itertools, json, sys

def alpha(n, edges):
    E = [set(e) for e in edges]
    for k in range(n, 0, -1):
        for S in itertools.combinations(range(n), k):
            s = set(S)
            if not any(e <= s for e in E):
                return k
    return 0

def check(n, edges, claimed):
    pairs = set()
    for e in edges:
        assert len(set(e)) == 3 and all(0 <= v < n for v in e), e
        for p in itertools.combinations(sorted(e), 2):
            assert p not in pairs, f"pair {p} in two edges (not linear)"
            pairs.add(p)
    a = alpha(n, edges)
    assert a == claimed, (n, a, claimed)
    return a

def cyclic(n, bases):
    E = set()
    for b in bases:
        for s in range(n):
            E.add(tuple(sorted((x + s) % n for x in b)))
    return sorted(E)

def main():
    data = json.load(open("witnesses.json"))
    for name, w in data.items():
        print(name, "alpha =", check(w["n"], w["edges"], w["alpha"]))
    # Fano plane n=7 alpha 4; STS13, STS15 alpha 6
    print("fano7 alpha =", check(7, cyclic(7, [(0, 1, 3)]), 4))
    print("sts13 alpha =", check(13, cyclic(13, [(0, 1, 4), (0, 2, 7)]), 6))
    print("sts15 alpha =", check(15, cyclic(15, [(0, 1, 4), (0, 2, 9), (0, 5, 10)]), 6))
    for name, (n, E, a) in {
        "nonlinear": (9, [[0, 1, 2], [0, 1, 3]], 4),
        "wrong alpha": (9, data["n9_alpha4"]["edges"], 3),
        "vertex out of range": (9, [[0, 1, 9]], 4),
    }.items():
        try:
            check(n, E, a)
        except AssertionError:
            print(f"negative control {name}: rejected")
        else:
            print(f"negative control {name}: NOT REJECTED"); sys.exit(1)
    print("ALL CHECKS PASS")

if __name__ == "__main__":
    main()
