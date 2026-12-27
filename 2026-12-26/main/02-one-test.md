# Single-test obstruction from good levels

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use the notation and background of [01](01-escape-and-stationarity.md). Work internally in $M$ except for restrictions of the true embeddings.

## Facts about smallness

By the Coding Lemma for I0 ([Goldberg, §4](https://arxiv.org/pdf/2006.01084)), $\mathcal P(x)$ is a surjective image of $X$ for every ordinal $x<\Theta$. The same holds of the functions from such an ordinal to a fixed $X$-surjective set. Given surjections $\pi:X\to B$, $\phi:X\to x$, apply the code-class for $x$ to $\pi(v)=f(\phi(u))$. Any subrelation covering all $\phi$-values recovers $f$.

A set whose transitive closure is a surjective image of $X$ belongs to $H$, by coding a pointed membership relation by a subset of $X^2$. In particular, each ultrafilter on $x$ belongs to $H$, and so does $\mathcal P(x)$. This gives no simultaneous bound for all the ultrafilters.

The finite shifts $J_n$ eventually fix any given ordinal ([Schlutzenberg, §§4,6](https://arxiv.org/pdf/2006.01077)). They eventually fix each countably complete ultrafilter $U$ on $x<\Theta$ as well. Take $n$ large enough to fix $x$ and the Ketonen rank of $U$. The restriction of $J_n$ to $\mathcal P(x)$ is in $M$, by the preceding size bound. If $\operatorname{Fix}(J_n)\cap x\in J_n(U)$, then $U=J_n(U)$ since every $A\subseteq x$ agrees with $J_n(A)$ on those coordinates. Otherwise on moved coordinates use

$$
 W_\xi=\{A\subseteq\xi:\xi\in J_n(A)\}.
$$

These countably complete ultrafilters form a sequence in $M$ after normalization off the moved set. Taking their sum against $J_n(U)$ yields $U$, giving a strict rise of Ketonen rank, impossible. See [Goldberg, §7](https://arxiv.org/pdf/2006.01084) for well-foundedness under DC. Thus eventually the fixed ordinals are also a member of $U$.

## Records

For a bound $b:\Theta\to\Theta$ definable over $M$ from $\lambda$, recursively choose a family $\mathcal A_x$ with domain a good level $H_{g(x)}$ beyond $b(x)$, containing $x,\lambda,X,\mathcal P(x)$. Use $\in$ and these first three constants, and name the earlier records, indexed by $z<x$, with a predicate. A record includes the structure, its satisfaction relation and the set of all its elementary self-embeddings with critical point below $\lambda$. The latter set is a surjective image of a subset of $X$, as the low code of a map on $V_\lambda$ determines its action on $X$ and hence on a good level. Thus each record is in $H$. The earlier records at any step are bounded in $H$ by regularity. They form a sequence in $H$ by the preceding coding calculation. Use the least sufficiently high good level at each stage, including these records and their finite tuple codes. In particular, if $p$ is an elementary self-map of $\mathcal A_L$ and fixes $k<L$, it fixes the record of $\mathcal A_k$, restricts elementarily to that structure and preserves minima computed using its maps. This construction does not require any level to compute its own satisfaction relation.

Name the whole record function by a predicate on $H$ and use the local maps from [01](01-escape-and-stationarity.md) for this expanded structure. Thus $d,e$ are self-maps of elementary sublevels agreeing on $X$, with

$$
 x\le k=d(x)<L=e(x).
$$

Their levels contain the relevant records by elementarity and closure. The global predicate is preserved by $J$ as the family is definable from $\lambda$. The ultrafilter

$$
 D=\{Y\subseteq x:k\in e(Y)\}
$$

is in $M$ and countably complete, using that $H$ and the levels in question contain the relevant countable sequences. For clarity the sublevels can be required to be closed under taking the entire set of countable sequences of subsets of every ordinal in them. This is a club requirement by the coding calculation.

## One test

**Theorem.** $D\notin H_{g(x)}$.

Otherwise choose $t$ of minimum critical point $c<\lambda$ among the elementary self-maps of $\mathcal A_x$ that fix $D$ and satisfy $\operatorname{Fix}(t)\cap x\in D$. Such a map exists by restricting a sufficiently late $J_n$; it fixes $D,x$ and the whole record function and its bounded restriction belongs to $M$. Form $q=d(t)$ and $p=e(t)$. By the test $p(k)=k$, and the maps are elementary self-maps of $\mathcal A_k,\mathcal A_L$. They agree on $V_\lambda$, because the low code of $t$ lies in $X$. Therefore they agree on $X$, and the restriction of $p$ to $\mathcal A_k$ is exactly $q$ by goodness. So

$$
 p(d(D))=q(d(D))=d(D).
$$

Using the record at $k$, $p$ now fixes the corresponding minimum computed with $d(D)$. The value of the minimum is $d(c)$ by transport along $d$. But $d(c)=e(c)=\operatorname{crit}(p)$, a contradiction.

**Corollary.** For a tail of $x<\Theta$ in $M$, the collection of countably complete ultrafilters on $x$ is not a surjective image of $X$.

Indeed if it were such an image for unboundedly many $x$, it would be so for every nonzero $x$ by concentrating on initial segments and restricting. For each $x$, the constructibility heights of all its individual countably complete ultrafilters would then be bounded below $\Theta$ by Proposition 3.1(3) of Schlutzenberg. These bounds are definable uniformly from $\lambda$. Taking $b$ to be these bounds contradicts the theorem.

## A possible replacement for D

It suffices to have a set $T\in H_{g(x)}$ of low codes in $X$ such that some map of $\mathcal A_x$ fixes $T$ and has low code in $T$, and a minimum-critical such map passes the test against $D$. Minimize using only the conditions on $T$, then $p$ fixes $d(T)$ by the same argument and again fixes its critical point. The pair $d,e$ may be chosen after the minimizer.

Computing $T$ from all pairs respecting the chosen record family does not guarantee $T\in H_{g(x)}$. Raising $g$ or adding a predicate may shrink the family of pairs and lose the witness. This dependence is unresolved.
