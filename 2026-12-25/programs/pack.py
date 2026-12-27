"""A finite chain of moving graphs. Idealized minimum search for n >= 1."""
from itertools import count, product


def chain(n,B,H,V,U,C,K):
    def fits(G,c):
        return (all(G[x]&U for x in V) and
                all(x in G[x] for x in K&V if x<c) and any(y>c for y in G[c]&K&C) and
                all(G[y]&U <= P[u] for P in B for x in V for y in P[x]&V for u in G[x]&U))

    for c in K&C:
        pool = [G for G in H if fits(G,c)]
        for row in product(pool,repeat=n):
            if all(y in F[y] for j,G in enumerate(row) for F in row[:j] for x in V for y in G[x]&U):
                return True
    return False


def rules(n,A,E):
    X = frozenset(range(len(E)))
    b = next((x-1 for x,row in enumerate(E) if len(row)<x),len(E)-1)
    Z = A[n]
    low = [D & set(range(b)) for D in A]
    yield b in A[0] and len(low[0])>=n and all(D==set(range(len(D))) for D in low)
    yield len({E[x]&Z for x in A[n-1]})==len(A[n-1])
    age = {x:min(i for i,D in enumerate(A) if x in D) for x in X}

    h = max(A[0])
    K = E[h]
    yield b in K and all(E[x]&Z=={y for y in K&Z if y<x} for x in K&A[n-1])
    B = {E,tuple(frozenset({x}) for x in range(len(E))),(X,)*len(E)}
    for i in range(n):
        D,C,T = A[i],A[i+1],A[2*n-i]
        a,c = max(D),max(C)
        L = set(range(a+1))
        yield low[i]<low[i+1] and all((E[x]&Z)-L for x in A[n-1] if x>c)
        rows = {E[x]&Z for x in C if E[x]<=L}
        yield all({x for x in Z&L if x in P[x]} in rows for P in B)

        H = B.copy()
        cuts = {frozenset(T)} | {E[x]&T for x in C}
        for P,Q in product(B,repeat=2):
            cross = {(x,y):frozenset(z for z in T if x in P[z] and y in Q[z]) for x,y in product(X,repeat=2)}
            for x,y in product(Z,repeat=2):
                if cross[x,y]:
                    t = min(cross[x,y])
                    yield (max(x,y)>a or t<=c) and age[t]<=1+max(i,age[x],age[y])
            for S in cuts:
                H.add(tuple(Q[x] ^ frozenset(y for y in X if cross[x,y] & (S | ({x}^{y})))
                            for x in range(len(E))))
        if i:
            yield chain(n,old,H,V,U,A[i],K)
        old,V,U = B,L & A[n-1],L & Z
        B = H


def size(n):
    for m in count(2*n+1):
        for ages in product(range(2*n+1),repeat=m):
            A = [{x for x in range(m) if ages[x]<=i} for i in range(2*n+1)]
            for rows in product(*(range(1<<x) for x in range(m))):
                E = tuple(frozenset(y for y in range(x) if rows[x]>>y&1) for x in range(m))
                if all(rules(n,A,E)):
                    return m
