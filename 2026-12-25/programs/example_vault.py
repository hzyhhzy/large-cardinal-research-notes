"""Finite certificates. The 257-vertex check projects the final colors."""
from itertools import product
from vault import rules
from seal import choose
import strand


def two():
    D = {0, 1, 4, 8}
    E = list(map(frozenset, [(), (0,), (0,1), (0,1,2), range(4),
                             (2,), range(6), range(6), range(8)]))
    cells = [{0}, {1}, {2}, {3}, {4,5}, {6,7}, {8}, set(range(9,129))]
    for bits in range(256):
        r = frozenset().union(*(s for j, s in enumerate(cells) if bits >> j & 1))
        if r not in E:
            E.append(r)
    E[9:128] = sorted(E[9:128], key=lambda row: max(row, default=-1)<=6)
    X, H = set(range(len(E))), set(range(8))
    L = set(range(129))
    C = D | {2,5,6} | {x for x in L-H-{8} if max(E[x], default=-1)>6}
    assert len(X)==257 and all(all(y<x for y in E[x]) for x in X)
    assert max(C)==128 and max(C & H)==6 and E[8]==H
    assert [A & set(range(4)) for A in [D,C,X]]==[set(range(i)) for i in (2,3,4)]
    assert next(x-1 for x,r in enumerate(E) if len(r)<x)==4
    assert len({E[x] for x in C})==len(C)
    assert E[4]==set(range(4)) and E[6]==set(range(6))
    assert all(max(E[x])>4 for x in C if x>6)
    assert all(max(E[x])>6 for x in C if x>7)
    assert {E[x] for x in C} >= {frozenset(),frozenset(range(9))}
    assert all(E[x]<=L for x in X)
    P = {(x,y):(x==y,y in E[x]) for x,y in product(X, repeat=2)}
    for x,y in product(X, repeat=2):
        if max(x,y)>8 and (x not in D or y not in D):
            continue
        first = {(P[z,x],P[z,y]):z for z in sorted(X, reverse=True)}
        for t in first.values():
            assert max(x,y)>8 or t<=128, (x,y,t,E[t])
            assert max(x,y)>4 or t<=6 or t>=8, (x,y,t,E[t])
            assert x not in D or y not in D or t in C, (x,y,t,E[t])
    mark = {z:frozenset(w for w in C if z in E[w]) for z in X}
    diag = {x:frozenset((P[z,x],mark[z]) for z in X) for x in L}
    assert {frozenset(x for x in L if diag[x]==v) for v in set(diag.values())} == set(map(frozenset,cells))
    assert sum(all(not (r&s and s-r) for s in cells) for r in set(E)) == 256
    # The second first-witness tests are automatic since A[2]=X,
    # the low endpoint is then 7, and every z<8 already satisfies z<=7.
    V = C & H
    f = {x:7 if x==6 else x for x in V}
    assert all(P[x,y]==P[f[x],f[y]] for x,y in product(V,repeat=2))
    assert all(f[x]==x for x in V if x<6) and f[6]>6
    assert {P[z,6] for z in H if z<f[6]} == {P[z,6] for z in H}
    # The final color recovers equality and both endpoint marks.
    mark = {z:frozenset(w for w in X if z in E[w]) for z in X}
    key = lambda x,y:(x==y,mark[x],mark[y])
    chosen = {key(x,f[x]) for x in V}
    assert all(key(x,y) not in chosen for x in V for y in H-{f[x]})
    Q = {(x,y):key(x,y) for x,y in product(H, repeat=2)}
    assert all(choose([f], Q, E, X, 6, r) for r in (1, 2, 5))
    assert strand.select(P, Q, V, H, 6, E, X, H & D)
    return len(X)


if __name__ == '__main__':
    X = set(range(6))
    E = tuple(map(frozenset, [(), (0,), (0,1), (0,), range(4), range(5)]))
    assert all(rules(1,[{0,2,4},X,X],E))
    print("n=1: 6")
    print("n=2:",two())
