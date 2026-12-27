"""A bounded seventeen-point test. All rows and all arguments are explicit."""
from family import check


def example():
    r = [0,1,3,7,15] + [z for z in range(23) if not z & 8 and z not in (0,1,3,7)] + [31]
    A = [{0,4},set(range(17))-{3},set(range(17))]
    g = {(0,0,0,0):0,(0,0,0,1):2,(0,0,2,1):2}
    return A,r,4,g


if __name__ == "__main__":
    A,r,h,g = example()
    f = lambda w,p,q,x:g.get((w,p,q,x),17)
    assert all(0 <= z < 1 << i for i,z in enumerate(r))
    assert check(1,A,r,h,f)
    del g[0,0,2,1]
    assert not check(1,A,r,h,f)
    print("17 positions accepted, missing shared endpoint rejected.")
