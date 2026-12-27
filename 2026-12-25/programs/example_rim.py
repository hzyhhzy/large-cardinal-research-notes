"""Five vertices, no search."""
from itertools import product
from rim import rules

d = 0, 1, 0, 1, 1
E = tuple(map(frozenset, ((), (0,), (0,1), (0,), (0,1,2))))
f = {(a,x): x for a,x in product(range(5), repeat=2)}
f[0,1] = f[2,3] = 5
assert all(rules(1, d, E, f))
f[0,1] = 1
assert not all(rules(1, d, E, f))
print("Rim(1) <= 5, missing-motion control rejected")
