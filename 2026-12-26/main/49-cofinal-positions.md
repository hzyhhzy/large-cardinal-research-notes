# 49. A repeated finite count and the remaining one-height case

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

A conditional consequence of [48](48-counting-profiles.md), [the local realizations](../reinhardt/51-independent-descriptions.md) and [the reading lemma](../reinhardt/58-orders-of-readings.md). This does not refute ZFR.

## Preliminary conventions

Use the pure setting of 48 and a sufficiently large fixed lower rank. All subsequent local domains are limit ranks strictly above that bound. All memberships and truth evaluations on lower ranks, including those of a marked elementary map at a lower limit rank, are absolute. Only a finite overhead above the lower limit is needed, as in [52](../reinhardt/52-nested-height-tests.md).

Every realization has a full-range table $A=H|V_p$, a subset $T=H(A)\subseteq\eta$, and a shortest true prefix $b=H|V_q$ with $H(b)=T$. Here $b\in V_p$ and $q<p$, by the table test. List, in order of first appearance, the distinct entries

$$
           t(t|V_\alpha),\qquad t|V_\alpha\in\operatorname{dom}t
$$

for a table $t$ whose domain is a rank segment. Only use $\alpha$ up to its height. Write $s_t$ for the resulting list and $l(t)$ for its length, defaulting to the empty list for malformed objects. Then $s_b$ is an initial segment of $s_A$, with strict inequality

$$
                       h=l(b)<r=l(A)<\lambda .
$$

Indeed $T$ occurs on the list from $A$ and not from $b$. Its index there is at least $h$. We do **not** need the claim that its index equals $h$, which would require checking exactly which immediate predecessors are in the domain of $b$.

For any ordinal definition $F(t)$ available in the transfer language at this realization, we have

$$
                 F(A)<r\quad\Longrightarrow\quad F(A)< h.
                 \tag{1}
$$

The comparison with the list length transfers to $b$. For each $\xi<\eta$, compare the $\xi$-th bit of $s_t(F(t))$ using an individual reading of $\xi$. These are subsets of $\eta$ in both tables, so the two entries agree. The two indices agree because the shorter list is an initial segment of the longer and neither has a repetition. This argument uses no uniform sequence of reading functions in the range. The available language includes any fixed constants, and any construction computed inside the realizing rank from them and $t$. Recall the set-satisfaction argument of [56 §3](../reinhardt/56-every-later-marker.md) for converting such a construction into one source test at a time.

In particular, write

$$
 w(e)=\text{the position of }T\text{ in }s_A .
$$

Then $h\le w(e)<r$, so **no** available ordinal definition at $A$ can equal or exceed $w(e)$ while remaining below $r$. The same proof works with any individual earlier table $b'$ of trace $T$, replacing $h$ by $l(b')$ whenever this is useful.

## Two ways to score a table

Use a length $\Theta>\lambda+1$ fixed with the constants. For prescribed low sets $D_j$ for $j<i$, a realization $e$ at $\sigma$ passes $C_i$ if for all $j<i$ the score set $W_j^\sigma$ in its rank equals $D_j$. Also require a single earlier limit $\delta<\sigma$ above the lower bound such that $W_j^\delta=D_j$ already holds for every $j<i$. Each $W_j^\sigma$ uses the exterior data $D_k$ only for $k<j$. For a limit ordinal $\rho$ write

$$
 X_i^\rho(t)=\{w(f): f\text{ realizes }t\text{ at }\rho
                                      \text{ and passes }C_i\}.
$$

Use only the local tests and the fixed low tables. Put $t\in W_i^\sigma$ in either of two situations.

1. There are two heights $\rho<\tau<\sigma$, a realization $f$ of $t$ at $\tau$ passing $C_i$ with $f(\rho)=\rho$, and $w(f)\in X_i^\rho(t)$.
2. At one height $\rho<\sigma$ the set $X_i^\rho(t)$ is nonempty and has supremum $l(t)$.

Define $D_i$ by the same rule without an upper height bound. These definitions are ordinary set recursion as in [52](../reinhardt/52-nested-height-tests.md). The $D_i$'s decrease since the realization requirements increase. For any set of stages all score sets are computed correctly in every sufficiently high rank, using the external earlier data. For each positive entry bound the least height by which the one or two required earlier heights can be seen. This needs no simultaneous choices of witnesses. As usual $L^\sigma$ denotes the calculation inside $V_\sigma$ with the rank's own earlier outputs. Then $C_i$ gives $L^\sigma|i=\vec D|i$.

Each $D_i$ is nonempty. In fact take two different sufficiently high prescribed limit heights, put them into the parameters of a fresh run producing one realization fixing both, and restrict it to both. All the local data can be taken the same. Choose both heights above a common earlier limit with all scores correct. Both restrictions pass all the required accuracy tests, so they give the first alternative.

Write $r_i=\min\{l(t):t\in D_i\}$. These are nondecreasing and below $\lambda$, so choose the first $i$ with

$$
                         r_i=r_{i+1}=r.
$$

Fix any $A\in D_{i+1}$ of length $r$.

## The first alternative cannot cause this repetition

Suppose $\rho<\sigma$ witness the first alternative for $A$, with a later realizing map $e$ at $\sigma$. Use $b,h,T,w(e)$ as above for this $e$. At $V_\sigma$, for a variable $t$, take the first index $k$ at which the minimum length in the internal sequence $L^\sigma$ equals $l(t)$. Require that it exists, with $k+1<\Theta$. Use defaults after empty sets. At $A$ this gives $k=i$. At $b$ it gives $k<i$, by transfer of existence, monotonicity, and $l(b)<r$. All earlier data needed to compute $X_{k+1}^\rho(t)$ are therefore actual for either $t$.

Importantly $\rho$ is fixed by the map at $\sigma$, so it can be used as a parameter. By the common position assumption $w(e)\in X_{i+1}^\rho(A)$. Applying (1) to the supremum of $X_{k+1}^\rho(t)$ forces

$$
               X_{i+1}^\rho(A)\ne\varnothing,\qquad
               \sup X_{i+1}^\rho(A)=r .
$$

These properties transfer to $b$ with the corresponding index $k<i$. This gives the second score for $b$ at $k+1$, hence $r_{k+1}\le l(b)=r_k$. The resulting earlier repetition is impossible. It would not suffice here to know that some earlier realization had the same position at an arbitrary height without a way to name that height.

## The surviving case

We obtain a realization height $\sigma$ with $X_{i+1}^\sigma(A)$ cofinal in $r$. Each realization of this table qualifying at this stage has no fixed limit ordinal strictly between any of its earlier simultaneous accuracy bounds $\delta$ and its height. Otherwise restricting there leaves the same low table and position, and the earlier $\delta$ still certifies all the accurate scores. (Scores with the actual parameters increase to their global upper bounds.) The two heights give the prohibited first alternative.

Thus every qualifying realization of this table has height of cofinality $\omega$. Given any ordinal above its bound $\delta$, repeatedly take the successor of its image. The supremum of this strictly increasing countable sequence would be a fixed limit if it were below the height. Countable continuity is justified there by the entire bounded sequence belonging to the limit rank. The supremum is therefore the height itself.

This is the remaining obstacle: at **one** height of countable cofinality many positions can in principle occur, but the maps of that height cannot directly inspect their own family. A limit length is essential here since (1), applied to the predecessor if there is one, also rules out a successor $r$.
