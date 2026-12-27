"""Moving a point in a triangular bit table. Mathematical search for n >= 1."""
from itertools import count, product


def rules(n,A,r):
    edge = lambda x,y: r[y] >> x & 1
    mask = lambda S: sum(1 << x for x in S)
    h = max(A[0])
    K = {x for x in range(h) if edge(x,h)}
    L = K | {h}
    yield 0 in K and len(L)>=n and set(sorted(L)[:n])<=A[0]
    yield all(r[x]==mask(L)%(1<<x) for x in L)

    def color(t,k,s=None):
        obs = tuple((x==y,edge(x,y)) for x,y in product(t,repeat=2))
        return obs,k<2*n and frozenset(color(t+(z,),k+1,s)
                                      for z in A[k+1] if s is None or edge(z,s))

    def groups(t,k=n):
        bins = {}
        for z in A[k]:
            bins.setdefault(color(t+(z,),k),set()).add(z)
        return bins.values()

    def moves(w,s,c,a):
        yield edge(a,s) and edge(h,s) and edge(c,s)
        for z in A[n]:
            if not edge(z,s):
                yield any(edge(x,z) and not edge(x,a) for x in A[n+1])
        def outside(y,k):
            return (z for z in A[k] if edge(z,y) and not edge(z,s))
        S = {x for x in A[n-1] if edge(x,s)}
        f = {}
        for x in S|{c}:
            ys = {y for z in outside(w,n+1) if edge(x,z) for u in outside(z,n+2)
                  for y in A[n] if edge(y,u) and edge(y,s)}
            yield len(ys)==1
            f[x] = ys.pop()
        yield f[a]==a and f[c] in K and f[c]>c
        for t in product(S,repeat=n):
            yield color(t,n,s)==color(tuple(f[x] for x in t),n,s)

    for i in range(n):
        D,E = A[i:i+2]
        gap = min((x for x in L&D if x>min(L-D,default=h)),default=0)
        top = lambda S:max((x for x in S&L if x<gap),default=-1)
        yield not gap or top(A[n])<top(A[n+1])
        yield len({r[x]&mask(E) for x in D})==len(D)
        yield all(any(all(moves(w,s,c,a)) for w,s,c in product(E,E,E&K)) for a in D)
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
