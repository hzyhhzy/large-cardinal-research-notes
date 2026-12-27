"""Read the two-step shape {x,{x,y}} as a branch with entries x and y."""
from itertools import count, product


def branch(E, line):
    if len(line) == 2:
        x, b = sorted(line)
        if x in E[b] and len(E[b]) <= 2:
            return x, next(iter(E[b] - {x}), x)
    return ()


def comparisons(E):
    P = [branch(E,s) for s in E]
    words = []
    for a,A in enumerate(P):
        if A and A[0]:
            row, label = words[A[1]]
            words.append(((A[0], *row), label))
        else:
            words.append(((), A[1] if A else a))

    sees, fits, priority, root = {}, {}, {}, {}
    for a,h in product(range(len(E)), repeat=2):
        A,H = P[a], P[h]
        X,k = words[a]
        Y,j = words[h]
        fits[a,h] = all(fits[x,h] for x in A) if A else a in E[h]
        if k == j:
            r = (len(X) > len(Y)) - (len(X) < len(Y))
        else:
            earlier = sees[k,j] if A or H else j in E[k]
            r = 1 if earlier else -1
        priority[a,h] = r
        root[a,h] = r > 0 or r == 0 and next((sees[x,y] for x,y in zip(X,Y) if x != y), False)
        if A and H:
            sees[a,h] = (h in A or any(sees[x,h] for x in A) or
                         root[a,h] and all(sees[a,y] for y in H))
        else:
            sees[a,h] = not H and (bool(A) or h in E[a])
    return P, sees, fits, priority, root


def rules(n, d, E, f):
    m = len(d)
    A = [{x for x in range(m) if d[x] <= i} for i in range(2*n+1)]
    Y, Z = A[n-1], A[n]
    b = next((x-1 for x in range(m) if len(E[x]) < x), m-1)
    low = [D & set(range(b)) for D in A]
    yield b in A[0] and len(low[0]) >= n
    yield all(D == set(range(len(D))) for D in low)
    yield len({E[x] & Z for x in Y}) == len(Y)
    yield all(f[a,x] in Z for a,x in product(Y, repeat=2))
    P, sees, fits, priority, root = comparisons(E)

    u = {a: next((x for x in range(m) if f[a,x] != x), m) for a in Y}

    for a in Y:
        c = u[a]
        yield a < c < m and d[c] <= d[a]+1
        yield all(E[x] == {y for y in E[c] if y < x} for x in E[c])
        for h in Y:
            if sees[a,h] and (h in P[a] or fits[h,c]):
                yield u[h] < c and all(f[h,x] < c for x in Y if x < c)

    base = {t: tuple((x == y, y in E[x], priority[x,y], root[x,y],
                      sees[x,y], fits[x,y])
                     for x,y in product(t, repeat=2))
            for t in product(range(m), repeat=3)}
    for a in [m, *Y]:
        Q = {(x,y,z): (base[x,y,z], (a == m or sees[a,x]) and f[x,y] == z)
             for x,y,z in base}
        for i in range(n):
            C, T = A[i+1], A[2*n-i]
            l, r = max(A[i]), max(C)
            if a == m:
                yield low[i] < low[i+1]
                yield all(any(y > l for y in E[x] & Z) for x in Y if x > r)
                L = set(range(l+1))
                U = L & Z
                cells = [{x for x in U if Q[x,x,x] == s} for s in {Q[y,y,y] for y in U}]
                rows = {E[x] & Z for x in C if E[x] <= L}
                yield sum(all(not (p & s and s-p) for s in cells) for p in rows) == 2**len(cells)

            R = {}
            for x,y,z in product(A[2*n-i-1], repeat=3):
                first = {(Q[t,y,z], Q[x,t,z], Q[x,y,t]): t for t in sorted(T, reverse=True)}
                tag = tuple(v if a == m and v in C else m for v in (x,y,z))
                R[x,y,z] = tag, frozenset(first)
                for t in first.values():
                    yield d[t] <= 1 + max(i, d[x], d[y], d[z], 0 if a == m else d[a])
                    yield a != m or max(x,y,z) > l or t <= r
            Q = R
        if a != m:
            yield all(Q[x,y,z] == Q[f[a,x],f[a,y],f[a,z]]
                      for x,y,z in product(Y, repeat=3))


def size(n):
    for m in count(2*n+2):
        for d in product(range(2*n+1), repeat=m):
            for R in product(*(range(1 << x) for x in range(m))):
                E = tuple(frozenset(y for y in range(x) if R[x] >> y & 1)
                          for x in range(m))
                for values in product(range(m+1), repeat=m*m):
                    f = dict(zip(product(range(m), repeat=2), values))
                    if all(rules(n, d, E, f)):
                        return m
