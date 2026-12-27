"""No prescribed initial segment. Mathematical search for a finite bit triangle."""
from itertools import combinations_with_replacement, count, product


def check(n, A, r, d, g):
    mask = lambda S: sum(1 << z for z in S)
    bit = lambda x,y: r[y] >> x & 1

    def color(x, y, k):
        return (x == y, bit(x,y), bit(y,x), d[x] < d[y], d[y] < d[x],
                d[x] < g[y], d[y] < g[x],
                k < 2*n and frozenset((color(x,z,k+1), color(z,y,k+1)) for z in A[k+1]))

    def groups(x, y, k=n):
        table = {}
        for z in A[k]:
            table.setdefault((color(x,z,k),color(z,y,k)), set()).add(z)
        return table.values()

    def move(a, y, c, u, w, k):
        for p in range(k, 2*n):
            E = A[p+1]
            S = {x for x in E if d[x] < d[y] or bit(x,a)}
            f = {}
            for x in S & A[p]:
                image = {z for v in E if bit(v,w) and
                         any(bit(x,t) and bit(t,v) for t in E-S) for z in S if bit(z,v)}
                if len(image) != 1 or (d[x] < d[c] and x not in image):
                    return False
                f[x] = image.pop()
            if not d[u] < d[f[c]] < d[y]:
                return False
            for s,t in product(f, repeat=2):
                if bit(s,t) > bit(f[s],f[t]) or (d[s] < d[t] and d[f[s]] >= d[f[t]]):
                    return False
        return True

    if not any(d[x] < d[y] == g[y] for x,y in product(A[0], repeat=2)):
        return False
    if any(d[z] >= d[x] for x in A[-1] for z in range(x) if bit(z,x)):
        return False
    for i in range(n):
        D, E = A[i:i+2]
        p = min((d[x] for x in A[-1]-D), default=len(r))
        if i == 0 and sum(d[x] <= p for x in D) < n:
            return False
        late = [d[x] for x in D if d[x] > p]
        below = lambda z,T: max((d[x] for x in T if d[x] < d[z]), default=-1)
        if late and not any(d[z] <= min(late) and all(
                below(z,A[k]) < below(z,A[k+1]) for k in range(i+1,2*n)) for z in E):
            return False
        if len({r[x] & mask(E) for x in D}) != len(D):
            return False
        for x, y in product(D, repeat=2):
            if d[x] < d[y] and not any(bit(z,y) and d[x] <= d[z] for z in E):
                return False
            if any(min(G) not in E for k in range(n,2*n+1) for G in groups(x,y,k)):
                return False
            area = mask(z for z in A[n] if z <= max(D))
            V = {r[z] & area for z in E if r[z] < 2 << max(D)}
            cells = [mask(G) & area for G in groups(x,y) if mask(G) & area]
            if sum(all((z & s) in (0,s) for s in cells) for z in V) != 1 << len(cells):
                return False
            if d[x] < g[y]:
                for a in D:
                    if not any(d[c] < d[y] and d[x] <= g[c] and
                               all(any(move(a,y,c,u,w,k) for w in A[k+1])
                                   for k in range(i+1,2*n) for u in A[k] if d[u] < d[y])
                               for c in E):
                        return False
        if any(min(G) > max(E) for x in D for u in A[n-1] if u <= max(D) for G in groups(x,u)):
            return False
    return True


def size(n):
    for m in count(n):
        for t in product(range(2*n+1), repeat=m):
            A = [{x for x in range(m) if t[x] <= k} for k in range(2*n+1)]
            for r in product(*(range(1 << x) for x in range(m))):
                for d in combinations_with_replacement(range(m), m):
                    for g in product(*(range(v+1) for v in d)):
                        if check(n,A,r,d,g):
                            return m
