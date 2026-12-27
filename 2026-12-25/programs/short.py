"""Triangular rows and a partial ternary operation. Intended for n >= 1."""
# REFUTED: no arbitrarily large certificates. See ../47-no-tower.zh-CN.md.
from itertools import count, product


def rules(n,A,r,f):
    m = len(r)
    edge = lambda x,y: r[y] >> x & 1
    mask = lambda S: sum(1 << x for x in S)
    L = {m-1} | {x for x in A[-1] if edge(x,m-1)}
    yield len(L) >= n and set(sorted(L)[:n]) <= A[0]
    yield all(r[x] == mask(L) % (1 << x) for x in L)
    c = {p:min((x for x in L if x < f(p,min(L),x) < m),default=m) for p in L}

    def color(t,k,h=m):
        obs = tuple((x==y,edge(x,y),x in L and y in L and x<h and f(x,y,z)==v)
                    for x,y,z,v in product(t,repeat=4))
        return obs, k<2*n and frozenset(color(t+(z,),k+1,h) for z in A[k+1])

    def groups(t,k=n):
        dots = {}
        for z in A[k]:
            dots.setdefault(color(t+(z,),k),set()).add(z)
        return dots.values()

    for i in range(n):
        D,E = A[i:i+2]
        O,a,u = D&L,max(D),max(E)
        yield u in L and u>a and len({r[x]&mask(E) for x in D}) == len(D)
        gap = min((x for x in O if x>min(L-D,default=m)),default=0)
        top = lambda S:max((x for x in S&L if x<gap),default=-1)
        yield not gap or top(A[n]) < top(A[n+1])
        yield all((r[z]&mask(A[n]))>>(a+1) for z in A[n-1] if z>=u)
        yield all(c[p] in E and p<c[p] for p in O)
        for q in O|{u}:
            v = u if q==u else c[q]
            yield all(c[p]<v and f(p,v,c[p])==v for p in L&A[n-1] if p<q)
        for p,q,x in product(O,O,D):
            y = f(p,q,x)
            yield y in E and (x not in O or x>c[p] or (y==x if x<c[p] else y>x))
            yield all(f(p,z,y)==y for z in O if z<q)
        area = mask(z for z in A[n] if z<=a)
        rows = {r[z]&area for z in E if r[z] < 2 << a}
        for t in product(D,repeat=n+1):
            yield all(color(t,n,p)==color(tuple(f(p,q,x) for x in t),n,p) for p,q in product(O,repeat=2))
            yield all(min(G) in E for k in range(n,2*n+1) for G in groups(t,k))
            yield all(min(G)<u for z in A[n-1] if z<u for G in groups(t[:-1]+(z,)))
            cells = [mask(G)&area for G in groups(t) if mask(G)&area]
            yield sum(all((v&s) in (0,s) for s in cells) for v in rows)==1<<len(cells)


def size(n):
    for m in count(n+1):
        for t in product(range(2*n+1),repeat=m):
            A = [{x for x in range(m) if t[x]<=k} for k in range(2*n+1)]
            for r in product(*(range(1 << x) for x in range(m))):
                for v in product(range(m+1),repeat=m**3):
                    if all(rules(n,A,r,lambda x,y,z:v[z+m*(y+m*x)])):
                        return m
