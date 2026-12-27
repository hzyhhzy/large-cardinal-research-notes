"""A direct certificate made of 35 triangular bit rows, no operation table."""
from slab import rules


def example():
    r = [0,1,3,7,15,2,6,16,17,20,21,22,23]
    r.append((1 << len(r)) - 1)
    first = set(range(len(r)))-{3}
    roots = set()
    for t in [(0,4,4,1),(0,0,0,0),(0,0,1,2),(0,0,4,4),(0,2,1,2)]:
        tail = 0
        for x in reversed(t):
            r.append((1 << x) | tail)
            tail = 1 << (len(r)-1)
        roots.add(len(r)-1)
    first |= roots | {len(r)}
    r.append(sum(1<<x for x in roots))
    return [{0,4},first,set(range(len(r))),set(range(len(r)))],r


if __name__ == "__main__":
    A,r = example()
    assert len(r)==35 and all(0 <= z < 1 << i for i,z in enumerate(r))
    assert all(rules(1,A,r))
    r[-1] ^= 1 << (len(r)-2)
    assert not all(rules(1,A,r))
    print("35 positions accepted, deleted stationary jump rejected.")
