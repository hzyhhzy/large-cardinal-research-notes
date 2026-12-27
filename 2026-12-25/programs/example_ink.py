"""Factorized checks of two explicit graphs, no full search."""
from itertools import product
from ink import rules, move


def two():
    D,C = {0,1,4},{0,1,2,4,5,6,7,8,9}
    U,L = set(range(5)),set(range(10))
    E = list(map(frozenset,[(),(0,),(0,1),(0,1,2),(0,1,2,3),(2,3),(0,1,2,3,4),(0,2),(1,4),(3,4)]))
    for k in range(64):
        r = frozenset(x for x in L if k >> min(x,5) & 1)
        if r not in E:
            E.append(r)
    X = set(range(len(E)))
    assert len(X)==64 and all(all(y<x for y in E[x]) for x in X)
    assert {frozenset(),frozenset(U)} <= {E[x] for x in C}
    assert len({E[x] for x in C}) == len(C)
    assert next(x-1 for x in X if len(E[x])<x)==4
    assert [sorted(W&set(range(4))) for W in [D,C,X]]==[[0,1],[0,1,2],[0,1,2,3]]
    P = {(x,y):(x==y,y in E[x]) for x,y in product(X,repeat=2)}
    for x,y in product(U,repeat=2):
        first = {(P[z,x],P[z,y]):z for z in sorted(X,reverse=True)}
        for t in first.values():
            assert t<=9 and (x not in D or y not in D or t in C),(x,y,t,E[t])
    mark = {z:frozenset(w for w in C if z in E[w]) for z in X}
    Q = {(x,y):frozenset((P[z,x],P[z,y],mark[z]) for z in X)
         for x,y in product(X,L)}
    cells = [{x for x in L if Q[x,x]==s} for s in {Q[y,y] for y in L}]
    assert len(cells)==6 and {5,6,7,8,9} in cells
    assert sum(all(not (r&s and s-r) for s in cells) for r in set(E))==2**len(cells)
    # A[2]=X. Second contact and high-row checks are therefore automatic.
    mark = {z:frozenset(w for w in X if z in E[w]) for z in X}
    R = {(x,y):frozenset((Q[z,x],Q[z,y],mark[z]) for z in X)
         for x,y in product(U,repeat=2)}
    assert len(set(R.values()))==25
    assert move(P,R,U&C,U,U&C)
    assert not move(P,R,U,U,U&C)
    assert all(rules(2,[D,C,X,X,X],E))
    return len(E),len(cells)


if __name__ == "__main__":
    A = [{0,2},set(range(5)),set(range(5))]
    E = tuple(map(frozenset,[(),(0,),(0,1),(1,),(0,1,2)]))
    assert all(rules(1,A,E))
    print("n=1: sharp 5")
    print("n=2: (size, first low diagonal color count)",two())
