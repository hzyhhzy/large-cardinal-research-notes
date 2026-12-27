"""One fixed interval, movable old endpoints. Mathematical minimum search."""
from itertools import count, product


def jumps(P, Q, V, U, c):
    column = {P[z,c] for z in U}
    for values in product(U, repeat=len(V)):
        f = dict(zip(V, values))
        if any(f[x] != x for x in V if x < c):
            continue
        if {P[z,c] for z in U if z < f[c]} != column:
            continue
        colors = {Q[x, f[x]] for x in V}
        if (all(P[x, y] == P[f[x], f[y]] for x, y in product(V, repeat=2)) and
                all(Q[x, y] not in colors for x in V for y in U - {f[x]})):
            yield f


def rules(n, A, E, selector=None):
    b = next((x-1 for x, r in enumerate(E) if len(r) < x), len(E)-1)
    h = max(A[0])
    H, Y, Z = set(range(h)), A[n-1], A[n]
    low = [D & set(range(b)) for D in A]
    yield b in A[0] & H and E[h] == H and len(low[0]) >= n
    yield all(D == set(range(len(D))) for D in low)
    yield len({E[x] & Z for x in Y}) == len(Y)
    age = {x: min(i for i, D in enumerate(A) if x in D) for x in A[-1]}
    P = {(x,y): (x == y, y in E[x]) for x,y in product(A[-1], repeat=2)}
    previous = None
    for i in range(n):
        C, T = A[i+1], A[2*n-i]
        a, c = max(A[i]), max(C)
        u, v = max(A[i] & H), max(C & H)
        yield low[i] < low[i+1] and u < v and len(E[u]) == u
        for p, q in ((a,c), (u,v)):
            yield all(any(y > p for y in E[x] & Z) for x in Y if x > q)

        L = set(range(a+1))
        U = L & Z
        cells = [{x for x in U if P[x,x] == s} for s in {P[y,y] for y in U}]
        rows = {E[x] & Z for x in C if E[x] <= L}
        yield sum(all(not (r & s and s-r) for s in cells) for r in rows) == 2**len(cells)

        mark = {z: frozenset(w for w in C if z in E[w]) for z in T}
        Q = {}
        for x,y in product(A[2*n-i-1], repeat=2):
            Q[x,y] = frozenset((P[z,x], P[z,y], mark[z]) for z in T)
            if x in Z and y in Z:
                first = {(P[z,x], P[z,y]): z for z in sorted(T, reverse=True)}
                for t in first.values():
                    yield age[t] <= 1 + max(i, age[x], age[y])
                    yield max(x,y) > a or t <= c
                    yield max(x,y) > u or t <= v or t >= h
        if i:
            if selector:
                yield selector(previous, Q, H & Y, H & Z, u, E, Z, H & A[n-2])
            else:
                yield next(jumps(previous, Q, H & Y, H & Z, u), None) is not None
        previous, P = P, Q


def tables(n):
    for m in count(2*n+1):
        for ages in product(range(2*n+1), repeat=m):
            A = [{x for x in range(m) if ages[x] <= i} for i in range(2*n+1)]
            if not A[0]:
                continue
            for rows in product(*(range(1 << x) for x in range(m))):
                E = tuple(frozenset(y for y in range(x) if rows[x] >> y & 1)
                          for x in range(m))
                yield m, A, E


def size(n, selector=None):
    return next(m for m,A,E in tables(n) if all(rules(n, A, E, selector)))
