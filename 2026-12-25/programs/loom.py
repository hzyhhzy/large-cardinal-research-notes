"""A finite set of points, earlier neighbours, and one partial operation."""
# REFUTED: no arbitrarily large certificates. See ../47-no-tower.zh-CN.md.
from itertools import count, product


def check(n, A, R, f):
    m = len(R)
    L = R[-1] | {m-1}
    if len(L)<n or not set(sorted(L)[:n]) <= A[0]:
        return False
    if any(R[x] != {y for y in L if y<x} for x in L):
        return False
    c = {p:min((x for x in L if x < f(p,min(L),x) < m), default=m) for p in L}

    def color(t,k,h=m):
        obs = tuple((x==y, x in R[y], x in L and y in L and x<h and f(x,y,z)==v)
                    for x,y,z,v in product(t,repeat=4))
        return obs, k<2*n and frozenset(color(t+(z,),k+1,h) for z in A[k+1])

    def groups(t,k=n):
        g = {}
        for z in A[k]:
            g.setdefault(color(t+(z,),k),set()).add(z)
        return g.values()

    for i in range(n):
        D,E = A[i:i+2]
        O,a,u = D&L,max(D),max(E)
        if u not in L or u<=a or len({R[x]&E for x in D})<len(D):
            return False
        gap = min((x for x in O if x>min(L-D,default=m)), default=0)
        top = lambda B:max((x for x in B&L if x<gap), default=-1)
        if gap and top(A[n+1])<=top(A[n]):
            return False
        if any(not any(y>a for y in A[n]&R[z]) for z in A[n-1] if z>=u):
            return False
        if any(c[p]>=u or f(p,u,c[p])!=u for p in L&A[n-1] if p<u):
            return False
        if any(c[p] not in E or c[p]<=p for p in O):
            return False
        for p,q in product(O,repeat=2):
            if p<q and (c[p]>=c[q] or f(p,c[q],c[p])!=c[q]):
                return False
            for x in D:
                y = f(p,q,x)
                if y not in E or x in O and (x<c[p] and y!=x or x==c[p] and y<=x):
                    return False
                if any(f(p,z,y)!=y for z in O if z<q):
                    return False
        I = {z for z in A[n] if z<=a}
        rows = {R[x]&I for x in E if max(R[x],default=-1)<=a}
        for t in product(D,repeat=n+1):
            if any(color(t,n,p)!=color(tuple(f(p,q,x) for x in t),n,p) for p,q in product(O,repeat=2)):
                return False
            if any(min(G) not in E for k in range(n,2*n+1) for G in groups(t,k)):
                return False
            if any(min(G)>=u for z in A[n-1] if z<u for G in groups(t[:-1]+(z,))):
                return False
            parts = [frozenset(G&I) for G in groups(t) if G&I]
            if any(frozenset().union(*V) not in rows for V in subsets(parts)):
                return False
    return True


def subsets(S):
    return (frozenset(x for x,b in zip(S,bits) if b) for bits in product((0,1),repeat=len(S)))


def size(n):
    for m in count(n+1):
        for t in product(range(2*n+1),repeat=m):
            A = [frozenset(x for x in range(m) if t[x]<=k) for k in range(2*n+1)]
            for R in product(*(subsets(range(x)) for x in range(m))):
                for v in product(range(m+1),repeat=m**3):
                    if check(n,A,R,lambda x,y,z:v[z+m*(y+m*x)]):
                        return m
