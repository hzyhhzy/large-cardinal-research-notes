"""One map for each old point. Every downward edge couples two maps."""
from itertools import product
import vault
import seal


def select(P, Q, V, U, c, E, Z, X, cover=None):
    if not seal.choose(vault.jumps(P,Q,V,U,c), Q, E, Z, c, 1):
        return False
    return c not in X or vector(P,Q,V,U,c,E,Z,X,cover)


def vector(P, Q, V, U, c, E, Z, X, cover=None):
    rows = {E[t] & Z:t for t in V}
    def point(*xs):
        return rows.get(frozenset(xs))

    tag = {(a,x):point(point(a), point(a,x)) for a in X for x in X}
    if None in tag.values():
        return False

    for values in product(U, repeat=len(tag)):
        f = dict(zip(tag, values))
        if any(f[a,c] <= c for a in X) or any(f[a,x] != x for a,x in f if x<c):
            continue
        colors = {Q[tag[k], f[k]] for k in f}
        if any(Q[tag[k], y] in colors for k in f for y in U - {f[k]}):
            continue
        if any(P[x,y] != P[f[a,x],f[a,y]] for a,x,y in product(X, repeat=3)):
            continue
        if all(f[a, f[b,x]] == f[b,x]
               for b in X for a in E[b] & X
               for x in X if E[x] & Z <= E[c] and f[b,x] in X) and (not cover or cover(f)):
            return True
    return False


def size(n):
    return vault.size(n, select)
