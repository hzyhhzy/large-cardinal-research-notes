"""Small fixed witnesses, no enumeration of entire graphs or second closures."""
from itertools import product
from crest import row, rules
from rail import row as without_fixed_index_test


def two():
    K = frozenset(range(12))-{5}
    low = frozenset(range(13))
    E = [frozenset(z for z in K if z<x) if x!=5 else frozenset({0}) for x in range(13)]
    E.append(low)
    D = {0,1,4,12}
    V = D|{2,6,8}
    second,third,first = {},{},set()
    for t,x in product(sorted(K&V),sorted(V)):
        y = ({6:8,8:9} if t==8 else {6:7}).get(x,x)
        if y not in third:
            third[y] = len(E)
            E.append(frozenset({y}))
        if (x,y) not in second:
            second[x,y] = len(E)
            E.append(frozenset({x,third[y]}))
        first.add(len(E))
        E.append(frozenset({t,second[x,y]}))
    w = len(E)
    E.append(frozenset(first))
    C = V|{13,w}
    L = frozenset(range(len(E)))
    for c in sorted(C):
        children = frozenset().union(*(E[v] for v in E[c]))
        for line in [L,L-E[c],children,L-children]:
            if line not in E:
                E.append(line)
    E = tuple(E)
    m = len(E)
    X = frozenset(range(m))
    A = [D,C,X,X,X]
    I = tuple(frozenset({x}) for x in range(m))
    B = {I,E}
    assert all(all(y<x for y in E[x]) for x in X)
    assert len(set(E[x] for x in C))==len(C)
    assert next(x-1 for x,line in enumerate(E) if len(line)<x)==4
    assert [Y & set(range(4)) for Y in A]==[set(range(i)) for i in (2,3,4,4,4)]
    assert {frozenset(),low}<={E[x] for x in C}
    assert max(C)==max(L) and max(D)==12 and 4 in K
    assert K==E[12] and all(E[x]=={y for y in K if y<x} for x in K)

    def cross(P,Q):
        return {(x,y):frozenset(z for z in X if x in P[z] and y in Q[z])
                for x,y in product(X,repeat=2)}

    def agree(P,Q,crossing,S):
        return tuple(X-((P[x]&Q[x]) ^ {y for y in X if crossing[x,y]&S}) for x in range(m))

    H = B.copy()
    cuts = {X} | {E[x] for x in C}
    for P,Q in product(B,repeat=2):
        edges = cross(P,Q)
        for x,y in product(low,repeat=2):
            if edges[x,y]:
                z = min(edges[x,y])
                assert z<=max(C) and (x not in D or y not in D or z in C)
        for S in cuts:
            H.add(agree(P,Q,edges,S))
    assert all(frozenset(x for x in L if x in P[x]) in E for P in H)

    # A[2]=X, so all bounds of the second contact check are automatic.
    assert all(row(2,A,E,B,0,low,K,6,w))
    assert not all(row(2,A,E,B,0,low,K,6,0))
    # Remove the only visible fixed index, leaving the entire path code alone.
    sparse = [D,C-{8},X,X,X]
    assert all(without_fixed_index_test(2,sparse,E,B,0,low,K,6,w))
    assert not all(row(2,sparse,E,B,0,low,K,6,w))
    return m,len(H)


if __name__ == "__main__":
    A = [{0,2,4},set(range(6)),set(range(6))]
    E = tuple(map(frozenset,[(),(0,),(0,1),(0,),(0,1,2),tuple(range(5))]))
    assert all(rules(1,A,E))
    assert not all(rules(1,A,E[:-1]+(frozenset({0,1}),)))
    print("n=1: sharp 6, broken copy rejected.")
    print("n=2: (size, first closure cardinality)",two())
