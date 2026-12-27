"""First absorption value, with one deliberately broken equation."""
from absorb import check


def example():
    r = [0,1,3,7,2,4,5,6,8,9]
    A = [{0,2}, set(range(10)), set(range(10))]
    f = [list(range(10)) for _ in range(10)]
    for x in A[0]:
        f[x][2] = 3
    return A,r,f,2


if __name__ == "__main__":
    A,r,f,d = example()
    assert all(0 <= v < 1 << x for x,v in enumerate(r))
    assert check(1,A,r,f,d)
    f[0][3] = 4
    assert not check(1,A,r,f,d)
    print("10 positions accepted, violating absorption rejected.")
