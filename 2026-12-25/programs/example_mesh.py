"""Sharp size three certificate. No search."""
from mesh import rules


if __name__ == "__main__":
    A = [{0,2},set(range(3)),set(range(3))]
    e = (0,1,3)
    assert all(rules(1,A,e,[(0,0,2)]))
    assert not all(rules(1,A,e,[(0,1,2)]))
    assert not all(rules(1,A,e,[(1,0,0)]))
    print("3 positions accepted. Identity and edge destruction rejected.")
