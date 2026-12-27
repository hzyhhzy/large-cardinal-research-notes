# 01. A shared seed for cofinal first jumps

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

*Working note in ZF. This is a proposal and a collection of conditional implications. No consistency claim.*

A height $\lambda$ is **closed** here if it is an uncountable regular cardinal and every map from a subset of any $V_\xi$, $\xi<\lambda$, to $\lambda$ is bounded. Then $V_\lambda$ satisfies ZF, allowing any fixed extra predicates in Separation and Replacement. For an elementary $t:V_\lambda\to V_\lambda$, write

$$
 t^+A=\bigcup_{\xi<\lambda}t(A\cap V_\xi),\qquad
 F_t=\{\xi<\lambda:t(\xi)=\xi\}.
$$

The predicates used below are sets in the ambient universe. For a closed height, the usual totally Reinhardt condition $\mathrm{TR}(\lambda)$ asks for every $A\subseteq V_\lambda$ a $\kappa<\lambda$ such that arbitrarily high first jumps $t(\kappa)$ occur for $t$ of critical point $\kappa$ with $t^+A=A$. Compare [Bagaria, slide 10](https://events.math.unipd.it/aila2017/sites/default/files/BAGARIA.pdf#page=10).

## The proposed extra condition

Take **one** elementary map

$$
 p:V_{\lambda+1}\longrightarrow V_{H+1},\qquad
 \operatorname{crit}(p)=\lambda,\qquad p(\lambda)=H.
$$

Ask that for every $A\subseteq V_\lambda$ there is a $\kappa<\lambda$ such that for every $\xi<\lambda$ there is an elementary $t:V_\lambda\to V_\lambda$ satisfying

$$
 \operatorname{crit}(t)=\kappa,\qquad t(\kappa)>\xi,\qquad
 t^+A=A,\qquad \boxed{p(t)(\lambda)=\lambda.} \tag{S}
$$

Here $t$ is its graph. Equivalently $F_t\in U$ for the one normal measure

$$
 U=\{X\subseteq\lambda:\lambda\in p(X)\}.
$$

This asks for no function choosing the witnesses, and no arbitrary subset of $V_{\lambda+1}$ is named. The latter change would be fatal by the [countable obstruction](../../2026-12-25/main/63-countable-test.zh-CN.md).

Both heights are closed. Indeed, $p$ fixes every member of $V_\lambda$ by rank induction. A putative cofinal function on a bounded-rank domain has graph in $V_{\lambda+1}$. The image of its domain and all values are unchanged, so it cannot stay cofinal. Closure transfers to the top ordinal $H$. This also gives regularity.

## Why the same critical point matters

The version with a variable critical point arbitrarily high below $\lambda$ follows already from $\mathrm{TR}(\lambda)$ and the bare map $p$.

To see this, let $q=p(t)$, elementary on $V_H$ and extending $t$ on $V_\lambda$. For any $\beta<H$, there is a fixed limit $\Gamma\in(\beta,H)$ of $q$, by iterating “take the image and add one” and passing to the supremum at $\omega$. For $T=q\restriction V_\Gamma$, the maps $T_n=q^n(T)$ eventually fix $\beta$. Indeed the set of ordinals below $\Gamma$ moved infinitely often is fixed by $q$, since applying $q$ drops the first term of this sequence. If that set were nonempty, its minimum would be fixed by $q$ and therefore by all $T_n$.

Take $\beta=\lambda$. Put $t_n=\bigcup_{\alpha<\lambda}t^n(t\restriction V_\alpha)$. The same bounded-union definition transfers via $p$, and $p(t_n)\restriction V_\Gamma=T_n$. For sufficiently late $n$, $T_n$ fixes $\lambda$, so its restriction to $V_\lambda$ is elementary and equals $t_n$. This is all that is needed here. Furthermore $t_n^+A=A$, since $t(A\cap V_\alpha)=A\cap V_{t(\alpha)}$, and applying $t^n$ to these bounded identities gives cofinally many sections. The critical point has changed to $t^n(\operatorname{crit}t)$. Taking a marker for an ordinal below $\lambda$ as part of $A$ forces the original common critical point of a cofinal-jump family above that ordinal. Thus late tails yield arbitrarily high critical points with the shared seed. They give no common critical point for an unbounded collection of first jumps.

## What (S) buys

Let

$$
 B=\{p(f)(\lambda): f:\lambda\to V_\lambda\}.
$$

This set contains every $A\subseteq V_\lambda$, via $f(\alpha)=A\cap V_\alpha$. Fix finitely many members of $B$. Include the graphs of their representing functions in a tagged low predicate $A$. A witness $t$ to (S) then has $t(f(\alpha))=f(t(\alpha))$ for all $\alpha$. By transfer $q=p(t)$ fixes $p(f)(\lambda)$. Moreover $q(A)=A$, using $q(\lambda)=\lambda$ and the cofinality of $q[\lambda]$ in $\lambda$.

Consequently any fixed finite tuple of such parameters and any further low predicate admit a common critical point and cofinal first jumps by selfmaps of the **same** $V_H$ fixing that tuple, that predicate and $\lambda$. The eligible critical points meet every club $C\subseteq\lambda$: also require $q(C)=C$. If $\kappa$ is outside $C$, the first member of $C$ above $\sup(C\cap\kappa)<\kappa$ would be fixed by all these maps, obstructing cofinal jumps. If $C\cap\kappa$ is empty use $\min C$.

In particular $V_H$ has the following two properties at $\lambda$.

1. It satisfies the strengthened totally Reinhardt assertion in which the maps witnessing a common critical point and cofinal jumps must act on $V_{\lambda+\omega}$ and fix $\lambda$ and the prescribed $A\subseteq V_\lambda$. Restrict $q$ to that level.
2. It sees $\lambda$ as rank Berkeley, even allowing any given low predicate as an extra parameter on ranks above $\lambda$. For $\beta\in(\lambda,H)$, choose $q$ with sufficiently high critical point below $\lambda$ and use the late $T_n$ above with $\Gamma>\beta$. They fix $\beta,\lambda,A$, with critical point $q^n(\operatorname{crit}q)<\lambda$.

Thus **stationarily many** $\alpha<\lambda$ have both properties as computed in $V_\lambda$. Indeed for every club $C\subseteq\lambda$, $\lambda\in p(C)$, and the assertions about $V_H$ pull back along $p$ to a witness in $C$. The second conclusion without the common-jump requirement is also available from the bare pair by the previous section. These are lower bounds, not a separation from that pair.

## A test that the seed must fail

Already with variable critical points and all low predicates, no member of the definable closure in $V_H$ of $\{\lambda\}\cup B$ can be the local Ketonen rank $\rho(U)$ used in [the countable obstruction, Sections 2–3](../../2026-12-25/main/63-countable-test.zh-CN.md). Otherwise encode its finitely many defining low representatives in $A$. Among all nontrivial elementary $t$ with $t^+A=A$ and $F_t\in U$, take one of least critical point. Then $q=p(t)$ fixes $\lambda,A,\rho(U)$, hence fixes $U$ by the rank comparison there. In $V_H$ the critical point chosen is definable from $\lambda,A,U$. It must be fixed by $q$, but $q$ extends $t$. This rules out augmenting (S) by a low canonical choice of the supporting measure. It also shows why replacing the low input with a predicate coding an arbitrary measure breaks the proposal.

The reasoning does not supply a lift for an arbitrary measure satisfying the low fix-set condition by itself. Minimizing over all such measures may produce one that has no actual outer map.
