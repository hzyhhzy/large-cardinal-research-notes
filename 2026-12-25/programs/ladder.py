"""Flip edges and request later moves along a distinguished clique. Idealized minimum search for n >= 1."""
from itertools import count, product


def ladder(n,A,K,b,h,B,R):
    yield h in R[h]
    for i in range(n-1):
        L = set(range(max(A[i])+1))
        U,V = L & A[n],L & A[n-1]

        def extends(c,q):
            def fits(F):
                return (all(F[x]&U for x in V) and
                        all(x in F[x] for x in K&V if x<c) and
                        all(F[y]&U <= P[u] for P in B[i] for x in V for y in P[x]&V for u in F[x]&U))
            for k in range(i,n-1):
                for u in K&A[k]:
                    if u<q:
                        yield any(fits(F) and any(u<v<q for v in F[c]&K&A[k+1]) for F in B[k+2])

        for r,p,q in product(K&A[i],repeat=3):
            if r<p and q in R[p]:
                yield any(b<c<q and all(extends(c,q)) for c in R[r]&K&A[i+1])


def rules(n,A,E):
    X = frozenset(range(len(E)))
    b = next((x-1 for x,row in enumerate(E) if len(row)<x),len(E)-1)
    Z = A[n]
    low = [D & set(range(b)) for D in A]
    yield b in A[0] and len(low[0])>=n and all(D==set(range(len(D))) for D in low)
    yield len({E[x]&Z for x in A[n-1]})==len(A[n-1])
    age = {x:min(i for i,D in enumerate(A) if x in D) for x in X}

    h = max(A[0])
    K = E[h] | {h}
    yield h>b and b in K and all(E[x]&Z=={y for y in K&Z if y<x} for x in K&A[n-1])
    B = {E,tuple(frozenset({x}) for x in range(len(E))),(X,)*len(E)}
    stages = [B]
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
        B = H
        stages.append(B)
    if n>=2:
        yield any(all(ladder(n,A,K,b,h,stages,R)) for R in stages[2])


def size(n):
    for m in count(2*n+1):
        for ages in product(range(2*n+1),repeat=m):
            A = [{x for x in range(m) if ages[x]<=i} for i in range(2*n+1)]
            for rows in product(*(range(1<<x) for x in range(m))):
                E = tuple(frozenset(y for y in range(x) if rows[x]>>y&1) for x in range(m))
                if all(rules(n,A,E)):
                    return m
