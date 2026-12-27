"""A small component test. This does not claim a certificate for n=3."""
from itertools import product
import restart
from strand import vector


def vector_checks():
    X, V = {0,1}, set(range(7))
    E = tuple(map(frozenset, [(), (0,), (0,1), (1,), (1,2), (2,3), (3,)]))
    P = {(x,y):(x==y, y in E[x]) for x,y in product(V,repeat=2)}
    Q = {(x,y):(x,y) for x,y in P}
    assert vector(P,Q,V,V,1,E,V,X)
    assert vector(P,Q,V,V,1,E,V,X,lambda f: f[1,1]==2)
    assert not vector(P,Q,V,V,1,E,V,X,lambda f: f[1,1]==1)
    assert not vector(P,{k:0 for k in Q},V,V,1,E,V,X)
    assert not vector(P,Q,V-{6},V,1,E,V,X)


def restart_one():
    X = set(range(6))
    E = tuple(map(frozenset, [(), (0,), (0,1), (0,), range(4), range(5)]))
    A = [{0,2,4},X,X]
    assert restart.test(1,A,E,1)
    assert not restart.test(1,A,E,0)


if __name__ == '__main__':
    vector_checks()
    restart_one()
    print('ok')
