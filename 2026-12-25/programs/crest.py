"""A chain with recurring fixed indices. Idealized minimum search for n >= 1."""
from itertools import count, product


def row(n,A,E,B,i,L,K,c,w):
    for k in range(i+1,n):
        D,C = A[k]&L,A[k+1]
        f = {}
        for t,x in product(K&D,D):
            out = {y for z in E[w]&C if t in E[z]
                     for u in (E[z]&C)-L if x in E[u]
                     for v in (E[u]&C)-L for y in E[v]&L&C}
            yield len(out)==1
            f[t,x] = out.pop()
        for t in K&D:
            yield f[t,c] in K and f[t,c]>c
            yield all(f[t,x]==x for x in K&D if x<c)
            yield all(f[t,y] in P[f[t,x]] for P in B for x in D for y in P[x]&D)
            yield all(f[s,f[t,x]]==f[t,x] for s in K&D if s<t for x in D if f[t,x] in D)
        for r in A[k-1]:
            H = E[r]&K
            yield any(all(y<t for y in H&A[n]) or f[t,c]==t and
                      all(any(x<y<t for y in H&A[q+1]) for q in range(k,n)
                          for x in K&A[q] if x<t) for t in K&D)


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
    B = {E,tuple(frozenset({x}) for x in range(len(E)))}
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
                H.add(tuple(frozenset(y for y in X if (y in P[x]&Q[x]) == bool(cross[x,y]&S)) for x in range(len(E))))
        if i+1<n:
            yield any(all(row(n,A,E,B,i,L,K,r,w)) for r,w in product(K&C,C))
        B = H


def size(n):
    for m in count(2*n+1):
        for ages in product(range(2*n+1),repeat=m):
            A = [{x for x in range(m) if ages[x]<=i} for i in range(2*n+1)]
            for rows in product(*(range(1<<x) for x in range(m))):
                E = tuple(frozenset(y for y in range(x) if rows[x]>>y&1) for x in range(m))
                if all(rules(n,A,E)):
                    return m
