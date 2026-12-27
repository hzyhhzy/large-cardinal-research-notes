# 32. End extensions and the least disagreement in a family of pairs

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Consider replacing the tags in [31](31-reindexing-the-colour-by-closed-points.md) by ordinals moved or by disagreement inputs of two maps. For the latter version an original rival can supply the initial pair. There is no need to minimize an initial fork to produce a moved colour. The reduction to one sequence of ordinals gives a constraint on its last jump but the argument below does not exclude the jump.

## The test and its inheritance

Use $\tau,\nu,\Gamma,G$ from 31. For every sequence $P$ of ordinals below $\mu$ of length at most $\mu$, test pairs $r,s$ of elementary selfmaps of $V_{G(z)}$, for $z>\tau$, as follows.

* They have critical points below $\lambda$, fix $\lambda,\mu,\mathcal F,\tau,z,\Gamma\restriction z$, and agree on $V_\lambda$.
* They have the same square under application. It suffices to require equality of the squares on $\mu$ with the common-value identity at each map's range.
* With $\sqsubseteq$ denoting initial segment including equality, require

$$
                            P\sqsubseteq r(P),\qquad P\sqsubseteq s(P).
$$

One can impose the first two requirements on the original witnesses in $W_{m,z}$ without changing the argument in 11. Here the common square need not be a specified true map. Agreement at $\beta<\mu$ implies agreement below $\beta$, by the canonical partial surjections. At a first split $\beta$ the two maps moreover satisfy

$$
                    r(i)=s(i)<\beta\qquad(i<\beta).                \tag{1}
$$

Indeed at a common value the maps agree again, by the square identity.

The last requirement is inherited by shorter prefixes. If $P\sqsubseteq Q\sqsubseteq h(Q)$, then $h(P)$ and $P$ are both prefixes of $h(Q)$, with the length of $h(P)$ at least that of $P$. This also gives the transfer needed in a descent. If $P\sqsubseteq r(P)$ and $h$ passes the test with $r(P)$, it passes the test with $P$. A condition just asking for inclusion of one arbitrary set in its image would not give this argument.

## Reading all the thresholds at a single height

Write $A_P(\xi,y)$ for the set of disagreement inputs in $\mu$ realized by some pair in a test at a height indexed by $z\in(\xi,y)$, with $\xi>\tau$. These sets are final segments of $\mu$, possibly empty. Define $D_P,b_P,C_P(y),b_P(y)$ as in 31. Use the common lower bound $\tau$ in place of $a_F$ there since all $P$ have rank below $\tau$. There is a closed unbounded class of $x$ satisfying

$$
                 C_P(x)=D_P,\qquad b_P(x)=b_P
                   \qquad\text{for all the parameters }P .
$$

The first part of 31 alone gives this assertion. Alternatively, for each $P$ and every disagreement input occurring at arbitrarily large $z$, take the next such $z$ above each ordinal. Close under these uniformly bounded next-point functions, and exceed the bounds for the remaining inputs. Choose such an $x$ of uncountable cofinality, for instance the value of the continuous enumeration at $\operatorname{crit}j$.

Construct a sequence $P_\mu$, with $P_i=P_\mu\restriction i$, by

$$
              \zeta_i=\min(D_{P_i}\cup\{\mu\}),\qquad
              P_{i+1}=P_i{}^\frown\langle\zeta_i\rangle .            \tag{2}
$$

Use a temporary coding of the empty value $\mu$ if needed, allowing entries $\le\mu$ in the tests. The verification below shows that the empty value is never reached. Equivalently one may stop at the least empty stage and use the partial recursion there. Compute also $\zeta_\mu$. The sequence is nondecreasing by the inheritance observation. All computations through $\mu$ can be made in $V_{G(x)}$ using $\Gamma\restriction x$, by replacing the $D$'s by the local $C$'s.

Put $\gamma=\Gamma(x)$. Use a late true $A_m$ fixing $\tau,x,\gamma$ and a rival $B\in W_{m,x}$ at their first split $c=c_{m,x}\le\gamma$. Both maps fix $P_\mu$ and hence end-extend every $P_i$. They have cofinally many common fixed points $z$ below $x$ since $\operatorname{cf}x>\omega$: start above a prescribed point and iterate simultaneous strict upper bounds countably often, then take the supremum. At these $z$ the restrictions still satisfy the same tests. In particular they preserve $\Gamma\restriction z$, and the common square property restricts to the smaller fixed ranks. This puts $c$ into every $C_{P_i}(x)$, including $i=\mu$. Because $\zeta_\mu$ itself is locally definable from the fixed parameters, the true map and the rival agree there. Consequently

$$
                   \zeta_i\le\zeta_\mu<c\le\gamma<\mu .             \tag{3}
$$

## What a minimizing pair sees

For a fixed $j\le\mu$, take a pair in the test for $P_j$ at some $z>x$ disagreeing at $\gamma$, minimizing

$$
                              Y=\max(r(x),s(x)).
$$

Such pairs exist by (3). We have $x<Y<z$ since both fixing $x$ would make them both fix $\gamma$. Let $\beta$ be their first split. To have $\beta\ge\zeta_j$, choose $x$ above all $b_P$, as we may in the preceding construction.

For $k=r$ or $s$ the test on all smaller heights is absolute in its domain. Thus

$$
                   C_{k(P_j)}(k(x))=[\,k(\zeta_j),\mu\,).
$$

If $k(x)>x$ then $k(\zeta_j)>\gamma$. Otherwise a pair witnessing disagreement at $\gamma$ can be found with height index strictly between $x$ and $k(x)$, and it passes the $P_j$ test by the prefix argument. This contradicts minimality. Since $\beta\le\gamma$, applying (1) gives

$$
           \boxed{\ \beta=\zeta_j,\qquad
               k(x)>x\ \Longrightarrow\ k(\zeta_j)>\gamma.\ }     \tag{4}
$$

In particular if $i<j$ and $\zeta_i=\zeta_j$, then

$$
                       k(x)>x\ \Longrightarrow\ k(i)\ge j .       \tag{5}
$$

Otherwise $k(\zeta_i)=\zeta_{k(i)}=\zeta_j$ by the prefix condition and monotonicity. When $\zeta_j\le j$, (1) and (5) force the first occurrence of $\zeta_j$ in this sequence to be at an index at least $\zeta_j$. This observation alone allows the first occurrence to be exactly at that index.

For $j=\mu$ both maps fix $P_\mu$ as an object. They agree on every ordinal below $\mu$ uniquely specified by that object and the fixed parameters in their common domain. Thus (4) implies

$$
                      \sup_{i<\mu}\zeta_i<\zeta_\mu .               \tag{6}
$$

The strict inequality uses (3), so the supremum is an ordinal below $\mu$. The same conclusion holds at any $j$ fixed by both minimizing maps. A related consequence of (5) is that if $i$ is the first index with $\zeta_i=\zeta_{i+1}$, then $\zeta_{i+2}>\zeta_{i+1}$ when defined. Indeed the first occurrence of two adjacent equal entries can be recognized in every extension of $P_{i+2}$, forcing $i$ to be fixed.

The length of the compressed sequence of strict increases through $\mu$ is at most $\zeta_\mu+1<c$ (the latter since $c$ is a limit). This is a bound by the **original** first split. It need not be below the new split $\zeta_\mu$. Furthermore equalities in the middle of the sequence need not force equalities at $\mu$. These are the remaining difficulties with replacing the entire history by its compressed version.
