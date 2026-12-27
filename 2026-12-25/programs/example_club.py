"""A sharp 256-point witness. Only the needed color entries are evaluated."""
from itertools import product
from club import rules


def two():
    D = {0,1,4,8}
    C = D | {2,5} | set(range(9,128))
    U,L,X = set(range(9)),set(range(128)),set(range(256))
    E = list(map(frozenset,[(),(0,),(0,1),(0,1,2),(0,1,2,3),(0,1,4),
                            (0,1,2,3,4),(0,1,6),(0,1,2,3,4,6)]))
    cells = [{x} for x in (0,1,2,3,4,6)] + [{5,7,8},set(range(9,128))]
    for k in range(256):
        r = frozenset().union(*(v for j,v in enumerate(cells) if k>>j&1))
        if r not in E:
            E.append(r)
    K = E[8]
    assert len(E)==len(set(E))==256
    assert all(all(y<x for y in E[x]) for x in X)
    assert next(x-1 for x,row in enumerate(E) if len(row)<x)==4
    assert all(E[x]=={y for y in K if y<x} for x in K)
    assert [Y & set(range(4)) for Y in (D,C,X)]==[set(range(i)) for i in (2,3,4)]
    assert max(D)==8 and 4 in D&K and max(C)==127
    assert {frozenset(),frozenset(U)}<={E[x] for x in C}
    P = {(x,y):(x==y,y in E[x]) for x,y in product(X,repeat=2)}
    for x,y in product(U,repeat=2):
        first = {(P[z,x],P[z,y]):z for z in sorted(X,reverse=True)}
        for t in first.values():
            assert t<=127 and (x not in D or y not in D or t in C),(x,y,t,E[t])
    mark = {z:frozenset(w for w in C if z in E[w]) for z in X}
    diag = {x:frozenset((P[z,x],mark[z]) for z in X) for x in L}
    assert {frozenset(x for x in L if diag[x]==v) for v in set(diag.values())}==set(map(frozenset,cells))
    assert sum(all(not (r&s and s-r) for s in cells) for r in set(E))==256
    assert all(r<=L for r in E)
    # A[2]=X. Bounds of the second contact check hold automatically.
    # Every second-color record projects to this smaller signature, since
    # P_1(z,x) remembers P_0(x,z) and the second mark is given explicitly.
    mark = {z:frozenset(w for w in X if z in E[w]) for z in X}
    reduced = {(x,y):frozenset((P[x,z],P[y,z],mark[z]) for z in X)
               for x,y in product(U,repeat=2)}
    assert len(set(reduced.values()))==len(U)**2
    V = U&C
    f = {x:{4:6,5:7}.get(x,x) for x in V}
    assert all(P[x,y]==P[f[x],f[y]] for x,y in product(V,repeat=2))
    c = min(x for x in K&V if f[x]!=x)
    assert c==4 and f[c] in K and f[c]>c
    for r in D:
        H = E[r]&K
        if max(H,default=-1)>=max(C&K):
            assert r==8 and all(any(x<y<c for y in H) for x in V&K if x<c)
    return len(E),len(cells)


if __name__ == "__main__":
    A = [{0,2,4},set(range(6)),set(range(6))]
    E = tuple(map(frozenset,[(),(0,),(0,1),(0,),(0,1,2),tuple(range(5))]))
    assert all(rules(1,A,E))
    print("n=1: sharp 6")
    print("n=2: (size, low diagonal colors)",two())
