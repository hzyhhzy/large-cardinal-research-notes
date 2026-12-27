"""Group differing children by a distinguished child of their own."""
from itertools import count, product


def comparisons(E, marked):
    m = len(E)
    def key(x):
        tags = [t for t in E[x] if 0 in E[t]] if x in marked else []
        return tags[0] if len(tags) == 1 else None

    K = list(map(key, range(m)))
    sees, fits = {}, {}

    def higher(p,q):
        return p is not None and (q is None or sees[p,q])

    def by_group(A,H):
        diff = {K[x] for x in A ^ H}
        for p in diff:
            if all(q == p or higher(p,q) for q in diff):
                left = {x for x in H if K[x] == p}
                right = {x for x in A if K[x] == p}
                if len(left) != len(right):
                    return len(left) < len(right)
                return any(all(sees[y,x] for y in right-left) for x in left-right)
        return False

    pairs = list(product(range(m), repeat=2))
    for a,h in sorted(pairs,key=lambda pair: (max(pair),sum(pair))):
        fits[a,h] = all(fits[x,h] for x in E[a]) if a in marked else a in E[h]
        if a not in marked:
            sees[a,h] = h not in marked and h in E[a]
        elif h not in marked or h in E[a] or any(sees[y,h] for y in E[a]):
            sees[a,h] = True
        elif not all(sees[a,x] for x in E[h]):
            sees[a,h] = False
        else:
            sees[a,h] = by_group(E[a], E[h])
    groups = {(a,h): (K[a] == K[h], higher(K[a],K[h])) for a,h in pairs}
    return sees, fits, groups


def rules(n, d, E, f, marked):
    m = len(d)
    A = [{x for x in range(m) if d[x] <= i} for i in range(2*n+1)]
    Y, Z = A[n-1], A[n]
    b = next((x-1 for x in range(m) if len(E[x]) < x), m-1)
    low = [D & set(range(b)) for D in A]
    yield b in A[0] and len(low[0]) >= n
    yield all(D == set(range(len(D))) for D in low)
    yield len({E[x] & Z for x in Y}) == len(Y)
    yield all(f[a,x] in Z for a,x in product(Y, repeat=2))
    yield 0 in marked
    for a in marked & Y:
        yield E[a] <= Z and len(E[a]) < b and d[len(E[a])] <= d[a]+1
        for x in Y:
            yield any(E[t] == E[a] | {x} and d[t] <= 1+max(d[a],d[x]) for t in marked & Z)

    sees, fits, groups = comparisons(E, marked)

    u = {a: next((x for x in range(m) if f[a,x] != x), m) for a in Y}

    for a in Y:
        c = u[a]
        yield a < c < m and d[c] <= d[a]+1
        yield all(E[x] == {y for y in E[c] if y < x} for x in E[c])
        for h in Y:
            if sees[a,h] and (h in E[a] or fits[h,c]):
                yield u[h] < c and all(f[h,x] < c for x in Y if x < c)

    base = {t: tuple((x == y, y in E[x], x in marked, x in marked and len(E[x]) == y,
                      sees[x,y], fits[x,y], groups[x,y])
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
                    for bits in range(1 << m):
                        marked = {x for x in range(m) if bits >> x & 1}
                        if all(rules(n, d, E, f, marked)):
                            return m
