"""An ordered graph with local endomorphisms. Idealized search for n >= 1."""
from itertools import count, product


def rules(n,A,r):
    m = len(r)
    edge = lambda x,y: r[y] >> x & 1
    mask = lambda S: sum(1 << x for x in S)
    h = max(A[0])
    b = next((x-1 for x in range(m) if r[x] != (1<<x)-1), m-1)
    yield len({r[x] & mask(A[n]) for x in A[n-1]})==len(A[n-1])
    yield b in A[0] and h>b
    L = set(range(b))
    old = n-1
    for X in A[:n+1]:
        low = X.intersection(L)
        yield len(low)>old and low==set(range(len(low)))
        old = len(low)

    def color(t,k):
        obs = tuple(edge(x,y) for x,y in product(t,repeat=2))
        return obs,k<2*n and frozenset(color(t+(z,),k+1) for z in A[k+1])

    def groups(t,k=n):
        bins = {}
        for z in A[k]:
            bins.setdefault(color(t+(z,),k),set()).add(z)
        return bins.values()

    def move(a,w,c):
        S = {x for x in A[n+2] if x==h or edge(x,h) or edge(x,a)
             or not (r[x] & ~r[a] & mask(A[n+3]))}
        f = {}
        for x in (S&A[n-1])|{c}:
            ys = {y for z in A[n+1]-S if edge(z,w) and edge(x,z)
                  for u in A[n+2]-S if edge(u,z) for y in A[n]&S if edge(y,u)}
            yield len(ys)==1
            f[x] = ys.pop()
        yield f[h]==h and f[a]==a and f[c]!=c
        yield all(edge(f[x],f[y]) for x,y in product(f,repeat=2) if edge(x,y))

    for i in range(n):
        D,E = A[i:i+2]
        yield all(any(all(move(a,w,c)) for w,c in product(E,E) if edge(c,h)) for a in D)
        area = mask(z for z in A[n] if z<=max(D))
        rows = {r[z]&area for z in E if r[z]<2<<max(D)}
        for t in product(D,repeat=n):
            yield all(min(G) in E for k in range(n,2*n+1) for G in groups(t,k))
            yield all(min(G)<=max(E) for z in A[n-1] if z<=max(D) for G in groups(t[:-1]+(z,)))
            cells = [mask(G)&area for G in groups(t) if mask(G)&area]
            yield sum(all((v&s) in (0,s) for s in cells) for v in rows)==1<<len(cells)


def size(n):
    last = max(2*n,n+3)
    for m in count(n+1):
        for t in product(range(last+1),repeat=m-1):
            A = [{0}|{x+1 for x in range(m-1) if t[x]<=k} for k in range(last+1)]
            for r in product(*(range(1<<x) for x in range(m))):
                if all(rules(n,A,r)):
                    return m
