"""Finite rows with continued observations. Mathematical search for n>=1."""
# REFUTED: no arbitrarily large certificates. See ../47-no-tower.zh-CN.md.
from itertools import count, product


def check(n, A, r, f):
    m = len(r)
    edge = lambda x,y: r[y] >> x & 1
    mask = lambda S: sum(1 << z for z in S)
    L = {m-1} | {x for x in A[-1] if edge(x,m-1)}
    if len(L) < n or not set(sorted(L)[:n]) <= A[0]:
        return False
    if any(r[x] != mask(L) % (1 << x) for x in L):
        return False
    c = {p:min((x for x in L if x < f(p,min(L),x) < m), default=m) for p in L}

    def color(t,k,h):
        obs = tuple((x == y,edge(x,y),x in L and y in L and x<h and f(x,y,z)==v)
                    for x,y,z,v in product(t,repeat=4))
        return obs, k < 2*n and frozenset(color(t+(z,),k+1,h) for z in A[k+1])

    def groups(t,k=n):
        g = {}
        for z in A[k]:
            g.setdefault(color(t+(z,),k,m),set()).add(z)
        return g.values()

    for i in range(n):
        D,E = A[i:i+2]
        O,a = D&L,max(D)
        late = [x for x in O if x > min(L-D, default=m)]
        top = lambda S: max((x for x in S&L if x < min(late)), default=-1)
        if late and top(A[n]) >= top(A[n+1]):
            return False
        if len({r[x] & mask(E) for x in D}) < len(D):
            return False
        if not any(u > a and all(
                any(y>a and edge(y,z) for y in A[n]) if z>=u else
                (z not in L or c[z]<u and f(z,u,c[z])==u) and
                all(min(G)<u for x in D for G in groups((x,z)))
                for z in A[n-1]) for u in L&E):
            return False
        if any(c[p] not in L&E or c[p]<=p for p in O):
            return False
        for p,q in product(O,repeat=2):
            if p<q and (c[p]>=c[q] or f(p,c[q],c[p])!=c[q]):
                return False
            for x in D:
                y = f(p,q,x)
                if y not in E or x in O and (x<c[p] and y!=x or x==c[p] and y<=x):
                    return False
                if any(f(p,z,y)!=y for z in O if z<q):
                    return False
        area = mask(z for z in A[n] if z<=a)
        V = {r[z]&area for z in E if r[z] < 2 << a}
        for t in product(D,repeat=n+1):
            if any(min(G) not in E for k in range(n,2*n+1) for G in groups(t,k)):
                return False
            if any(color(t,n,p)!=color(tuple(f(p,q,x) for x in t),n,p) for p,q in product(O,repeat=2)):
                return False
            cells = [mask(G)&area for G in groups(t) if mask(G)&area]
            if sum(all((v&s) in (0,s) for s in cells) for v in V)!=1<<len(cells):
                return False
    return True


def size(n):
    for m in count(n+1):
        for t in product(range(2*n+1), repeat=m):
            A = [{x for x in range(m) if t[x] <= k} for k in range(2*n+1)]
            for r in product(*(range(1 << x) for x in range(m))):
                for v in product(range(m+1), repeat=m**3):
                    if check(n,A,r,lambda x,y,z:v[z+m*(y+m*x)]):
                        return m
