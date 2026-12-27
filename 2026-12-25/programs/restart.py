"""A row of allowable starting rows. Its replies must feed back into it."""
import vault
import seal
import strand


def test(n, A, E, root):
    if not E[root] & A[1]:
        return False

    def select(P, Q, V, U, v, E, Z, X):
        if not seal.choose(vault.jumps(P,Q,V,U,v), Q, E, Z, v, 1):
            return False
        if v not in X:
            return True
        s = next(i for i,B in enumerate(A) if v in B)

        def chain(a):
            R = E[a] & Z
            return all(E[x] & Z == {y for y in R if y < x} for x in R)

        def reply(d,c,t):
            def cover(f):
                for j in range(s, n-2):
                    targets = A[j] & E[t] & U
                    if not targets <= E[d]:
                        return False
                    if not targets <= {f[a,c] for a in A[j+1] & U if chain(a)}:
                        return False
                return True
            return strand.select(P,Q,V,U,c,E,Z,X,cover)

        return all(any(reply(d,c,t)
                       for c in A[s] & E[d] & U if len(E[c]) == c
                       for t in A[s] & E[root])
                   for d in A[s-1] & E[root])

    return all(vault.rules(n,A,E,select))


def size(n):
    return next(m for m,A,E in vault.tables(n) if any(test(n,A,E,r) for r in A[1]))
