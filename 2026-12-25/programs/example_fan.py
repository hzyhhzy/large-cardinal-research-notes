"""Two explicit certificates. The second checks a factorized last round."""
from itertools import product
from fan import moves, rules


def two():
    base = [(),(0,),(0,1),(0,1,2),(0,1,2,3),
            (0,),(0,1,2,3,4),(2,),(3,),(4,),
            (0,5),(1,7),(2,8),(4,9),(10,11,12,13)]
    E = list(map(frozenset,base))
    D,C = {0,1,4},{0,1,2,4,6,14}
    traces = [frozenset(range(15))]
    for c in sorted(C):
        traces.extend((E[c],frozenset({c}),frozenset().union(*(E[u] for u in E[c]))))
    for row in traces:
        if row not in E:
            E.append(row)
    E = tuple(E)
    m = len(E)
    X = frozenset(range(m))
    A = [D,C,X,X,X]
    I = tuple(frozenset({x}) for x in range(m))
    B = {I,E,(X,)*m}
    assert len(set(E[x] for x in C))==len(C)
    assert next(x-1 for x,row in enumerate(E) if len(row)<x)==4
    assert [Y & set(range(4)) for Y in A]==[set(range(i)) for i in (2,3,4,4,4)]
    assert {frozenset(),frozenset(range(5))}<={E[x] for x in C}
    assert max(C)==14 and max(D)==4

    def cross(P,Q):
        return {(x,y):frozenset(z for z in X if x in P[z] and y in Q[z])
                for x,y in product(X,repeat=2)}

    def fork(crossing,R,S):
        return tuple(frozenset(y for y in X-R[x] if crossing[x,y]&S) for x in range(m))

    # All rows of age two are in the final cut. Every check of a second-round
    # contact age and bound is automatic. Only its diagonal copies need work.
    H = B.copy()
    cuts = {P[x] for P in B for x in C}
    U = frozenset(range(5))
    for P,Q in product(B,repeat=2):
        edges = cross(P,Q)
        for x,y in product(U,repeat=2):
            if edges[x,y]:
                t = min(edges[x,y])
                assert t<=14 and (x not in D or y not in D or t in C)
        for R,S in product(B,cuts):
            H.add(fork(edges,R,S))
    assert all(frozenset(x for x in range(15) if x in P[x]) in E for P in H)
    G = fork(cross(E,E),I,E[14])
    O = tuple(frozenset() for x in X)
    assert G in H and O in H
    F = fork(cross(G,E),O,X)
    assert moves(F,B,U&C,U,C,4)
    assert [F[x]&U for x in (0,1,2,4)]==[{0},{2},{3},{4}]
    return m,len(H)


if __name__ == "__main__":
    A = [{0,2},set(range(5)),set(range(5))]
    E = tuple(map(frozenset,[(),(0,),(0,1),(1,),(0,1,2)]))
    assert all(rules(1,A,E))
    assert not all(rules(1,A,E[:-1]+(frozenset({0,1}),)))
    print("n=1: sharp 5. With one bit erased, rejected.")
    print("n=2: (size, first closure cardinality)",two())
