# 25. Stationary copies of the endpoint of a minimal fork

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This returns to the colour in [11](11-preserved-local-colors.md) and the argument of [106](../../2026-12-25/Rank-Berkeley-Mahlo.md). The refutation remains open. The stationarity step uses [Goldberg, *Measurable cardinals and choiceless axioms*, Theorem 3.3](https://arxiv.org/pdf/2106.05916#page=12) and the consequence for Reinhardt embeddings stated in its introduction.

Use $A_m,\lambda,\mu,\mathcal F,G$ from note 11. Thus $G(y)=\mu+\omega^2\cdot(y+1)$. Take a limit $\nu>\mu+\omega$ sufficiently large that on every regular cardinal above $\nu$ a union of $\mu$ nonstationary sets is nonstationary. This use of the club filter is important in the absence of choice. We may increase $\nu$ as desired.

**Fix $\nu$ before forming the colour.** For $y\le\nu$ set $\Gamma(y)=0$. For $y>\nu$, in the tests of note 11 additionally require the maps to fix $\nu$. At every sufficiently late $m$, the true $A_m$ fixes both $\nu$ and $y$. The nondefinability argument of note 3 permits $\nu$ among the ordinal parameters. The same proof as in note 11 gives genuine disagreements and preservation of $\Gamma\restriction y$, because the additional named ordinal is fixed. Every sufficiently late $A_m$ preserves the modified $\Gamma$ as a class predicate by the finite-tail definition in note 11. No bound on the modified colour by the original one is required.

## The fork

Consider pairs of elementary maps $d:V_\sigma\to V_\sigma$, $e:V_\tau\to V_\tau$, each of critical point below $\lambda$, fixing $\lambda,\mu,\nu,\mathcal F$ and agreeing on $V_\nu$. For the input $x$ require

$$
 \nu<x\le d(x)=\kappa<e(x)=L,\quad
 G(\kappa)\le\sigma,\quad G(L)\le\tau,\quad
 d(\Gamma\restriction x)=\Gamma\restriction\kappa,\quad
 e(\Gamma\restriction x)=\Gamma\restriction L.                    \tag{1}
$$

There is such a pair. Take high initial-cardinal-height selfmaps preserving every available prefix of $\Gamma$ in the sense of (1) and satisfying the individual parameter requirements. If their values were bounded at each input, the recursion starting at $\nu+1$ and at each successor going strictly above all the possible images of the previous term would define a strictly increasing continuous sequence of length $\lambda+1$ from $\Gamma$ and the fixed parameters. A late $A_m$ fixes this sequence as an object. Arbitrarily high initial cardinals are fixed by this $A_m$ by taking cardinals above fixed points. Its appropriate restrictions are among the maps considered. At index $\operatorname{crit}(A_m)$ one gets the contradiction of 106 §1. Thus at some $x$ the possible images are unbounded. The low restrictions form a set, so a disagreement with identical low restrictions exists at $x$. An infinite initial-cardinal height above $\nu$ accommodates $G$ of each smaller ordinal.

Minimize the upper image $L$. For $y>\nu$ let $\mathcal H_y$ consist of the elementary selfmaps of $V_{G(y)}$ of critical point below $\lambda$ fixing $\lambda,\mu,\nu,\mathcal F,y,\Gamma\restriction y$. These sets are nonempty by late $A_m$. As in 106 §2, $x=\kappa$. Indeed if $x<\kappa$, take $t\in\mathcal H_x$ of least critical point $m(x)$. Its images $q=d(t),p=e(t)$ lie in $\mathcal H_\kappa,\mathcal H_L$, respectively, and agree on $V_\nu$ by bounded restriction. If $p(\kappa)=\kappa$, then $p$ fixes $\Gamma\restriction\kappa$ and the least critical point $m(\kappa)$ defined from the named data. This point is $d(m(x))=e(m(x))=\operatorname{crit}p$, a contradiction. All the computations at $\kappa$ have the needed margin since $G(x)+\omega$ is in the source of $d$ and so $G(\kappa)+\omega$ belongs there as well. If $p(\kappa)>\kappa$, the pair $q,p$ at $\kappa$ has smaller upper image and satisfies the prefix condition by restriction.

The same minimality gives $d\restriction\kappa=e\restriction\kappa$ on ordinals, since the prefix condition restricts to every smaller input. Thus $\kappa$ is regular by the cofinal-map argument of 106 §3, and

$$
                      U=\{Y\subseteq\kappa:\kappa\in e(Y)\}
$$

is an ultrafilter extending the club filter. Write $\gamma=\Gamma(\kappa)$.

## Transport at the exact lower height

For every $t\in\mathcal H_\kappa$ set

$$
       q_t=d\cdot t\text{ on }V_{G(\kappa)},\qquad p_t=e(t).
$$

Even if $\sigma=G(\kappa)$, the first map is meaningful. Restrict $d$ to the fixed rank $V_{G(\kappa)}$ and apply it to all bounded restrictions of $t$. To verify elementarity, for a fixed formula $\varphi$ and $\alpha<G(\kappa)$ take the set of tuples in $V_\alpha$ satisfying $\varphi$ over $V_{G(\kappa)}$. This set is an element of $V_{G(\kappa)}$ and is defined there by the single formula $\varphi$. The map $d$ carries it to the analogous set at $d(\alpha)$. Apply $d$ to the preservation assertion for $t\restriction V_\alpha$ between the two such sets at $\alpha,t(\alpha)$. Cofinality of the $d(\alpha)$ proves the claim. This avoids any Collection assumption on $V_{G(\kappa)}$. The map $e$ has room for $t$ as an object because $G(L)>G(\kappa)+\omega$.

Consequently $q_t,p_t$ belong to $\mathcal H_\kappa,\mathcal H_L$ and agree on $V_\nu$. The minimality argument at input $\kappa$ now gives

$$
                p_t(\kappa)=\kappa,\qquad
                q_t(\gamma)=p_t(\gamma)=\gamma.                   \tag{2}
$$

Indeed $p_t$ fixes $L$ and $\Gamma\restriction L$, so fixing $\kappa$ forces it to fix $\gamma$. Agreement on the low rank suffices for $q_t$. In particular one may take $t=d\restriction V_{G(\kappa)}$ in (2).

We must have $d(\gamma)>\gamma$. Otherwise (2) and $q_t d=d t$ would give $t(\gamma)=\gamma$ for every $t\in\mathcal H_\kappa$. For sufficiently large $m$ the map $A_m$ fixes $\kappa,\nu,\gamma$. Take a rival in the modified $W_{m,\kappa}$ disagreeing at $c_{m,\kappa}\le\gamma$. The rival belongs to $\mathcal H_\kappa$ and moves $\gamma$. In fact $d(c_{m,\kappa})>\gamma$, since the two transported maps agree at $\gamma$ and have the same low tag and canonical surjections, but differ at $d(c_{m,\kappa})$.

## Stationary copies

For any finite list $t_0,\ldots,t_{k-1}$ in $\mathcal H_\kappa$ there are stationarily many regular cardinals $\eta\in(\nu,\kappa)$ with

$$
 \Gamma(\eta)=\gamma,\qquad d(\eta)>\eta,\qquad
                       q_{t_i}(\eta)=\eta\quad(i<k).               \tag{3}
$$

They can also be taken to be closure points of $d\restriction\kappa$. In particular for $t=d\restriction V_{G(\kappa)}$ this gives points moved by $d$ and fixed by its square under application.

To prove (3), put

$$
 Z=\{\eta\in(\nu,\kappa):\eta\text{ is regular and }
                                 t_i(\eta)=\eta\ (i<k)\},
 \qquad T=\{\xi<\mu:Z\cap\Gamma^{-1}\{\xi\}
                                  \text{ is stationary in }\kappa\}.
$$

By (2), $Z\in U$. By the club completeness chosen above, $Z\cap\Gamma^{-1}[T]\in U$ as well. Therefore $\gamma\in e(T)=d(T)$, since $T\subseteq\mu$. The set $d(T)$ is computed from $\Gamma\restriction\kappa$ and the ordinal restrictions $q_{t_i}\restriction\kappa=d(t_i\restriction\kappa)$. This computation uses only sets well inside the domain of $d$. It gives stationarity as required. If any such $\eta$ were fixed by $d$, the invariance of $\Gamma\restriction\kappa$ would give $d(\gamma)=\gamma$, which was excluded above.

The argument does not produce a smaller fork in (1). At the stationary copies the maps $d$ and $d\cdot d$ have different low actions. One needs a second map **with the low action of $d$** fixing one of these $\eta$ to get that contradiction.
