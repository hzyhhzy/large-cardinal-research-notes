"""Bounded checks for boards.py. Run with python -B check_boards.py."""
from itertools import islice
from time import monotonic

import fixed
from boards import A, B, E, Eq, I, Link, N, Ord, R, boards, passes, rules


def check_small():
    start = monotonic()
    for n, answer in enumerate((2, 3, 4, 6)):
        for m in range(n + 2, answer + 1):
            for i, board in enumerate(islice(boards(n, m), 4500)):
                if monotonic() - start > 15:
                    raise TimeoutError
                if passes(n, board, rules(n)):
                    assert m == answer
                    print(f"G({n}) = {m}, board {i + 1}: {board}")
                    break
            else:
                # For m=n+2 the generator has precisely one board.
                assert m == n + 2 and i == 0 and m < answer
                continue
            break
        else:
            raise AssertionError("No witness under the cap")


def check_language():
    # Rows represent 0,1,{1},2,{{0},{0,1}}, and a singleton graph 0 -> 1.
    # Use the last vertex as the symbol F for this isolated formula test.
    b = (5, (0,)*6, (0, 1, 2, 3, 10, 16), (0,)*6)
    assert passes(8, b, [E('xy', B(I('x','y'), Link('F','x','y')))])
    assert passes(8, b, [A('xy', N(B(I('y','x'), Link('F','x','y'))))])
    assert passes(8, b, [E('x', N(Ord('x')))])
    # A witness first appearing at stage 2 is too late for the initial
    # existential question. The universal opponent can wait for it.
    b = (0, (0, 2), (0, 0), (0, 1))
    assert not passes(3, b, [E('x', R('F','x'))])
    assert not passes(3, b, [A('x', N(R('F','x')))])
    assert passes(3, b, [A('x', Eq('x','x'))])
    assert not passes(3, b, [A('x', N(Eq('x','x')))])


def check_fixed():
    start = monotonic()
    base, colours = list(fixed.base_rules()), list(fixed.colour_rules())
    assert (len(base), len(colours)) == (10, 8)
    for n, expected in enumerate((2, 3, 4, 6)):
        for m in range(n+2, expected+1):
            for i, b in enumerate(islice(fixed.boards(n,m), 4500)):
                if monotonic() - start > 15:
                    raise TimeoutError
                if fixed.passes(n, b, base):
                    assert m == expected
                    assert fixed.passes(n, b, colours, fixed.first_colours(b))
                    print(f"H({n}) = {m}, board {i+1}, first colouring")
                    break
            else:
                assert m == n+2 and i == 0 and m < expected
                continue
            break
        else:
            raise AssertionError("No witness under the cap")
    # Check the synthesis law at full quantifier depth on a one-point domain.
    # With just one table its result must be the opposite bit.
    one = (0, (0,), (0,), (0,))
    for bit in (0,1):
        assert not fixed.passes(8, one, [colours[6]], bit)
    # On two points the two constant tables are closed under synthesis.
    two = (0, (0,0), (0,0), (0,0))
    assert fixed.passes(8, two, [colours[6]], 0b11110000)


if __name__ == '__main__':
    check_language()
    check_small()
    check_fixed()
