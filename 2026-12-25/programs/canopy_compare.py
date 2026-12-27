"""Check the coding of repeated children in the relation on finite rows."""
from functools import lru_cache, cmp_to_key
from itertools import combinations_with_replacement, product
from canopy import comparisons


@lru_cache(None)
def before(x, y):
    if isinstance(x, int):
        return isinstance(y, tuple) or x < y
    if isinstance(y, int):
        return False
    if any(x == z or before(x, z) for z in y):
        return True
    if not all(before(t, y) for t in x):
        return False
    if len(x) != len(y):
        return len(x) < len(y)
    return next((before(a,b) for a,b in zip(x,y) if a != b), False)


# IDs 0..6 stand for successive infinite ordinal leaves in the paper test.
E = [frozenset(range(i)) for i in range(7)]
lookup = {}


def row(values):
    r = frozenset(values)
    if r not in lookup:
        lookup[r] = len(E)
        E.append(r)
    return lookup[r]


def encode(x):
    if isinstance(x, int):
        return row([0, 1, 2+x])
    wrappers = [row([i, encode(child)]) for i,child in enumerate(x)]
    return row([0,1,2,3]+wrappers)


seed = [0,1,2,(),(0,), (2,), (0,1), (1,1)]
key = cmp_to_key(lambda x,y: int(before(y,x))-int(before(x,y)))
pool = set(seed)
for arity in range(4):
    pool.update(combinations_with_replacement(sorted(seed, key=key), arity))
assert len(pool) <= 200
images = {t:encode(t) for t in pool}
assert len(E) <= 320 and len(set(images.values())) == len(pool)
sees, fits = comparisons(E, set(range(7,len(E))))
for a,h in product(pool,repeat=2):
    assert sees[images[a],images[h]] == before(h,a), (a,h)
    assert fits[images[a],6]
print(len(pool), "terms,", len(E), "vertices,", len(pool)**2, "comparisons OK")
