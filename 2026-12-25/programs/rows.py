"""Finite bit rows and a repeated pattern. Mathematical definition for n>=1."""
from itertools import combinations, count, product


def test(n, b, h, A, r, j):
    m = len(r)
    mask = lambda S: sum(1 << z for z in S)

    def atom(x, y, l):
        return x < y, (r[y] >> x) & 1, l == m and x < h and j[x] == y

    def color(x, y, k, l):
        return atom(x, y, l), atom(y, x, l), (k < 2*n and frozenset(
            (color(x, z, k+1, l), color(z, y, k+1, l)) for z in A[k+1] if z < l))

    def groups(x, y, k, l):
        g = {}
        for z in A[k]:
            if z < l:
                g.setdefault((color(x, z, k, l), color(z, y, k, l)), set()).add(z)
        return g.values()

    if not any(x < h and j[x] > x for x in A[0]):
        return False
    for i in range(n):
        D, E = A[i:i+2]
        if any(j[x] >= h or j[x] not in E for x in D if x < h):
            return False
        for x, y in product(D, repeat=2):
            if x < y and (not (r[x]^r[y]) & mask(E) or
                          (r[x]&mask(D)).bit_length() > (r[y]&mask(E)).bit_length()):
                return False
            if max(x,y) < h and color(x,y,n,h) != color(j[x],j[y],n,h):
                return False
            for l in (h,m):
                if max(x,y) < l and any(min(G) not in E for k in range(n,2*n+1)
                                       for G in groups(x,y,k,l)):
                    return False
            if any(min(G) > max(E) for u in A[n-1] if u <= y for G in groups(x,u,n,m)):
                return False
            for a in D:
                w = mask(z for z in A[n] if z <= a)
                limit = b if a < b else h if a < h else m
                seen = {r[z] & w for z in E if z < limit and r[z] < 2 << a}
                choices = [(0, mask(G) & w) for G in groups(x,y,n,m) if mask(G) & w]
                if any(sum(bits) not in seen for bits in product(*choices)):
                    return False
    return True


def size(n):
    for m in count(n+3):
        for b,h in combinations(range(n+1,m),2):
            for t in product(range(2*n+1), repeat=m):
                if t[b] or t[h] or t[n] or tuple(sorted(t[:b])) != t[:b]:
                    continue
                A = [{x for x in range(m) if t[x] <= k} for k in range(2*n+1)]
                for rows in product(*(range(1 << x) for x in range(b,m))):
                    for j in product((*range(h),m), repeat=h):
                        if test(n,b,h,A,tuple(range(b))+rows,j):
                            return m
