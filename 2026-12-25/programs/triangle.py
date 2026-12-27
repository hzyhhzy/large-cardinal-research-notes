"""A finite triangle of bits.  Mathematical search for n >= 1."""
from itertools import count, product


def check(n, b, A, r, j):
    mask = lambda S: sum(1 << z for z in S)

    def color(x, y, k, arrow):
        return (x == y, r[y] >> x & 1, r[x] >> y & 1,
                arrow and j[x] == y, arrow and j[y] == x,
                k < 2*n and frozenset((color(x,z,k+1,arrow), color(z,y,k+1,arrow))
                                      for z in A[k+1]))

    def groups(x, y, k=n):
        g = {}
        for z in A[k]:
            key = color(x,z,k,True), color(z,y,k,True)
            g.setdefault(key, set()).add(z)
        return g.values()

    if all(j[x] == x for x in A[0]):
        return False
    for i in range(n):
        D, E = A[i:i+2]
        a, c = max(D), max(E)
        if not {j[x] for x in D} <= E or len({r[x] & mask(E) for x in D}) != len(D):
            return False
        if any(z > c and not (r[z] & mask(A[n+1])) >> (a+1) for z in A[n]):
            return False
        for x, y in product(D, repeat=2):
            if color(x,y,n,False) != color(j[x],j[y],n,False):
                return False
            if any(min(G) not in E for k in range(n,2*n+1)
                   for G in groups(x,y,k)):
                return False
            for lim in (b, len(r)):
                u = max(z for z in D if z < lim)
                w = mask(z for z in A[n] if z <= u)
                values = {r[z] & w for z in E if z < lim and r[z] < 2 << u}
                choices = [(0, mask(G) & w) for G in groups(x,y) if mask(G) & w]
                if any(sum(v) not in values for v in product(*choices)):
                    return False
        if any(min(G) > c for x in D for u in A[n-1] if u <= a for G in groups(x,u)):
            return False
    return True


def size(n):
    for m in count(n+2):
        for b in range(n+1, m):
            for t in product(range(2*n+1), repeat=m):
                if t[b] or t[n] or tuple(sorted(t[:b])) != t[:b]:
                    continue
                A = [{x for x in range(m) if t[x] <= k} for k in range(2*n+1)]
                for tail in product(*(range(1 << x) for x in range(b+1,m))):
                    r = (*range(b), (1 << b)-1, *tail)
                    for j in product(range(m+1), repeat=m):
                        if check(n,b,A,r,j):
                            return m
