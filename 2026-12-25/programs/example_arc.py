"""A direct certificate made of 39 triangular bit rows, no operation table."""
from arc import rules


def example():
    r = [0,1,3,7,15,31]+[x for x in range(23) if not x&8 and x not in (0,1,3,7)]
    first = set(range(len(r)))-{3}
    roots = set()
    for t in [(0,4,4,1),(0,0,0,0),(0,0,1,2),(0,0,4,4),(0,2,1,2)]:
        tail = 0
        for x in reversed(t):
            r.append((1 << x) | tail)
            tail = 1 << (len(r)-1)
        roots.add(len(r)-1)
    first |= roots | {len(r)}
    r += [sum(1<<x for x in roots),63]
    return [{0,4},first,first|{3},set(range(len(r)))],r,4


if __name__ == "__main__":
    A,r,h = example()
    assert len(r)==39 and all(0 <= z < 1 << i for i,z in enumerate(r))
    assert all(rules(1,A,r,h))
    r[-2] ^= 1 << (len(r)-3)
    assert not all(rules(1,A,r,h))
    print("39 positions accepted, deleted stationary jump rejected.")
