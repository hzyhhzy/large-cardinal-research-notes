"""A finite check for levels.size(1). All requests use the same map on 0,...,5."""
from levels import check


def example():
    rows = [0,1,2,3,15,16,16,96]
    heights = [0,1,2,2,3,4,5,6]
    for value in range(256):
        if not value & 64 and value not in rows:
            rows.append(value)
            heights.append(7)
    second = set(range(len(rows))) - {6}
    tag = len(rows)
    rows.extend(1 << x for x in range(6))
    heights.extend([8]*6)
    rows.extend((1 << (tag+x)) + (1 << y) for x,y in enumerate((0,1,2,3,4,6)))
    heights.extend([9]*6)
    rows.append(63 << (tag+6))
    heights.append(10)
    grades = [0]*len(rows)
    grades[5], grades[6], grades[7] = 3,3,6
    return [{0,1,4,7}, second, set(range(len(rows)))],rows,heights,grades


if __name__ == "__main__":
    A,r,d,g = example()
    assert all(0 <= v < 1 << x for x,v in enumerate(r))
    assert sorted(d) == d and all(0 <= g[i] <= d[i] for i in range(len(r)))
    assert check(1,4,A,r,d,g)
    r[-1] = 0
    assert not check(1,4,A,r,d,g)
    print(len(r),"positions accepted, deleting the final row rejected.")
