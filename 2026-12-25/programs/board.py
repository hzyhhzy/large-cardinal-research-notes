"""Finite Boolean matrices. Idealized minimum search, n >= 1."""
from itertools import count, product


def rules(n,A,B,e):
    m = len(e)
    bit = lambda x: 1 << x
    mask = lambda X: sum(map(bit,X))
    I = tuple(map(bit,range(m)))
    b = next((x-1 for x in range(m) if e[x] != bit(x)-1),m-1)
    Z = mask(A[n])
    yield {I,e} <= B[0] and b in A[0]
    yield len({e[x]&Z for x in A[n-1]})==len(A[n-1])
    low = [len(X.intersection(range(b))) for X in A]
    yield low[0]>=n and all(set(range(k))<=X for X,k in zip(A,low))

    def shift(F,a,C):
        f = {}
        for x in A[n-1]:
            if x<=a:
                y = F[x]&Z
                if y.bit_count()!=1:
                    return False
                f[x] = y.bit_length()-1
        if not any(F[x] & mask(C) & ~bit(x) for x in C if x<=max(A[0])):
            return False
        return all(P[f[x]] & bit(f[y]) for P in B[i] for x,y in product(f,repeat=2)
                   if P[x] & bit(y))

    for i in range(n):
        D,C = A[i:i+2]
        a,c = max(D),max(C)
        yield low[i]<low[i+1]
        yield all((e[x]&Z)>>(a+1) for x in A[n-1] if x>c)
        U = {x for x in A[n] if x<=a}
        rows = {e[x]&Z for x in C if e[x]<bit(a+1)}
        lib = {tuple(P[x]&Z for x in A[n]) for P in B[i+1]}
        for x in D:
            yield tuple(bit(x) if x==y else 0 for y in A[n]) in lib
        for P in B[i]:
            yield mask(x for x in U if P[x]&bit(x)) in rows
        for P,Q in product(B[i],repeat=2):
            yield tuple(Z & ~(P[x]&Q[x]) for x in A[n]) in lib
            yield tuple(mask(y for y in A[n] if P[x]&Q[y]) for x in A[n]) in lib
            for x,y in product(U,repeat=2):
                v = P[x]&Q[y]
                if v:
                    t = (v & -v).bit_length()-1
                    yield t<=c and (x not in D or y not in D or t in C)
        yield any(shift(F,a,C) for F in B[i+1])


def size(n):
    for m in count(n+1):
        for times in product(range(n+2),repeat=2*m):
            A = [{x for x in range(m) if times[x]<=i} for i in range(n+2)]
            for flat in product(range(1<<m),repeat=m*m):
                L = [flat[m*x:m*(x+1)] for x in range(m)]
                B = [{P for x,P in enumerate(L) if times[m+x]<=i} for i in range(n+1)]
                for e in B[0]:
                    if all(r<1<<x for x,r in enumerate(e)) and all(rules(n,A,B,e)):
                        return m
