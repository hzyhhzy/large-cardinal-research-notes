# 5. Critical colors of arbitrarily long histories

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

**Status.** This note gives necessary conditions under ZFR. It makes no inconsistency claim. The single history is immediate from eventual stabilization. The strictly increasing array uses the square-root fork.

Throughout put $\lambda=\kappa_\omega(j)$. Let $\nu\ge\lambda$ be any limit ordinal fixed by $j$. These can be arbitrarily large, since the supremum of the finite orbit of an ordinal is fixed. When using [the fork](04-pruning.md), choose the low graph and the cut of [note 3](03-one-step-obstruction.md) with $\rho=\nu$ and $X=V_{\nu+1}$. Thus $d,e$ agree on $V_\nu$, both fix $\nu,\lambda$, and $h$ lies well above $\nu$. In the single-history version one can simply take any sufficiently large limit $h$.

## One history

Use the class of set witnesses $t:V_h\to V_h$ elementary, fixing $\lambda,\nu$, with critical point $c<\lambda$ and

$$
                       \sup_{n<\omega}t^n(c)=\lambda .
$$

Such a $t$ moves **every** ordinal in $[c,\lambda)$, because any fixed point above $c$ bounds the critical orbit. All sufficiently late shifts $j_m\restriction V_h$ qualify. The shifts, eventual stabilization, and the language of the ambient theory are as in [note 1](01-iterated-cut.md).

Define $c:\nu\to\lambda$ recursively by

$$
 c(\eta)=\min\{\operatorname{crit}(t):
      t(\eta)=\eta,\quad t(c\restriction\eta)=c\restriction\eta\}
$$

over these witnesses. This is a genuine recursion. The earlier history is definable over $V$ from $h,\lambda,\nu,\eta$. All sufficiently late shifts fix these ordinal parameters, hence preserve that history as a single set. The rank of the history is below $h$. It follows that the defining class of witnesses is nonempty. The same proof allows any prescribed finite list of additional ordinal parameters below $h$, or a uniformly definable auxiliary object in $V_h$ computed from the displayed parameters.

For every $\eta<\nu$, any minimizing witness $t$ thus satisfies

$$
  \xi<\eta,\quad t(\xi)=\xi\quad\Longrightarrow\quad
                 c(\xi)<c(\eta).
$$

More generally, every ordinal less than $\lambda$ uniquely definable over $V_h$ from the earlier history and objects fixed by $t$ is below $c(\eta)$. Parameters in $V_{c(\eta)}$ are available. In particular, if $\eta$ is regular uncountable then $c(\eta)$ strictly bounds the colors occurring stationarily often below $\eta$ on ordinals of cofinality $\omega$, by closure points of $t$ and continuity there. This last reasoning need not apply at $\operatorname{cf}\eta=\omega$.

## Finite prefixes and the actual branch

Use $\mathcal C_h$, tests, and the actual branch $b$ of [note 4](04-pruning.md). For each finite sequence $s$ of rank classes simultaneously define $c_\eta(s)$, for $\eta<\nu$, to be the minimum critical point of a witness as above which also passes $s$, fixes $\eta$, and fixes each object

$$
     H_\eta(u)=\langle c_\xi(u):\xi<\eta\rangle
             \qquad(u\text{ an initial segment of }s,\ \text{including }s).
$$

All histories are in $V_h$. Their recursion and the minimum are uniformly computed over $V_{h+\omega}$ from $h,\lambda,\nu,\eta,s$, since the tests and all function graphs fit there. For a given $s$, all its finitely many entries are definable from $h$ and their ordinal ranks. A sufficiently late shift fixes these parameters and all the displayed histories. It passes each entry by the rank argument of note 4. This proves existence and justifies the recursion without choosing witnesses simultaneously. The proof works equally with additional uniformly computed objects of rank below $h$, attached separately to each prefix and previous history.

Along any branch these critical points are nondecreasing under extension of the prefix, by inclusion of the sets of witnesses. On the actual branch the stronger conclusion is

$$
               c_\eta(b\restriction n)<c_\eta(b\restriction(n+1))
                    \qquad(n<\omega,\ \eta<\nu).
$$

Indeed, if there were equality with common value $c$, choose $t$ witnessing the right side. Then $r=e(t)$ fixes $k=d(h)$, $d(b\restriction n)$, $\lambda,\nu$, and $d(\eta)=e(\eta)$. Consequently it fixes the uniquely computed value $d(c_\eta(b\restriction n))=d(c)=e(c)$. That value is its critical point, a contradiction. This uses only the relocation argument proved in note 4. In particular one need not assume that $r$ fixes the last test entry.

Every witness to $c_\eta(b\restriction n)$ with critical point $c$ simultaneously forces

$$
  t(\xi)=\xi,\ \xi<\eta,\ i\le n
      \quad\Longrightarrow\quad c_\xi(b\restriction i)<c .
$$

For a fixed finite prefix, one may include the entire histories of **strictly shorter** prefixes as additional tests. They are uniformly available by recursion first on the prefix length and then on $\eta$. One cannot include the entire current history, as its value at $\eta$ would then have to be fixed.

## A limitation

No simultaneous selection of the witnesses is used. Nor does a witness for one prefix have to pass all infinitely many entries of $b$. In particular, the last strict inequalities alone are compatible with a countable sequence of critical points cofinal in $\lambda$.
