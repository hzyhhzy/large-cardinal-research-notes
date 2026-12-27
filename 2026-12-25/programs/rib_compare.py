"""Independent comparison of finite terms against their encodings."""
from functools import lru_cache
from itertools import product
from rib import comparisons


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
    if x[0] != y[0]:
        return before(x[0],y[0])
    if len(x) != len(y):
        return len(x) < len(y)
    return next((before(a,b) for a,b in zip(x,y) if a != b), False)


# 3,4,5 represent infinite ordinal leaves.
E = [frozenset(range(i)) for i in range(7)]
lookup = {s:i for i,s in enumerate(E)}


def row(*values):
    r = frozenset(values)
    if r not in lookup:
        lookup[r] = len(E)
        E.append(r)
    return lookup[r]


def pair(x,y):
    return row(x,row(x,y))


@lru_cache(None)
def encode(x):
    if isinstance(x, int):
        return 3+x
    r = pair(0,encode(x[0]))
    for child in reversed(x[1:]):
        r = pair(encode(child),r)
    return r


seed = [0,1,2,(0,), (2,), (0,1), (1,1)]
pool = set(seed)
for k in (0,1,(0,), (1,1)):
    for t in seed:
        pool.update([(k,t),(k,t,0),(k,0,t)])
images = {t:encode(t) for t in pool}
assert len(E) <= 280 and len(set(images.values())) == len(pool)
P, sees, fits, priority, root = comparisons(E)
for a,h in product(pool,repeat=2):
    assert sees[images[a],images[h]] == before(h,a), (a,h)
    assert fits[images[a],6]
print(len(pool), "terms,", len(E), "vertices,", len(pool)**2, "comparisons OK")
