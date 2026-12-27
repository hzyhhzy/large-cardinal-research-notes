"""A fixed inner restriction and a new outer map at each larger cut."""
from itertools import product
import vault
import seal


def inside(A, E, w, s):
    T = A[-s-1]
    P = {(x,y):(x==y, y in E[x]) for x,y in product(T, repeat=2)}
    for i in range(s):
        M = T & E[w]
        T = A[-s-i-2]
        P = {(x,y):frozenset((P[z,x],P[z,y]) for z in M)
             for x,y in product(T, repeat=2)}
    return P


def test(n, A, E):
    rounds = []
    def keep(P,Q,V,U,c,E,Z,X):
        rounds.append((P,Q,V,U,c))
        return seal.choose(vault.jumps(P,Q,V,U,c), Q, E, Z, c, 1)
    if not all(vault.rules(n,A,E,keep)):
        return False
    h, Y, Z = max(A[0]), A[n-1], A[n]

    def cut(w):
        return len(E[w])==w and all(
            (len(E[y] & Z)>2 or not E[y] & Z <= E[w]) and
            all(not E[y] & Z <= E[x] for x in Y & E[w])
            for y in Y - E[w])

    def restrictions(r, s):
        P, _, V, U, c = rounds[r]
        Q = rounds[s][1]
        a = max(A[s])
        if not cut(a):
            return
        L = Y & E[a]
        Lcolor = inside(A,E,a,s)
        for b in A[s+1]:
            if b<=a or not cut(b):
                continue
            R = Z & E[b]
            Rcolor = inside(A,E,b,s)
            for values in product(R, repeat=len(L)):
                e = dict(zip(L, values))
                if e[c]!=h or e[h]<=a or any(e[x]!=x for x in L if x<c):
                    continue
                picked = {Q[x,e[x]] for x in L}
                if any(Q[x,y] in picked for x in L for y in R-{e[x]}):
                    continue
                if any(Lcolor[x,y]!=Rcolor[e[x],e[y]] for x,y in product(L,repeat=2)):
                    continue
                for f in vault.jumps(P,Q,V,U,c):
                    if f[c] <= max(A[s] & U):
                        continue
                    if all(E[f[w]] & Z == E[f[z]] & E[e[x]] & Z
                           for x in V if E[x] & Z <= E[c]
                           for w,z in product(V, repeat=2)
                           if E[w] & Z == E[z] & E[e[x]] & Z):
                        yield frozenset((x,e[x]) for x in V)
                        break

    last = min(n-2,n//2)
    return all(set.intersection(*(set(restrictions(r,s)) for s in range(r,last+1)))
               for r in range(1,last+1))


def size(n):
    return next(m for m,A,E in vault.tables(n) if test(n,A,E))
