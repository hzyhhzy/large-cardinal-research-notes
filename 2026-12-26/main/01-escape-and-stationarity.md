# Local self-embeddings under I0

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Research notes. The conclusions here are necessary conditions, not a proof of inconsistency.

## Setting

Assume ZFC and I0. Take a proper embedding $J:M\to M$ of $M=L(X)$, $X=V_{\lambda+1}$, with $\kappa=\operatorname{crit}(J)<\lambda$, $J(\lambda)=\lambda$. Write

$$
 \Theta=\Theta_X^M,\quad H_a=L_a(X),\quad H=H_\Theta,\quad
 j=J\!\upharpoonright H,\quad i=J\!\upharpoonright V_\lambda .
$$

We use the Jensen levels with the base $X$ named. A good level is one with $H_a=\operatorname{Hull}^{H_a}(X\cup\{X\})$. Every element is then definable over the level from $X$ and a finite tuple of its members.

We use the following results of [F. Schlutzenberg](https://arxiv.org/pdf/2006.01077), particularly Propositions 3.1 and 3.3, §§4–5 and the proof of Theorem 6.10.

* In $M$, $\Theta$ is regular, every map from $X^{<\omega}\times\eta$ to $\Theta$ with $\eta<\Theta$ has bounded range, and good levels are cofinal in $\Theta$. Every level below $\Theta$ admits a surjection from $X$ in $M$. Every subset of $X$ in $M$ belongs to $H$.
* In the auxiliary inner model $N=L(X)[J]$, $j$ is a set, $\Theta$ is regular, and $M,N$ have the same subsets of $X$. One has $j\notin M$. We do not assume $\Theta$ regular in the outer universe.

For $a<\Theta$, every $N$-subset of $H_a^m$ is in $M$, by pulling back along a surjection from $X$ in $M$ and using flat pairing. The same holds for finite products of different bounded levels. In particular $j\!\upharpoonright H_a\in M$. The action on $X$ is determined by $i$ since

$$
 J(A)=\bigcup_{\xi<\lambda} i(A\cap V_\xi)\qquad(A\in X).
$$

Call this map $i^+$. It belongs to $M$.

## Escape

**Lemma 1.** No $f:\Theta\to\Theta$ in $M$ eventually dominates $j$ on the ordinals.

Suppose $j(\alpha)\le f(\alpha)$ for $\alpha\ge b$. In $M$, take the club of limit closure points of $f$ above $j(b)$. Its points $\gamma$ of cofinality $\omega$ in $M$ are cofinal in $\Theta$. For such $\gamma$, $j[\gamma]\subseteq\gamma$, so $j(\gamma)=\gamma$ by continuity, using an increasing cofinal sequence in $M$. Take the next good level above each such point. The resulting cofinal set belongs to $M$ and consists entirely of fixed points of $J$, by elementarity in $M$. On each such level the self-embedding is recovered by evaluating definitions with each $X$-parameter replaced by its $i^+$-image. This is a uniform construction by satisfaction for set structures. Replacement and union in $M$ give $j\in M$, a contradiction.

In particular, any relation $R\subseteq\Theta^2$ in $M$ with $R(x,j(x))$ for all sufficiently large $x$ has unbounded vertical sections at unboundedly many $x$. Otherwise the supremum of each section, with $0$ used for unbounded sections, gives a forbidden bound. In fact the set of such $x$ meets every club of $M$ on which $j(x)$ is present in the section: if all sections along that club are bounded, go to the next club point and take its bound.

## Stationarily many witnesses

Let $\tau$ be a regular uncountable cardinal below $\kappa$, for example $\omega_1$. Fix $\nu<\Theta$ and let $p=j\!\upharpoonright H_\nu$. One may also fix any finite list of relations on $H$ in $M$ invariant under $J$ as sets. Use the corresponding expanded structures and their restrictions in the following construction.

For $x,y<\Theta$ let $S_{x,y}$ consist of those $a>\max(\nu,x,y)$ below $\Theta$ for which

1. $\operatorname{cf}^M(a)=\tau$ and $H_a\prec H$, in the chosen language,
2. some elementary self-embedding $u$ of the expanded $H_a$ satisfies $p\subseteq u$, $u\!\upharpoonright X=i^+$ and $u(x)=y$.

This is a relation in $M$. The requirement $H_a\prec H$ holds on a club. Indeed, close levels under the least bounds for witnesses for each formula over the preceding level. These bounds exist by the absence of cofinal maps from $X$ and the countably many formula codes, together with regularity. Tarski–Vaught gives elementarity at the closure points.

**Lemma 2.** $S_{x,j(x)}$ is stationary in $M$. In fact it contains all points of cofinality $\tau$ in a club in $N$ above a bound.

In $N$ intersect the club just described with the club of closure points of $j$. A point $a$ of cofinality $\tau$ there has such a cofinal sequence in $M$ as well, since bounded graphs in $N$ belong to $M$. The two models agree on the cofinality of ordinals below $\Theta$. As $\tau<\kappa$, $j(a)=a$. By restriction the required embedding is an element of $M$. Every club of $M$ meets this club at such points in $N$.

**Lemma 3.** For fixed $x$, the $S_{x,y}$ are pairwise disjoint.

Suppose $u,v$ are two witnesses at the same $a$. In $M$ their common fixed points are unbounded in $a$. For any starting ordinal, iterate taking the maximum of both images and the successor of the preceding ordinal, and take the supremum after $\omega$ steps. It is below $a$ since $\operatorname{cf}^M(a)>\omega$. The sequence belongs to $H_a$ because $H_a\prec H$ computes the existence of a cofinal $\omega$-sequence in the supremum. Equivalently use the agreement of $H$ with $M$ on bounded ordinal sequences. Hence both maps are continuous there. Good levels are cofinal and computed correctly in $H_a$, so above each common fixed point there is a common fixed good level. On those levels the maps agree by uniqueness from $i^+$. Hence $u=v$. This is the local version of the argument of Proposition 3.3.

**Corollary.** In $M$, for a set of $x<\Theta$ meeting every club of $M$, unboundedly many $y<\Theta$ give pairwise disjoint stationary sets $S_{x,y}$. The parameter $p$ can prescribe agreement on any one bounded initial level, even one much larger than $X$. Indeed apply Lemma 1 to the relation “$S_{x,y}$ is stationary”. For each such $x$, at most one of these stationary sets stays stationary in $N$ by Lemmas 2 and 3.

This makes precise the failure of a strategy relying on stationary preservation from $M$ to $N$. It does not contradict theorems on stationary subsets of $\lambda^+$ of countable cofinality.

## A useful choice-free club calculation

In $M$ the club filter at $\Theta$ is normal in the sense needed for pressing down. Given a nonstationary set, choose the least ordinal definition code for a disjoint club allowing an arbitrary finite $X$-parameter. Intersect the clubs supplied by all successful parameters at this code. The intersection is club since at each step the next points of these clubs form a bounded set by Proposition 3.1(3), and $\Theta$ is regular. This construction is uniform using ordinal definition codes with satisfaction for rank levels, since $M=L(X)$. Hence for a family indexed by $\Theta$ of nonstationary sets we have a uniform family of disjointness witnesses and may take their diagonal intersection. The same selection method works for the intersection of fewer than $\Theta$ many clubs, or a family indexed by $X$.

## Tail form

If the stationary sections are unbounded in $y$ at $x$, they are also unbounded at each $z>x$. For fixed $y$ with $S_{x,y}$ stationary, discard heights at most $z$ and press down the least possible value of $u(z)$ for the witnessing self-maps. This gives a stationary section at $z$ with value greater than $y$. Thus the corollary actually holds on a tail.
