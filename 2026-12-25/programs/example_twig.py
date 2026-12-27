"""A direct 40-row certificate for the first input."""
from twig import rules


def example():
    r = [0,1,3,2,9]
    r.extend(x for x in range(32) if x not in r)
    tag = r.index(16)
    roots = []
    mid = {}
    for x,y in ((0,0),(2,2),(4,4),(3,0)):
        if y not in mid:
            mid[y] = len(r)
            r.append((1 << tag) + (1 << y))
        roots.append(len(r))
        r.append((1 << x) + (1 << mid[y]))
    r.append(sum(1<<x for x in roots))
    return [{0,2,4}]+[set(range(len(r))) for _ in range(4)],r


if __name__ == "__main__":
    A,r = example()
    assert len(r)==40 and all(0 <= z < 1 << i for i,z in enumerate(r))
    assert all(rules(1,A,r))
    r[-1] ^= 1 << (len(r)-2)
    assert not all(rules(1,A,r))
    print("40 positions accepted, deleted jump rejected.")
