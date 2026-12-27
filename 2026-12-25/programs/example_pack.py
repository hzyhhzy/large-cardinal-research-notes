"""Small fixed witnesses, no enumeration of entire graphs or second closures."""
from itertools import product
from pack import chain, rules


def two():
    K = frozenset(range(12))-{5}
    low = frozenset(range(13))
    E = [frozenset(z for z in K if z<x) if x!=5 else frozenset({0}) for x in range(13)]
    E.append(low)
    t = list(range(14,27))
    E.extend(frozenset({y}) for y in range(13))
    u = len(E)
    E.append(frozenset(t))

    def encode(G):
        start = len(E)
        for y in range(13):
            E.append(frozenset({t[y]} | {x for x in low if (x==y)^((x,y) in G)}))
        w = len(E)
        E.append(frozenset({13}|set(range(start,w))))
        return w

    fixed = {(x,x) for x in (0,1,2,4,12)}
    f = fixed | {(6,7),(7,8),(9,9),(10,10),(11,11)}
    r = fixed | {(6,9),(7,10),(9,11)}
    wf,wr = encode(f),encode(r)
    D,C = {0,1,4,12},{0,1,2,4,6,7,9,12,13,u,wf,wr}
    L = frozenset(range(len(E)))
    for c in sorted(C):
        children = frozenset().union(*(E[v] for v in E[c]))
        for row in [L,L-E[c],children,L-children]:
            if row not in E:
                E.append(row)
    E = tuple(E)
    m = len(E)
    X = frozenset(range(m))
    A = [D,C,X,X,X]
    I = tuple(frozenset({x}) for x in range(m))
    B = {I,E,(X,)*m}
    assert all(all(y<x for y in E[x]) for x in X)
    assert len(set(E[x] for x in C))==len(C)
    assert next(x-1 for x,row in enumerate(E) if len(row)<x)==4
    assert [Y & set(range(4)) for Y in A]==[set(range(i)) for i in (2,3,4,4,4)]
    assert {frozenset(),low}<={E[x] for x in C}
    assert max(C)==max(L) and max(D)==12 and 4 in K
    assert K==E[12] and all(E[x]=={y for y in K if y<x} for x in K)

    def cross(P,Q):
        return {(x,y):frozenset(z for z in X if x in P[z] and y in Q[z])
                for x,y in product(X,repeat=2)}

    def flip(crossing,Q,S):
        return tuple(Q[x] ^ frozenset(y for y in X if crossing[x,y] & (S | ({x}^{y})))
                     for x in range(m))

    H = B.copy()
    cuts = {X} | {E[x] for x in C}
    for P,Q in product(B,repeat=2):
        edges = cross(P,Q)
        for x,y in product(low,repeat=2):
            if edges[x,y]:
                z = min(edges[x,y])
                assert z<=max(C) and (x not in D or y not in D or z in C)
        for S in cuts:
            H.add(flip(edges,Q,S))
    assert all(frozenset(x for x in L if x in P[x]) in E for P in H)

    # All second-round hit bounds hold since A[2]=X. Only the
    # two specified graphs have to be built for the positive checks.
    def decode(w):
        G = flip(cross(E,E),E,E[w])
        assert G in H and E in H and u in A[2]
        return flip(cross(G,E),E,E[u])

    F,R = decode(wf),decode(wr)
    assert {(x,y) for x in low for y in F[x]&low}==f
    assert {(x,y) for x in low for y in R[x]&low}==r
    assert chain(2,B,{F,R},low&C,low,C,K)
    assert not chain(2,B,{R},low&C,low,C,K)
    return m,len(H)


if __name__ == "__main__":
    A = [{0,2,4},set(range(6)),set(range(6))]
    E = tuple(map(frozenset,[(),(0,),(0,1),(0,),(0,1,2),tuple(range(5))]))
    assert all(rules(1,A,E))
    assert not all(rules(1,A,E[:-1]+(frozenset({0,1}),)))
    print("n=1: sharp 6, broken copy rejected.")
    print("n=2: (size, first closure cardinality)",two())
