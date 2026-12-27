"""Backward edges, a second arrow, and repeated pair coloring. n >= 1."""
from itertools import count, product


def rules(n, d, E, f):
    A = [{x for x in range(len(d)) if d[x] <= i} for i in range(2*n+1)]
    Y, Z = A[n-1], A[n]
    b = next((x-1 for x in range(len(d)) if len(E[x]) < x), len(d)-1)
    low = [D & set(range(b)) for D in A]
    yield b in A[0] and len(low[0]) >= n
    yield all(D == set(range(len(D))) for D in low)
    yield len({E[x] & Z for x in Y}) == len(Y)
    yield any(f[x] != x for x in A[0]) and all(f[x] in Z for x in Y)

    P = {(x,y): (x == y, y in E[x]) for x,y in product(A[-1], repeat=2)}
    Q = {(x,y): (P[x,y], f[x] == y) for x,y in P}
    for i in range(n):
        C, T = A[i+1], A[2*n-i]
        a, c = max(A[i]), max(C)
        yield low[i] < low[i+1]
        yield all(any(y > a for y in E[x] & Z) for x in Y if x > c)
        L = set(range(a+1))
        U = L & Z
        cells = [{x for x in U if Q[x,x] == s} for s in {Q[y,y] for y in U}]
        rows = {E[x] & Z for x in C if E[x] <= L}
        yield sum(all(not (r & s and s-r) for s in cells) for r in rows) == 2**len(cells)

        p, q = {}, {}
        for x,y in product(A[2*n-i-1], repeat=2):
            p[x,y] = frozenset((P[z,x], P[z,y]) for z in T)
            first = {(Q[z,x], Q[z,y]): z for z in sorted(T, reverse=True)}
            q[x,y] = (x if x in C else None, frozenset(first))
            for t in first.values():
                yield d[t] <= 1 + max(i, d[x], d[y])
                yield max(x,y) > a or t <= c
        P, Q = p, q
    yield all(P[x,y] == P[f[x],f[y]] for x,y in product(Y, repeat=2))


def size(n):
    for m in count(2*n+2):
        for d in product(range(2*n+1), repeat=m):
            for R in product(*(range(1 << x) for x in range(m))):
                E = tuple(frozenset(y for y in range(x) if R[x] >> y & 1)
                          for x in range(m))
                for f in product(range(m+1), repeat=m):
                    if all(rules(n, d, E, f)):
                        return m
