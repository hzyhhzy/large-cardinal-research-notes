"""Finite triangle and Boolean matrix closure, n >= 1. Idealized minimum search."""
from itertools import count, product


def rules(n,A,E):
    X = range(len(E))
    Z = A[n]
    age = [next(i for i,D in enumerate(A) if x in D) for x in X]
    b = next((x-1 for x in X if len(E[x])<x),len(E)-1)
    low = [len(D & set(range(b))) for D in A]
    yield b in A[0] and low[0]>=n and all(set(range(k))<=D for D,k in zip(A,low))
    yield len({E[x]&Z for x in A[n-1]})==len(A[n-1])

    B = {E}
    for i in range(n):
        D,C,T = A[i],A[i+1],A[2*n-i]
        a,c = max(D),max(C)
        L = frozenset(range(a+1))
        U,V = L & Z,L & A[n-1]
        yield low[i]<low[i+1] and all((E[x]&Z)-L for x in A[n-1] if x>c)
        rows = {E[x]&Z for x in C if E[x]<=L}
        yield all({x for x in U if x in P[x]} in rows for P in B)

        def paths(w):
            links = [(E[s]&L,E[t]&L) for s in E[w]&T for t in (E[s]&T)-L]
            return tuple(frozenset().union(*(q for p,q in links if x in p)) for x in X)

        def moves(F):
            return (all(F[x]&U for x in V) and
                    any((F[x]&C)-{x} for x in C if x<=max(A[0])) and
                    all(F[y]&U <= P[u] for P in B for x in V for y in P[x]&V for u in F[x]&U))

        F = {paths(w) for w in C}
        yield any(map(moves,F))
        H = B | F | {tuple(frozenset({x}&{y}) for y in X) for x in D}
        for P,Q in product(B,repeat=2):
            H.add(tuple(frozenset(X)-(p&q) for p,q in zip(P,Q)))
            H.add(tuple(frozenset(y for y in X if p&Q[y]&T) for p in P))
            for x,y in product(Z,repeat=2):
                if v:=P[x]&Q[y]&T:
                    t = min(v)
                    yield (max(x,y)>a or t<=c) and age[t]<=1+max(i,age[x],age[y])
        B = H


def size(n):
    for m in count(2*n+1):
        for ages in product(range(2*n+1),repeat=m):
            A = [{x for x in range(m) if ages[x]<=i} for i in range(2*n+1)]
            for rows in product(*(range(1<<x) for x in range(m))):
                E = tuple(frozenset(y for y in range(x) if rows[x]>>y&1) for x in range(m))
                if all(rules(n,A,E)):
                    return m
