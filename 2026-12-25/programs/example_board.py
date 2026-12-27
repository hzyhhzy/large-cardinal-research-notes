"""Hand-built witness for the first Boolean board."""
from itertools import product
from board import rules


def example():
    m = 10
    X = set(range(m))
    A = [{0,2},X,X]
    I = tuple(1<<x for x in range(m))
    e = (0,1,3,2,7)+(0,)*(m-5)
    F = (1,1,4)+(0,)*(m-3)
    old = {I,e}
    new = old|{F}
    for x in A[0]:
        new.add(tuple(1<<x if y==x else 0 for y in X))
    for P,Q in product(old,repeat=2):
        new.add(tuple(((1<<m)-1) ^ (P[x]&Q[x]) for x in X))
        new.add(tuple(sum(1<<y for y in X if P[x]&Q[y]) for x in X))
    return A,[old,new],e,F


if __name__ == "__main__":
    A,B,e,F = example()
    assert len(B[1])<=len(e) and all(v<1<<i for i,v in enumerate(e))
    assert all(rules(1,A,B,e))
    B[1].remove(F)
    assert not all(rules(1,A,B,e))
    print("10 positions accepted. Deleting the shift rejected.")
