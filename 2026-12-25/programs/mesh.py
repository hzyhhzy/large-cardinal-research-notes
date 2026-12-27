"""Repeated Boolean matrix closure and local symmetries. Idealized search for n >= 1."""
from itertools import count, product


def rules(n,A,e,maps):
    X = range(len(e))
    bit = lambda x: 1 << x
    mask = lambda S: sum(map(bit,S))
    b = next((x-1 for x in X if e[x] != bit(x)-1),len(e)-1)
    Z = mask(A[n])
    age = [next(i for i,D in enumerate(A) if x in D) for x in X]
    yield b in A[0] and len({e[x]&Z for x in A[n-1]})==len(A[n-1])
    low = [len(D.intersection(range(b))) for D in A]
    yield low[0]>=n and all(set(range(k))<=D for D,k in zip(A,low))

    B = {e}
    for i,f in enumerate(maps):
        D,C = A[i:i+2]
        a,c = max(D),max(C)
        U = {x for x in A[n] if x<=a}
        V = U & A[n-1]
        yield low[i]<low[i+1]
        yield all((e[x]&Z)>>(a+1) for x in A[n-1] if x>c)
        yield all(f[x] in A[n] for x in V)
        yield any(f[x]!=x for x in C if x<=max(A[0]))
        rows = {e[x]&Z for x in C if e[x]<bit(a+1)}
        for P in B:
            yield mask(x for x in U if P[x]&bit(x)) in rows
            yield all(P[f[x]]&bit(f[y]) for x,y in product(V,repeat=2) if P[x]&bit(y))

        T = mask(A[2*n-i])
        H = B | {tuple(map(bit,f))}
        for x in D:
            H.add(tuple(bit(x) if x==y else 0 for y in X))
        for P,Q in product(B,repeat=2):
            H.add(tuple(mask(X) ^ (P[x]&Q[x]) for x in X))
            H.add(tuple(mask(y for y in X if P[x]&Q[y]&T) for x in X))
            for x,y in product(A[n],repeat=2):
                v = P[x]&Q[y]&T
                if v:
                    t = (v & -v).bit_length()-1
                    yield t<=c or max(x,y)>a
                    yield age[t]<=1+max(i,age[x],age[y])
        B = H


def size(n):
    for m in count(n+1):
        for times in product(range(2*n+1),repeat=m-1):
            A = [{0}|{x+1 for x in range(m-1) if times[x]<=i} for i in range(2*n+1)]
            for e in product(*(range(1<<x) for x in range(m))):
                for flat in product(range(m),repeat=m*n):
                    fs = [flat[m*i:m*(i+1)] for i in range(n)]
                    if all(rules(n,A,e,fs)):
                        return m
