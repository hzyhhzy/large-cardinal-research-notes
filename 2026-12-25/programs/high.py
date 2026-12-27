"""Finite triangular rows with operations of variable reach. Mathematical search for n>=1."""
# REFUTED: no arbitrarily large certificates. See ../47-no-tower.zh-CN.md.
from itertools import count, product


def rules(n,A,r,h,f):
    m = len(r)
    edge = lambda x,y: r[y] >> x & 1
    mask = lambda S: sum(1 << x for x in S)
    L = {m-1} | {x for x in A[-1] if edge(x,m-1)}
    yield len(L)>=n and set(sorted(L)[:n])<=A[0] and min(L)==0 and h in L&A[0] and h>0
    yield all(r[x]==mask(L)%(1<<x) for x in L)
    d = [max(z for z in L if z<=x) for x in range(m)]
    K = {p for p in L if p<h}
    W = {w for w in A[-1] if d[w]>h and f(w,0,0,0)==0}
    c = {(w,p):min((x for x in K if x<f(w,p,0,x)<h),default=h) for w in W for p in K}

    def color(t,k,w=None,b=None):
        if w is None:
            obs = ((x==y,edge(x,y),d[x]<d[y],f(v,p,q,x)==y)
                   for v,p,q,x,y in product(t,repeat=5))
        else:
            obs = ((x==y,edge(x,y),p in K and q in K and p<b and f(w,p,q,x)==y)
                   for p,q,x,y in product(t,repeat=4))
        return tuple(obs),k<2*n and frozenset(color(t+(z,),k+1,w,b)
                                               for z in A[k+1] if w is None or z<d[w])

    def groups(t,k=n):
        bins = {}
        for z in A[k]:
            bins.setdefault(color(t+(z,),k),set()).add(z)
        return bins.values()

    def serves(w,a):
        if d[w]<=d[a]:
            return False
        for p,q in product(K&A[n-1],repeat=2):
            if f(w,p,q,a)!=a or f(w,p,q,h)!=h:
                return False
            for t in product({x for x in A[n-1] if x<d[w]},repeat=n):
                u = tuple(f(w,p,q,x) for x in t)
                if max(u)>=d[w] or not set(u)<=A[n] or color(t,n,w,p)!=color(u,n,w,p):
                    return False
        return True

    for i in range(n):
        D,E = A[i:i+2]
        O,B = D&K,D&W
        gap = min((x for x in L&D if x>min(L-D,default=m)),default=0)
        top = lambda S:max((x for x in S&L if x<gap),default=-1)
        yield not gap or top(A[n])<top(A[n+1])
        yield len({r[x]&mask(E) for x in D})==len(D) and all(d[x] in E for x in D)
        for x,y in product(D,repeat=2):
            yield (d[x]<d[y]) == any(edge(z,y) and d[x]<=d[z] for z in E)
        yield all(any(serves(w,a) for w in W&E) for a in D)
        yield all(c[w,p] in K&E and p<c[w,p] for w,p in product(B,O))
        for w,p,q in product(B,O,O):
            if p<q:
                yield c[w,p]<c[w,q] and f(w,p,c[w,q],c[w,p])==c[w,q]
            for x in D:
                if x<d[w]:
                    y = f(w,p,q,x)
                    yield y in E and y<d[w]
                    if x in O and x<=c[w,p]:
                        yield y==x if x<c[w,p] else y>x
                    yield all(f(w,p,z,y)==y for z in O if z<q)
        for w,v in product(B,repeat=2):
            yield any(u and all(c[t,p]<u and f(t,p,u,c[t,p])==u
                      for t in (w,v) for p in K&A[n-1] if p<u) for u in K&E)
        area = mask(z for z in A[n] if z<=max(D))
        rows = {r[z]&area for z in E if r[z]<2<<max(D)}
        for t in product(D,repeat=n):
            yield all(min(G) in E for k in range(n,2*n+1) for G in groups(t,k))
            yield all(min(G)<=max(E) for z in A[n-1] if z<=max(D) for G in groups(t[:-1]+(z,)))
            cells = [mask(G)&area for G in groups(t) if mask(G)&area]
            yield sum(all((v&s) in (0,s) for s in cells) for v in rows)==1<<len(cells)


def size(n):
    for m in count(n+1):
        for t in product(range(2*n+1),repeat=m):
            A = [{x for x in range(m) if t[x]<=k} for k in range(2*n+1)]
            for r in product(*(range(1<<x) for x in range(m))):
                for v in product(range(m+1),repeat=m**4):
                    if any(all(rules(n,A,r,h,lambda w,p,q,x:v[x+m*(q+m*(p+m*w))])) for h in A[0]):
                        return m
