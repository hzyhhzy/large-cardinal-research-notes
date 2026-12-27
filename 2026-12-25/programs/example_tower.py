"""A five-point certificate and a deliberately deleted endpoint."""
from tower import check


def example():
    r = [0,1,3,7,15]
    L = set(range(5))
    A = [{0},set(range(4)),L]
    g = {(0,0,0):0,(0,0,1):4,(0,2,1):2,(0,3,1):3,(0,3,2):3,(0,4,2):4,(0,4,3):4}
    return A,r,g


if __name__ == "__main__":
    A,r,g = example()
    f = lambda p,q,x:g.get((p,q,x),5)
    assert check(1,A,r,f)
    del g[0,3,1]
    assert not check(1,A,r,f)
    print("5 positions accepted, missing endpoint rejected.")
