"""Seventeen-point certificate with a check on the jump."""
from rise import rules


def example():
    r = [0,1,3,7,15]+[x for x in range(23) if not x&8 and x not in (0,1,3,7)]+[31]
    A = [{0,4},set(range(17))-{3},set(range(17))]
    g = {(16,0,4,4):1,(16,0,0,0):0,(16,0,0,1):2,(16,0,0,4):4}
    return A,r,4,g


if __name__ == "__main__":
    A,r,h,g = example()
    f = lambda w,p,q,x:g.get((w,p,q,x),17)
    assert len(r)==17 and all(0 <= z < 1 << i for i,z in enumerate(r))
    assert all(rules(1,A,r,h,f))
    g[16,0,0,1]=1
    assert not all(rules(1,A,r,h,f))
    print("17 positions accepted, failed jump rejected.")
