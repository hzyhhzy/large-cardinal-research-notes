"""Direct n=1 and factorized n=2 checks. No search."""
from itertools import product
from bands import moves, rules


def two():
    E = list(map(frozenset,[(),(0,),(0,1),(0,1,2),(0,1,2,3),
        (0,),(0,1,2,3,4),(1,),(2,),(3,),(4,),
        (5,),(7,1),(8,1,2),(9,2),(10,),(6,11,12,13,14,15),(5,7,8,9,10)]))
    D,C = {0,1,4},{0,1,2,4,6,16,17}
    L = frozenset(range(18))
    for c in sorted(C):
        children = frozenset().union(*(E[u] for u in E[c]))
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
    assert {frozenset(),frozenset(range(5))}<={E[x] for x in C}
    assert max(C)==17 and max(D)==4

    def cross(P,Q):
        return {(x,y):frozenset(z for z in X if x in P[z] and y in Q[z])
                for x,y in product(X,repeat=2)}

    def flip(crossing,Q,S):
        return tuple(Q[x] ^ frozenset(y for y in X if crossing[x,y] & (S | ({x}^{y})))
                     for x in range(m))

    # Second-round first hits automatically belong to A[2] and are <= max(A[2]).
    # Check all first-round graphs and one particular second-round graph.
    H = B.copy()
    cuts = {X} | {E[x] for x in C}
    U = frozenset(range(5))
    for P,Q in product(B,repeat=2):
        edges = cross(P,Q)
        for x,y in product(U,repeat=2):
            if edges[x,y]:
                t = min(edges[x,y])
                assert t<=17 and (x not in D or y not in D or t in C)
        for S in cuts:
            H.add(flip(edges,Q,S))
    assert all(frozenset(x for x in L if x in P[x]) in E for P in H)
    K = flip(cross(E,E),E,E[16])
    assert K in H
    F = flip(cross(K,E),E,E[17])
    assert moves(F,B,U&C,U,C,-1,4)
    assert not moves(F,B,U&C,U,C,1,4)
    assert [F[x]&U for x in (0,1,2,4)]==[{0},{2},{3},{4}]
    return m,len(H)


if __name__ == "__main__":
    A = [{0,2},set(range(5)),set(range(5))]
    E = tuple(map(frozenset,[(),(0,),(0,1),(1,),(0,1,2)]))
    assert all(rules(1,A,E))
    assert not all(rules(1,A,E[:-1]+(frozenset({0,1}),)))
    print("n=1: sharp 5. With one bit erased, rejected.")
    print("n=2: (size, first closure cardinality)",two())
