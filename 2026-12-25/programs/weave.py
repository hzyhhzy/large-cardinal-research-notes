"""First difference controls closure. All entries must agree in direction for visibility."""
from itertools import count, product


def rules(n, d, E, f, width=None):
    m, k = len(d), width or n
    A = [{x for x in range(m) if d[x] <= i} for i in range(2*n+1)]
    Y, Z = A[n-1], A[n]
    b = next((x-1 for x in range(m) if len(E[x]) < x), m-1)
    low = [D & set(range(b)) for D in A]
    yield b in A[0] and len(low[0]) >= n
    yield all(D == set(range(len(D))) for D in low)
    yield len({E[x] & Z for x in Y}) == len(Y)
    yield all(f[t] in Z for t in product(Y, repeat=k+1))

    def earlier(a, h):
        return next((y in E[x] for x,y in zip(a,h) if x != y), False)

    def visible(a, h):
        return a != h and all(y == x or y in E[x] for x,y in zip(a,h))

    words = list(product(Y, repeat=k))
    u = {a: next((x for x in range(m) if f[a+(x,)] != x), m) for a in words}
    for a in words:
        c = u[a]
        yield max(a) < c < m and d[c] <= 1 + max(d[x] for x in a)
        yield all(E[x] == {y for y in E[c] if y < x} for x in E[c])
        for h in words:
            if max(h) < c and earlier(a,h):
                yield u[h] < c and all(f[h+(x,)] < c for x in Y if x < c)

    base = {t: tuple((x == y, y in E[x]) for x,y in product(t, repeat=2))
            for t in product(range(m), repeat=k+2)}
    for a in [(), *words]:
        Q = {t: (base[t], (not a or visible(a,t[:k])) and f[t[:-1]] == t[-1]) for t in base}
        for i in range(n):
            C, T = A[i+1], A[2*n-i]
            l, r = max(A[i]), max(C)
            if not a:
                yield low[i] < low[i+1]
                yield all(any(y > l for y in E[x] & Z) for x in Y if x > r)
                L = set(range(l+1))
                diag = {x: tuple(Q[(0,)*j+(x,)*(k+2-j)] for j in range(k)) for x in L & Z}
                cells = [{x for x in diag if diag[x] == s} for s in set(diag.values())]
                rows = {E[x] & Z for x in C if E[x] <= L}
                yield sum(all(not (p & s and s-p) for s in cells) for p in rows) == 2**len(cells)

            R = {}
            for v in product(A[2*n-i-1], repeat=k+2):
                first = {tuple(Q[v[:j]+(t,)+v[j+1:]] for j in range(k+2)): t
                         for t in sorted(T, reverse=True)}
                tag = tuple(x if not a and x in C else m for x in v)
                R[v] = tag, frozenset(first)
                for t in first.values():
                    yield d[t] <= 1 + max(i, *(d[x] for x in a+v))
                    yield bool(a) or max(v) > l or t <= r
            Q = R
        if a:
            yield all(Q[v] == Q[tuple(f[a+(x,)] for x in v)] for v in product(Y, repeat=k+2))


def size(n, width=None):
    k = width or n
    for m in count(2*n+2):
        for d in product(range(2*n+1), repeat=m):
            for R in product(*(range(1 << x) for x in range(m))):
                E = tuple(frozenset(y for y in range(x) if R[x] >> y & 1)
                          for x in range(m))
                for values in product(range(m+1), repeat=m**(k+1)):
                    f = dict(zip(product(range(m), repeat=k+1), values))
                    if all(rules(n, d, E, f, k)):
                        return m
