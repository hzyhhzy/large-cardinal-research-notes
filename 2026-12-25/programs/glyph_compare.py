"""Check recursively keyed terms and their finite-row encodings on a bounded sample."""
from functools import lru_cache, cmp_to_key
from itertools import product
from glyph import comparisons


def children(x):
    for k,ts in x:
        if k is not None:
            yield k
        yield from ts


@lru_cache(None)
def before(x, y):
    if x is None or y is None:
        return x is None and y is not None
    if isinstance(x, int):
        return isinstance(y, tuple) or x < y
    if isinstance(y, int):
        return False
    if any(x == z or before(x, z) for z in children(y)):
        return True
    if not all(before(t, y) for t in children(x)):
        return False
    for (k,xt), (p,yt) in zip(x,y):
        if k != p:
            return before(k,p)
        if len(xt) != len(yt):
            return len(xt) < len(yt)
        if xt != yt:
            return next(before(a,b) for a,b in zip(xt,yt) if a != b)
    return len(x) < len(y)


order = cmp_to_key(lambda x,y: int(before(y,x))-int(before(x,y)))


def term(*groups):
    return tuple((k,tuple(sorted(ts,key=order)))
                 for k,ts in sorted(groups,key=lambda e:order(e[0]),reverse=True))


# ID zero is empty. IDs 1..7 denote omega through omega+6.
E = [frozenset(range(i)) for i in range(8)]
lookup = {frozenset(): 0}


def row(*values):
    r = frozenset(values)
    if r not in lookup:
        lookup[r] = len(E)
        E.append(r)
    return lookup[r]


def slot(i):
    return row(1,2+i)


def mark(i):
    return row(1,slot(i))


@lru_cache(None)
def encode(x):
    if isinstance(x, int):
        return row(mark(x))
    layers = [mark(0),mark(1)]
    for p,ts in x:
        label = 2 if p is None else row(0,encode(p))
        for i,t in enumerate(ts):
            layers.append(row(label,slot(i),encode(t)))
    return row(*layers)


a = term((None,[0,0]))
b = term((0,[1]))
c = term(((),[a,0]))
pool = {0,1,2,(),a,b,c}
for k in (None,0,1,(),a,b,c):
    for p in (0,1,(),a,c):
        pool.add(term((k,[p])))
        pool.add(term((k,[p,a,p])))
        if k != 1:
            pool.add(term((k,[p,p]),(1,[p,1])))
assert len(pool) <= 130
images = {t:encode(t) for t in pool}
assert len(E) <= 380 and len(set(images.values())) == len(pool)
sees, fits, groups = comparisons(E, {0} | set(range(8,len(E))))
for a,h in product(pool,repeat=2):
    assert sees[images[a],images[h]] == before(h,a), (a,h)
    assert fits[images[a],7]
print(len(pool), "terms,", len(E), "vertices,", len(pool)**2, "comparisons OK")
