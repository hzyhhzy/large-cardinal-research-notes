"""Five or six vertices, no search."""
from itertools import product
from prism import rules

d = 0, 1, 0, 0, 1
E = tuple(map(frozenset, ((), (0,), (0,1), (1,), range(4))))
f = {(a,x): x for a,x in product(range(5), repeat=2)}
f[0,1] = f[2,4] = f[3,4] = 5
assert all(rules(1, d, E, f))

d = 0, 1, 0, 1, 1, 1
E = tuple(map(frozenset, ((),(0,), (0,1), (1,), (0,1,2), range(5))))
f = {(a,x): x for a,x in product(range(6), repeat=2)}
f[0,2], f[2,5] = 4, 6
assert all(rules(1, d, E, f))
f[0,2] = 3
assert not all(rules(1, d, E, f))
f[0,2] = 4
f[2,5] = 5
assert not all(rules(1, d, E, f))
print("Prism(1) <= 5, six-vertex motion and two negative controls checked")
