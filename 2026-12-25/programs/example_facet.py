"""The sharp n=1 constructions at widths one and two. No search."""
from itertools import product
from facet import rules


def certificate(k):
    m = 2**k+3
    d = tuple(0 if x in {0,2} else 1 for x in range(m))
    E = tuple(map(frozenset, [(),(0,), (0,1), (0,), (0,1,2)] +
                     ([(0,)]*(m-6) + [(1,2)] if k > 1 else [])))
    f = {v:v[-1] for v in product(range(m), repeat=k+1)}
    for i,a in enumerate(product((0,2), repeat=k)):
        c = 1 if i == 0 else i+2
        f[a+(c,)] = m
    return d, E, f


for k in (1, 2):
    d, E, f = certificate(k)
    assert all(rules(1, d, E, f, k))
    f[(0,)*k + (1,)] = 1
    assert not all(rules(1, d, E, f, k))
    print("width", k, "n=1 length", len(d))
