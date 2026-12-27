"""One finite triangular graph and a family of partial operations."""
# REFUTED: no arbitrarily large certificates. See ../47-no-tower.zh-CN.md.
from itertools import count, product


def check(n,A,r,h,f):
    m = len(r)
    mask = lambda T:sum(1<<x for x in T)
    edge = lambda x,y:r[y]>>x & 1
    L = {m-1} | {x for x in A[-1] if edge(x,m-1)}
    if min(L)!=0 or h not in L&A[0] or h==0 or len(L)<n or not set(sorted(L)[:n])<=A[0]:
        return False
    if any(r[x]!=mask(L)%(1<<x) for x in L):
        return False
    S = set(range(h))
    K,W = S&L,{w for w in A[-1] if f(w,0,0,0)==0}
    d = [max(z for z in L if z<=x) for x in range(m)]
    c = {(w,p):min((x for x in K if x<f(w,p,0,x)<h),default=h) for w in W for p in K}

    def color(t,k,H=()):
        if H:
            w,a,b = H
            obs = ((x==y,edge(x,y),edge(x,a),p in K and q in K and p<b and f(w,p,q,x)==y)
                   for p,q,x,y in product(t,repeat=4))
        else:
            obs = ((x==y,edge(x,y),d[x]<d[y],f(w,p,q,x)==y)
                   for w,p,q,x,y in product(t,repeat=5))
        return tuple(obs),k<2*n and frozenset(color(t+(z,),k+1,H) for z in A[k+1] if not H or z<h)

    def groups(t,k=n):
        bins = {}
        for z in A[k]:
            bins.setdefault(color(t+(z,),k),set()).add(z)
        return bins.values()

    def serves(w,a):
        for p,q in product(K&A[n-1],repeat=2):
            for t in product(S&A[n-1],repeat=n):
                u = tuple(f(w,p,q,x) for x in t)
                if not set(u)<=S&A[n] or color(t,n,(w,a,p))!=color(u,n,(w,a,p)):
                    return False
        return True

    for i in range(n):
        D,E = A[i:i+2]
        O,B = D&K,D&W
        gap = min((x for x in L&D if x>min(L-D,default=m)),default=0)
        top = lambda R:max((x for x in R&L if x<gap),default=-1)
        if gap and top(A[n+1])<=top(A[n]):
            return False
        if len({r[x]&mask(E) for x in D})<len(D) or any(d[x] not in E for x in D):
            return False
        for x,y in product(D,repeat=2):
            if (d[x]<d[y]) != any(edge(z,y) and d[x]<=d[z] for z in E):
                return False
        if any(not any(serves(w,a) for w in W&E) for a in D):
            return False
        if any(c[w,p] not in K&E or c[w,p]<=p for w,p in product(B,O)):
            return False
        for w,p,q in product(B,O,O):
            if p<q and (c[w,p]>=c[w,q] or f(w,p,c[w,q],c[w,p])!=c[w,q]):
                return False
            for x in D&S:
                y = f(w,p,q,x)
                if y not in E&S or x in O and (x<c[w,p] and y!=x or x==c[w,p] and y<=x):
                    return False
                if any(f(w,p,z,y)!=y for z in O if z<q):
                    return False
        for w,v in product(B,repeat=2):
            if not any(u and all(c[t,p]<u and f(t,p,u,c[t,p])==u
                       for t in (w,v) for p in K&A[n-1] if p<u) for u in K&E):
                return False
        area = mask(z for z in A[n] if z<=max(D))
        rows = {r[z]&area for z in E if r[z]<2<<max(D)}
        for t in product(D,repeat=n):
            if any(min(G) not in E for k in range(n,2*n+1) for G in groups(t,k)):
                return False
            if any(min(G)>max(E) for z in A[n-1] if z<=max(D) for G in groups(t[:-1]+(z,))):
                return False
            cells = [mask(G)&area for G in groups(t) if mask(G)&area]
            if sum(all((v&s) in (0,s) for s in cells) for v in rows)!=1<<len(cells):
                return False
    return True


def size(n):
    for m in count(n+1):
        for t in product(range(2*n+1),repeat=m):
            A = [{x for x in range(m) if t[x]<=k} for k in range(2*n+1)]
            for r in product(*(range(1<<x) for x in range(m))):
                for v in product(range(m+1),repeat=m**4):
                    if any(check(n,A,r,h,lambda w,p,q,x:v[x+m*(q+m*(p+m*w))]) for h in A[0]):
                        return m
