"""Finite operation with right absorption. Mathematical search for n>=1."""
from itertools import count, product


def check(n, A, r, f, d):
    mask = lambda S: sum(1 << z for z in S)
    edge = lambda x,y: r[y] >> x & 1
    L = {x for x in A[-1] if edge(x,d)}
    if len(L) < n or not set(sorted(L)[:n]) <= A[0] or d not in A[0]:
        return False
    if any(r[x] != r[d] % (1 << x) for x in L):
        return False

    def color(t, k, full):
        obs = tuple((x == y, edge(x,y), full and f[x][y] == z)
                    for x,y,z in product(t,repeat=3))
        return obs, k < 2*n and frozenset(step(t,z,k+1,full) for z in A[k+1])

    def step(t, z, k, full):
        return (color(t,k,full),) + tuple(color(t[:p]+(z,)+t[p+1:], k, full)
                                          for p in range(3))

    def groups(t, k):
        g = {}
        for z in A[k]:
            g.setdefault(step(t,z,k,True),set()).add(z)
        return g.values()

    for i in range(n):
        D,E = A[i:i+2]
        a,c = max(D),max(E)
        late = [x for x in L&D if x > min(L-D, default=d)]
        top = lambda S: max((x for x in S&L if x < min(late)), default=-1)
        if late and any(top(A[k]) >= top(A[k+1]) for k in range(i,2*n)):
            return False
        if len({r[x] & mask(E) for x in D}) != len(D):
            return False
        if any(x > c and not (r[x] & mask(A[n+1])) >> (a+1) for x in A[n]):
            return False
        if any(f[x][y] not in E for x,y in product(D,repeat=2)):
            return False
        for x,y in product(D,repeat=2):
            if not edge(d,f[x][d]) or (y in L and f[x][y] != y):
                return False
            if edge(x,y) and any(f[x][f[y][z]] != f[y][z] for z in D):
                return False
        for S,T in ((D,E), ({z for z in A[n-1] if z <= a}, set(range(c+1)))):
            if any(min(G) not in T for t in product(S,repeat=3)
                   for k in range(n,2*n+1) for G in groups(t,k)):
                return False
        area = mask(z for z in A[n] if z <= a)
        V = {r[z] & area for z in E if r[z] < 2 << a}
        for t in product(D,repeat=3):
            if any(color(t,n,False) != color(tuple(f[x][y] for y in t),n,False) for x in D):
                return False
            cells = [mask(G)&area for G in groups(t,n) if mask(G)&area]
            if sum(all((v & s) in (0,s) for s in cells) for v in V) != 1 << len(cells):
                return False
    return True


def size(n):
    for m in count(n+1):
        for t in product(range(2*n+1), repeat=m):
            A = [{x for x in range(m) if t[x] <= k} for k in range(2*n+1)]
            for r in product(*(range(1 << x) for x in range(m))):
                for v in product(range(m+1), repeat=m*m):
                    f = [v[i:i+m] for i in range(0,m*m,m)]
                    if any(check(n,A,r,f,d) for d in A[0]):
                        return m
