"""One size-13 certificate for gaps.size(1)."""
from gaps import check


def example():
    A = [{0,3}, set(range(10)) - {2}, set(range(13))]
    r = [0,1,1,1,2,3,8,9,10,11,129,20,3072]
    d = [0,1,2,3] + [4]*6 + [5,5,6]
    g = [0,0,0,3] + [0]*9
    return A,r,d,g


if __name__ == "__main__":
    A,r,d,g = example()
    assert all(0 <= v < 1 << x for x,v in enumerate(r))
    assert sorted(d) == d and all(0 <= g[i] <= d[i] for i in range(len(r)))
    assert check(1,A,r,d,g)
    r[-1] = 0
    assert not check(1,A,r,d,g)
    print("13 positions accepted, removing the final two bits rejected.")
