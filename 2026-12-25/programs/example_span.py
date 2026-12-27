"""Small checks for the local color operation and first complete input."""
from itertools import product
import span


def verify():
    X = set(range(6))
    E = tuple(map(frozenset, [(), (0,), (0,1), (0,), range(4), range(5)]))
    A = [{0,2,4},X,X]
    assert span.test(1,A,E)
    B = [X]*9
    C = [X]*9
    pure = span.inside(B,E,4,2)
    def recurse(s,x,y):
        if s==0:
            return x==y, y in E[x]
        return frozenset((recurse(s-1,z,x),recurse(s-1,z,y)) for z in E[4])
    assert all(pure[x,y]==recurse(2,x,y) for x,y in product(X,repeat=2))
    C[5] = {0,1,3,4,5}
    C[4] = {0,1,3,4}
    partial = span.inside(C,E,4,2)
    assert set(partial)==set(product(C[4], repeat=2))
    assert partial[1,3]!=pure[1,3]


if __name__ == '__main__':
    verify()
    print("ok")
