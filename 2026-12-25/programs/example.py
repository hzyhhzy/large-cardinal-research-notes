"""A size-34 witness for triangle.size(1), checked without brute force."""
from triangle import check


def example():
    rows = [0, 1, 2, 3, 15, 7]
    rows += [x for x in range(32) if x not in rows]
    rows += [32, 35]
    j = list(range(34))
    j[4] = 5
    visible = [{0, 1, 4}, set(range(34)), set(range(34))]
    return visible, rows, j


if __name__ == "__main__":
    A, r, j = example()
    assert all(0 <= v < 1 << x for x,v in enumerate(r))
    assert check(1, 4, A, r, j)
    for i in (32, 33):
        s = list(r)
        s[i] = 0
        assert not check(1, 4, A, s, j)
    print("34 positions accepted, both one-row defects rejected.")
