"""The same column test with a finite row of mutually constrained maps."""
from itertools import product
import vault


def choose(pool, Q, E, Z, c, length):
    maps = []
    for f in pool:
        fixed = {Q[x,x] for x in f if f[x] == x}
        if all(E[y] & Z <= E[c] or
               any(Q[z,z] not in fixed or not E[z] & Z <= E[y] for z in E[y] & Z)
               for y in f):
            maps.append(f)
    for row in product(maps, repeat=length):
        if all(k[j[x]] == j[x]
               for i,k in enumerate(row) for j in row[i+1:]
               for x in j if j[x] in k and E[x] & Z <= E[c]):
            return True
    return False


def size(n, length=2):
    assert n >= 1 and length >= 1
    def select(P, Q, V, U, c, E, Z, X):
        return choose(vault.jumps(P,Q,V,U,c), Q, E, Z, c, length)
    return vault.size(n, select)
