"""A family of finite absorbing operations. Mathematical definition for n>=1."""
# REFUTED: no arbitrarily large certificates. See ../47-no-tower.zh-CN.md.
from itertools import count, product


def check(n, A, r, h, f):
    m = len(r)
    edge = lambda x,y: r[y] >> x & 1
    mask = lambda S: sum(1 << z for z in S)
    L = {m-1} | {x for x in A[-1] if edge(x,m-1)}
    if h not in L&A[0] or min(L) >= h or len(L) < n or not set(sorted(L)[:n]) <= A[0]:
        return False
    if any(r[x] != mask(L) % (1 << x) for x in L):
        return False
    S = set(range(h))
    K,o = S&L,min(L)
    if o != 0:
        return False
    d = [max(z for z in L if z <= x) for x in range(m)]
    W = {w for w in A[-1] if f(w,o,o,o) == o}
    if not W&A[0]:
        return False
    c = {(w,p):min((x for x in K if x < f(w,p,o,x) < h), default=h)
         for w in W for p in K}

    def color(t,k,H):
        pair = tuple((x == y,edge(x,y),edge(x,H[1]) if H else d[x] < d[y])
                     for x,y in product(t,repeat=2))
        if H:
            w,a,b = H
            p,q,x,y = t
            val = p in K and q in K and p < b and f(w,p,q,x) == y
        else:
            val = f(*t[:-1]) == t[-1]
        return pair,val,k < 2*n and frozenset(step(t,z,k+1,H) for z in A[k+1] if not H or z < h)

    def step(t,z,k,H):
        return (color(t,k,H),) + tuple(color(t[:j]+(z,)+t[j+1:],k,H)
                                        for j in range(len(t)))

    def groups(t,k=n,H=()):
        g = {}
        for z in A[k] if not H else S&A[k]:
            g.setdefault(step(t,z,k,H),set()).add(z)
        return g.values()

    def serves(w,a):
        for p,q in product(K&A[n-1],repeat=2):
            for t in product(S&A[n-1],repeat=4):
                u = tuple(f(w,p,q,x) for x in t)
                if not set(u) <= S&A[n] or color(t,n,(w,a,p)) != color(u,n,(w,a,p)):
                    return False
        return True

    for i in range(n):
        D,E = A[i:i+2]
        O,B = K&D,W&D
        late = [x for x in L&D if x > min(L-D, default=m)]
        top = lambda R: max((x for x in R&L if x < min(late)), default=-1)
        if late and any(top(A[k]) >= top(A[k+1]) for k in range(i,2*n)):
            return False
        if len({r[x] & mask(E) for x in D}) != len(D) or any(d[x] not in E for x in D):
            return False
        for x,y in product(D,repeat=2):
            if edge(x,y) and d[x] >= d[y]:
                return False
            if d[x] < d[y] and not any(edge(z,y) and d[x] <= d[z] for z in E):
                return False
        for w in B:
            if any(c[w,p] not in K&E or c[w,p] <= p for p in O):
                return False
            for p,q in product(O,repeat=2):
                if p < q and (c[w,p] >= c[w,q] or f(w,p,c[w,q],c[w,p]) != c[w,q]):
                    return False
                for x in D&S:
                    y = f(w,p,q,x)
                    if y not in E&S or x in O and (x < c[w,p] and y != x or x == c[w,p] and y <= x):
                        return False
                    if any(f(w,p,z,y) != y for z in O if z < q):
                        return False
        for w,v in product(B,repeat=2):
            if not any(u > o and all(c[t,p] < u and f(t,p,u,c[t,p]) == u
                       for t in (w,v) for p in K&A[n-1] if p < u) for u in K&E):
                return False
        if any(not any(serves(w,a) for w in W&E) for a in D):
            return False
        for H in [(),*product(B,D,O)]:
            for t in product(D&S if H else D,repeat=4 if H else 5):
                if any(min(G) not in E for k in range(n,2*n+1) for G in groups(t,k,H)):
                    return False
        area = mask(z for z in A[n] if z <= max(D))
        V = {r[z]&area for z in E if r[z] < 2 << max(D)}
        for t in product(D,repeat=5):
            cells = [mask(G)&area for G in groups(t) if mask(G)&area]
            if sum(all((v & s) in (0,s) for s in cells) for v in V) != 1 << len(cells):
                return False
        if any(min(G) > max(E) for x in D for u in A[n-1] if u <= max(D)
               for G in groups((x,u,u,u,u))):
            return False
    return True


def size(n):
    for m in count(n+1):
        for t in product(range(2*n+1), repeat=m):
            A = [{x for x in range(m) if t[x] <= k} for k in range(2*n+1)]
            for r in product(*(range(1 << x) for x in range(m))):
                for v in product(range(m+1),repeat=m**4):
                    if any(check(n,A,r,h,lambda w,p,q,x:v[x+m*(q+m*(p+m*w))]) for h in A[0]):
                        return m
