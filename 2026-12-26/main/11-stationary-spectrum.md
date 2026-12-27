# The cofinalities of stationary local witnesses under I0

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use [01](01-escape-and-stationarity.md) and [04](04-minimal-forks.md). These are restrictions in $M=L(V_{\lambda+1})$, without an inconsistency claim. In particular $\Theta$ is regular in $M$ and a limit of regular cardinals. For the latter see [Goldberg, Theorem 4.16](https://arxiv.org/pdf/2006.01084). Let $A_a$ be the good level records of [04](04-minimal-forks.md), with $a$ itself named. Include records of all earlier $A_z$ and their lists of elementary self-maps with critical point below $\lambda$. These are sets of surjective size at most $X=V_{\lambda+1}$ by goodness. At a later level, knowing $z$ suffices to evaluate its record.

For each infinite regular $\tau<\Theta$, let $c(\tau)$ be the least $b<\lambda$ such that stationarily many $a\in(\tau,\Theta)$ of cofinality $\tau$ admit a self-embedding $p$ of $A_a$ with critical point $b$ fixing $\tau$. All references to stationarity of the heights are in $M$.

## Existence

A sufficiently late true shift $J_n$ fixes $\tau$. At all closure points $a$ of its action on the ordinals of cofinality $\tau$ it fixes $a$ too. Indeed $J_n\mathbin{''}\tau$ is cofinal in $J_n(\tau)=\tau$, so a cofinal map from $\tau$ to $a$ witnesses continuity there. Such points meet every club in $M$ by regularity in the auxiliary model as in [01](01-escape-and-stationarity.md). Each restriction to $A_a$ belongs to $M$ and respects the records. This supplies a stationary family at critical point $\kappa_n$.

## A comparison

For each $\sigma$ take a club $D_\sigma$ disjoint from all heights witnessing the same conditions for $\sigma$ with critical point less than $c(\sigma)$. These clubs can be selected uniformly as in the last part of [01](01-escape-and-stationarity.md). Discard nonstationarily many heights so that for every $\sigma<\tau$ the chosen $a$ is a limit point of $D_\sigma$. We can also require $H_a\prec H$ with the predicates for the rank levels and their records. This ensures the existence in $A_a$ of cofinal maps of all required lengths to ordinals below $a$ whenever those lengths are the true cofinalities in $M$.

At every remaining witness of critical point $c(\tau)$ we have

$$
   \sigma<\tau,\quad\sigma\text{ infinite regular},\quad p(\sigma)=\sigma
      \quad\Longrightarrow\quad c(\sigma)<c(\tau).
$$

Take a strictly increasing sequence of length $\sigma$ in $D_\sigma\cap a$, starting above $\sigma$ and at each step going above the preceding images under $p$. Its supremum $z<a$ has cofinality $\sigma$. Since $p$ fixes $a$ and $\sigma$, it fixes $z$ by closure and continuity. The restriction of $p$ to $A_z$ is a witness of critical point $c(\tau)$ there. The minimum critical point for the maps fixing $\sigma$ at that level is read from the record at $z$ in $A_a$. It is fixed by $p$, so it is strictly less than $c(\tau)$. It is at least $c(\sigma)$ since $z\in D_\sigma$.

## The first value recurring at arbitrarily large regulars

Let $b$ be the least value of $c$ occurring unboundedly often. This exists by regularity of $\Theta$. Choose a regular $R>\lambda$ so high that $c(\sigma)\ge b$ at every regular $\sigma\ge R$. At all $\tau>R$ with $c(\tau)=b$ the chosen maps have no fixed regular in $[R,\tau)$. We may name the true regular-cardinal predicate below each index in the records, since it is preserved by the true shifts, or use correctness at the reflecting heights in the preceding paragraph.

For such a witness $p$, start at any regular $R\le x<\tau$. Then

$$
  \zeta=\sup_{n<\omega}p^n(x)<\tau
$$

is a fixed limit of regular cardinals of cofinality $\omega$. The first regular above $\zeta$ is exactly $\tau$, since otherwise it too would be fixed. Hence the same $\zeta$ is obtained from every such $x$, namely the supremum of all regular cardinals below $\tau$. No ordinal in $[R,\zeta)$ can be fixed since it would bound the orbit of $R$.

In particular the set of $\tau$ realizing the first cofinally recurring value is unbounded but leaves a gap at any sufficiently large regular limit of regular cardinals. This last calculation resembles [the successor-cardinal obstruction](../rank-berkeley/02-high-cofinality.md), but uses cofinalities of stationary families of local records rather than the heights of rank segments.

There is a related consequence for successive regulars. If $\sigma$ is the last regular below $\tau$, it is fixed automatically, so $c(\sigma)<c(\tau)$. A descent cannot proceed indefinitely by this rule. At the limit of an increasing countable list, the next regular may have no last regular below it. The preceding paragraph locates precisely one way the minimum can reappear.
