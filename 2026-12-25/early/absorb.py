"""Finite definition only. Exhaustive search is for tiny arguments."""
from itertools import count, product

x = ()


def valid(p):
    for a, b in (t for t in p if len(t) == 2):
        v = p[a, b]
        if v < p[b] or (p[a] > p[b] and v != p[b]) or (p[a] == p[b] == v):
            return False
        for c in p:
            if (a, c) in p and (p[b] <= p[c]) != (v <= p[a, c]):
                return False
        if len(a) == 1 and b == x and v <= p[a[0]]:
            return False
        if len(b) == 2:
            c, d = b
            if p.get(((a, c), (a, d)), v) != v:
                return False
            if len(c) == 1 and (a == x or len(a) == 1 and p[a[0]] < p[c[0]]):
                if v != p[b]:
                    return False
    return True


def number(n):
    if n < 1:
        raise ValueError("positive input required")
    levels = [{x}]
    for depth in count(1):
        old = levels[-1]
        terms = {x} | {(a,) for a in old} | set(product(old, repeat=2))
        levels.append(terms)
        if depth < n:
            continue
        pairs = [t for t in terms if len(t) == 2]
        for values in product(range(len(pairs)+1), repeat=len(pairs)):
            p = dict.fromkeys(terms, 0)
            p.update(zip(pairs, values))
            if valid(p):
                bound = max(p[t] for t in levels[n])
                for step, pool in enumerate(levels[n:], 1):
                    bound = max(p[t] for t in pool if p[t] < bound)
                    if bound == 0:
                        return step
