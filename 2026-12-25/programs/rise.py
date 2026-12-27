"""Finite rows and independent jumps. Mathematical search for n >= 1."""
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

    def moves(w,a):
        yield d[w]>max(h,d[a])
        I = K&A[n-1]
        for p,q in product(I,repeat=2):
            c = f(w,p,h,h)
            yield c in K&A[n] and c>p
            y = f(w,p,q,c)
            yield y in K&A[n] and y>max(c,q)
            yield f(w,p,q,a)==a and all(f(w,p,q,x)==x for x in I if x<c)
            for t in product({x for x in A[n-1] if x<d[w]},repeat=n):
                u = tuple(f(w,p,q,x) for x in t)
                yield max(u)<d[w] and set(u)<=A[n] and color(t,n,w,p)==color(u,n,w,p)

    for i in range(n):
        D,E = A[i:i+2]
        gap = min((x for x in L&D if x>min(L-D,default=m)),default=0)
        top = lambda S:max((x for x in S&L if x<gap),default=-1)
        yield not gap or top(A[n])<top(A[n+1])
        yield len({r[x]&mask(E) for x in D})==len(D) and all(d[x] in E for x in D)
        for x,y in product(D,repeat=2):
            yield (d[x]<d[y]) == any(edge(z,y) and d[x]<=d[z] for z in E)
        yield all(any(all(moves(w,a)) for w in E) for a in D)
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
