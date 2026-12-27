"""Colour a triangular bit table and read paths. Mathematical search for n >= 1."""
from itertools import count, product


def rules(n,A,r):
    m = len(r)
    edge = lambda x,y: r[y] >> x & 1
    mask = lambda S: sum(1 << x for x in S)
    h = max(A[0])
    K = {x for x in range(h) if edge(x,h)}
    L = K | {h}
    yield 0 in K and len(L)>=n and set(sorted(L)[:n])<=A[0]
    yield all(r[x]==mask(L)%(1<<x) for x in L)

    def path(w,s,t,k):
        return not t or any(not edge(z,s) and edge(z,w) and edge(t[0],z) and path(z,s,t[1:],k+1)
                            for z in A[min(k+1,2*n+1)])

    def color(t,k,H=()):
        if H:
            w,s,b = H
            obs = ((x==y,edge(x,y),p in K and q in K and p<b and path(w,s,(p,q,x,y),k))
                   for p,q,x,y in product(t,repeat=4))
        else:
            obs = ((x==y,edge(x,y)) for x,y in product(t,repeat=2))
        return tuple(obs),k<2*n and frozenset(color(t+(z,),k+1,H)
                                               for z in A[k+1] if not H or edge(z,H[1]))

    def groups(t,k=n):
        bins = {}
        for z in A[k]:
            bins.setdefault(color(t+(z,),k),set()).add(z)
        return bins.values()

    def test(X):
        C,D,E = (K&A[k] for k in (n,n+1,n+2))
        if any(all(b<=a or not edge(b,X) for b in D) for a in C):
            return False
        for z in C-{0}:
            if not edge(z,X) and all(any(a<b<z and edge(b,X) for b in E) for a in D if a<z):
                return False
        return True

    def moves(w,s,a):
        yield edge(a,s) and edge(h,s)
        for z in A[n]:
            if not edge(z,s):
                yield any(edge(x,z) and not edge(x,a) for x in A[n+1])
        def read(p,q,x):
            ys = [y for y in A[n] if edge(y,s) and path(w,s,(p,q,x,y),n)]
            return ys[0] if len(ys)==1 else m
        I = K&A[n-1]
        for p in I:
            c = read(p,h,h)
            yield c in K and c>p
            for X in A[n-1]:
                if test(X):
                    yield any(edge(t,X) and read(p,t,c)==t for t in K&A[n])
        for p,q in product(I,repeat=2):
            c = read(p,h,h)
            yield c in K and c>p
            y = read(p,q,c)
            yield y in K and y>c and y>=q
            yield read(p,q,a)==a and all(read(p,q,x)==x for x in I if x<c)
            for t in product({x for x in A[n-1] if edge(x,s)},repeat=n):
                u = tuple(read(p,q,x) for x in t)
                yield max(u)<m and color(t,n,(w,s,p))==color(u,n,(w,s,p))
                yield all(read(p,i,u[0])==u[0] for i in I if i<q)

    for i in range(n):
        D,E = A[i:i+2]
        gap = min((x for x in L&D if x>min(L-D,default=m)),default=0)
        top = lambda S:max((x for x in S&L if x<gap),default=-1)
        yield not gap or top(A[n])<top(A[n+1])
        yield len({r[x]&mask(E) for x in D})==len(D)
        yield all(any(all(moves(w,s,a)) for w,s in product(E,repeat=2)) for a in D)
        area = mask(z for z in A[n] if z<=max(D))
        rows = {r[z]&area for z in E if r[z]<2<<max(D)}
        for t in product(D,repeat=n):
            yield all(min(G) in E for k in range(n,2*n+1) for G in groups(t,k))
            yield all(min(G)<=max(E) for z in A[n-1] if z<=max(D) for G in groups(t[:-1]+(z,)))
            cells = [mask(G)&area for G in groups(t) if mask(G)&area]
            yield sum(all((v&s) in (0,s) for s in cells) for v in rows)==1<<len(cells)


def size(n):
    for m in count(n+1):
        for t in product(range(2*n+2),repeat=m-1):
            A = [{0}|{x+1 for x in range(m-1) if t[x]<=k} for k in range(2*n+2)]
            for r in product(*(range(1<<x) for x in range(m))):
                if all(rules(n,A,r)):
                    return m
