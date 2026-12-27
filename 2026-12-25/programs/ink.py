"""One color refinement of a directed graph. Minimum search for n >= 1."""
from itertools import count, product


def move(P,Q,V,U,W):
    for images in product(U,repeat=len(V)):
        f = dict(zip(V,images))
        colors = {Q[x,f[x]] for x in V}
        if (any(f[x]!=x for x in W) and
            all(P[x,y]==P[f[x],f[y]] for x,y in product(V,repeat=2)) and
            all(Q[x,y] not in colors for x in V for y in U-{f[x]})):
            return True
    return False


def rules(n,A,E):
    b = next((x-1 for x,row in enumerate(E) if len(row)<x),len(E)-1)
    Y,Z = A[n-1],A[n]
    low = [D & set(range(b)) for D in A]
    yield b in A[0] and len(low[0])>=n and all(D==set(range(len(D))) for D in low)
    yield len({E[x]&Z for x in Y})==len(Y)
    age = {x:min(i for i,D in enumerate(A) if x in D) for x in A[-1]}
    P = {(x,y):(x==y,y in E[x]) for x,y in product(A[-1],repeat=2)}
    for i in range(n):
        C,T = A[i+1],A[2*n-i]
        a,c = max(A[i]),max(C)
        L = set(range(a+1))
        U = L&Z
        yield low[i]<low[i+1] and all((E[x]&Z)-L for x in Y if x>c)
        cells = [{x for x in U if P[x,x]==v} for v in {P[y,y] for y in U}]
        rows = {E[x]&Z for x in C if E[x]<=L}
        yield sum(all(not (r&s and s-r) for s in cells) for r in rows)==2**len(cells)

        mark = {z:frozenset(w for w in C if z in E[w]) for z in T}
        Q = {}
        for x,y in product(A[2*n-i-1],repeat=2):
            Q[x,y] = frozenset((P[z,x],P[z,y],mark[z]) for z in T)
            if x in Z and y in Z:
                first = {(P[z,x],P[z,y]):z for z in sorted(T,reverse=True)}
                for t in first.values():
                    yield (max(x,y)>a or t<=c) and age[t]<=1+max(i,age[x],age[y])
        if i:
            yield move(old,Q,*region)
        old,P = P,Q
        region = (L&Y,U,C&set(range(max(A[0])+1)))


def size(n):
    for m in count(2*n+1):
        for ages in product(range(2*n+1),repeat=m):
            A = [{x for x in range(m) if ages[x]<=i} for i in range(2*n+1)]
            for rows in product(*(range(1<<x) for x in range(m))):
                E = tuple(frozenset(y for y in range(x) if rows[x]>>y&1) for x in range(m))
                if all(rules(n,A,E)):
                    return m
