"""Nonvacuous 33-point example with one active operation and one later one."""
from high import rules


def example():
    r = [0,1,3,7,15,31]+[x for x in range(55) if not x&8 and x not in (0,1,3,7,23)]+[63]
    A = [{0,4,5},set(range(33))-{3},set(range(33))]
    g = {(5,0,0,0):0,(5,0,0,1):2,(5,0,2,1):2,(5,0,0,4):4,
         (32,0,0,0):0,(32,0,0,4):4,(32,0,0,5):5}
    return A,r,4,g


if __name__ == "__main__":
    A,r,h,g = example()
    f = lambda w,p,q,x:g.get((w,p,q,x),33)
    assert len(r)==33 and all(0 <= z < 1 << i for i,z in enumerate(r))
    assert all(rules(1,A,r,h,f))
    del g[5,0,2,1]
    assert not all(rules(1,A,r,h,f))
    print("33 positions accepted, missing shared endpoint rejected.")
