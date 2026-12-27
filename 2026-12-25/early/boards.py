"""Finite board search. No imports beyond Python's iterator library.
Use boards(n, m) for a finite test. G(n) is a definition, not a fast solver.
"""
from itertools import count, product


def masks(widths):
    """Split a bit string into rows without allocating a pool of 2**m rows."""
    for bits in range(1 << sum(widths)):
        rows = []
        for w in widths:
            rows.append(bits & ((1 << w) - 1))
            bits >>= w
        yield tuple(rows)


# The first n+1 vertices are 0,...,n. Vertex F marks the hereditarily
# finite part. Each row is a bit mask of incoming edges.
def boards(n, m):
    digits = tuple((1 << x) - 1 for x in range(n + 1))
    for F in range(n + 1, m):
        for extra in masks(range(n+1, F)):
            small = digits + extra
            if len(set(small)) != F:
                continue
            for times in product(range(n+1), repeat=m-n-2):
                born = (0,) * (n+1) + times[:F-n-1] + (0,) + times[F-n-1:]
                if any(born[y] > born[x] and small[x] >> y & 1
                       for x in range(F) for y in range(x)):
                    continue
                for big in masks(range(F+1, m)):
                    edge = small + ((1 << F) - 1,) + big
                    for marks in masks(range(F+2, m+1)):
                        yield F, born, edge, (0,) * (F+1) + marks


def passes(n, board, tests):
    F, born, edge, mark = board

    def play(p, i, env, yes=True):
        op, a, b = p
        if op == '~':
            return play(a, i, env, not yes)
        if op == '&':
            return (all if yes else any)(play(q, i, env, yes) for q in a)
        if op == '?':
            if i == n:
                return True
            if yes:  # Give one answer by the next stage.
                return any(play(b, i+1, env | {a: x}) for x, t in enumerate(born)
                           if t <= i+1)
            # The challenger can wait until a vertex appears.
            return all(play(b, max(i, t)+1, env | {a: x}, False)
                       for x, t in enumerate(born) if t < n)
        x, y = env[a], env[b]
        if op == '=':
            return (x == y) == yes
        rows = edge if op == 'in' else mark
        return bool(rows[y] >> x & 1) == yes

    return all(play(p, 0, {'F': F}) for p in tests)


def G(n):
    if n < 0:
        raise ValueError('n must be nonnegative')
    for m in count(n + 2):
        if any(passes(n, b, rules(n)) for b in boards(n, m)):
            return m


# Finite challenges. A, E bind the listed variables, I is membership,
# R(a,d) means that d carries level a. All macros below build trees.
def N(p): return '~', p, None
def B(*ps): return '&', ps, None
def Or(p, q): return N(B(N(p), N(q)))
def If(p, q): return N(B(p, N(q)))
def Both(p, q): return B(If(p, q), If(q, p))
def Eq(x, y): return '=', x, y
def I(x, y): return 'in', x, y
def R(x, y): return 'R', x, y


def E(xs, p):
    for x in reversed(xs):
        p = '?', x, p
    return p


def A(xs, p): return N(E(xs, N(p)))
def Sub(x, y): return A('s', If(I('s', x), I('s', y)))


def Ord(x):
    return B(A('u', If(I('u', x), Sub('u', x))),
             A('uv', If(B(I('u', x), I('v', x), N(Eq('u','v')), N(I('u','v'))),
                        I('v','u'))))


def Link(g, x, y):
    # The ordered pair {{x},{x,y}} belongs to g.
    def pair(p, a, b):
        return A('t', Both(I('t', p), Or(Eq('t', a), Eq('t', b))))
    return E('pqr', B(pair('p', x, x), pair('q', x, y), pair('r', 'p', 'q'), I('r', g)))


def move():
    # Every graph g admits a partial function h preserving all its edges.
    # Fix the vertices below c and send c strictly between b and d.
    function = A('xyz', If(B(Link('h','x','y'), Link('h','x','z')), Eq('y','z')))
    edges = A('xy', If(Link('g','x','y'), E('uv', B(
        Link('h','x','u'), Link('h','y','v'), Link('g','u','v')))))
    fixed = A('x', If(I('x','c'), Link('h','x','x')))
    jump = E('y', B(Link('h','c','y'), I('b','y'), I('y','d')))
    maps = A('b', If(I('b','d'), E('h', B(function, edges, fixed, jump))))
    answer = E('c', B(I('c','d'), N(I('c','F')), R('i','c'), maps))
    return A('adig', If(B(R('a','d'), I('i','a')), answer))


def inductive(z):
    empty = E('x', B(I('x',z), A('t', N(I('t','x')))))
    adj = A('t', Both(I('t','w'), Or(I('t','x'), Eq('t','y'))))
    add = A('xy', If(B(I('x',z), I('y',z)), E('w', B(I('w',z), adj))))
    return B(empty, add)


def formulas(size, vs):
    if size == 1:
        for pred, x, y in product((I, Eq, R), vs, vs):
            yield pred(x, y)
    else:
        for p in formulas(size - 1, vs):
            yield N(p)
        z = len(vs)
        for p in formulas(size - 1, vs + (z,)):
            yield E((z,), p)
        for i in range(1, size - 1):
            for p in formulas(i, vs):
                for q in formulas(size - 1 - i, vs):
                    yield B(p, q)


def rules(n):
    # Unbounded levels and the graph challenge.
    yield A('a', If(Ord('a'), E('d', B(I('a','d'), R('a','d')))))
    yield A('ad', If(R('a','d'), B(Ord('a'), Ord('d'))))
    yield move()
    # Sets, including the least set F closed under adjoining one element.
    yield A('xy', If(B(Sub('x','y'), Sub('y','x')), Eq('x','y')))
    yield A('xy', E('w', A('z', Both(I('z','w'), Or(Eq('z','x'), Eq('z','y'))))))
    yield A('x', E('w', A('z', Both(I('z','w'), E('y', B(I('y','x'), I('z','y')))))))
    yield A('x', E('w', A('z', Both(I('z','w'), Sub('z','x')))))
    disjoint = N(E('z', B(I('z','x'), I('z','y'))))
    yield A('x', If(E('y', I('y','x')), E('y', B(I('y','x'), disjoint))))
    yield inductive('F')
    yield A('a', If(inductive('a'), Sub('F','a')))
    # Images under definable partial functions (includes separation).
    for k in range(n):
        params = tuple(range(k))
        for size in range(1, n - k + 1):
            for p in formulas(size, ('x','y') + params):
                unique = A('x', If(I('x','a'), E('z', A('y', If(p, Eq('y','z'))))))
                image = E('w', A('y', Both(I('y','w'), E('x', B(I('x','a'), p)))))
                yield A(('a',) + params, If(unique, image))
