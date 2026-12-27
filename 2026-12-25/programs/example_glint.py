"""Check a six-vertex certificate and direct control changes, no search."""
from glint import rules

d = 0, 1, 0, 1, 1, 1
E = tuple(map(frozenset, ((),(0,), (0,1), (2,), (0,1,2), (1,))))
f = 1, 6, 2, 6, 6, 6
assert all(rules(1, d, E, f))
assert not all(rules(1, d, E, range(6)))
assert not all(rules(1, d, E, (1,6,0,6,6,6)))
assert not all(rules(1, d, E[:5] + (frozenset(),), f))
print("Glint(1) <= 6 and all three negative controls rejected")
