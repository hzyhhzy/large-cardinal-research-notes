"""Small certificate and two rejections, without search."""
from hem import rules


if __name__ == "__main__":
    A = [{0,2},set(range(8)),set(range(8))]
    E = tuple(map(frozenset,[(),(0,),(0,1),(0,),(1,),(0,3),(2,4),(5,6)]))
    assert all(rules(1,A,E))
    assert not all(rules(1,A,E[:-1]+(frozenset({6}),)))
    assert not all(rules(1,A,E[:4]+(frozenset({0}),)+E[5:]))
    print("8 positions accepted. Missing path and broken edge preservation rejected.")
