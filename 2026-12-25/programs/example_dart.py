"""A small witness for the first input, supplied directly, no search."""
from dart import rules


def example():
    r = [0,1,3,7,15,2,6,16,17,20,21,22,23]
    r.append((1 << 13) - 1 - (1 << 7))
    # For the three moves 0->0, 4->4 and 1->2 use middle points 14, 7 and 17.
    r += [1,1+(1<<14),16+(1<<7),4,2+(1<<17)]
    r.append((1<<15)+(1<<16)+(1<<18))
    first = set(range(14))-{3}
    first.add(19)
    return [{0,4},first,set(range(20)),set(range(20))],r


if __name__ == "__main__":
    A,r = example()
    assert all(0 <= z < 1 << i for i,z in enumerate(r))
    assert all(rules(1,A,r))
    # Independently check every one-position contraction of this certificate.
    for i in range(20):
        B = [{x - (x > i) for x in P if x != i} for P in A]
        D = [(z % (1 << i)) + ((z >> (i+1)) << i) for j,z in enumerate(r) if j != i]
        assert not all(rules(1,B,D))
    r[-1] ^= 1 << 18
    assert not all(rules(1,A,r))
    print("20 positions accepted. All 20 contractions and the deleted jump rejected.")
