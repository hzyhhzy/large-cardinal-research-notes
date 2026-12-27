# Endpoint audit for the first fork

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This records two plausible but insufficient short arguments. We use the notation of [note 106](../../2026-12-25/Rank-Berkeley-Mahlo.md). Thus

$$
 d(\kappa)=\kappa<e(\kappa)=L,\qquad d\restriction V_\nu=e\restriction V_\nu,
$$

the target $L$ is minimal, and the respective domains $V_\sigma,V_\tau$ have $\sigma\ge G(\kappa)$ and $\tau\ge G(L)$, with $G(x)=\omega^2\cdot (x+2)$. The maps fix $\nu,\delta$ and have critical points below $\delta$. Both $\kappa$ and $L$ are regular uncountable cardinals. Write $A$ for the elementary self-maps of $V_{G(\kappa)}$ fixing $\nu,\delta,\kappa$ and with critical point below $\delta$. Let $c$ be their minimum critical point.

## 1. All images fix the lower point, but this still loses an endpoint

For every $t\in A$, the map $e(t)$ fixes $\kappa$. To see this, put $d_0=d\restriction V_{G(\kappa)}$. This is elementary by restriction to a fixed rank, or because the domain already equals this rank. The application

$$
 w=d_0\cdot t
$$

is a self-map of $V_{G(\kappa)}$. Here one may use [the application lemma](../../2026-12-25/main/83-synchronous-tails.zh-CN.md) or take a cofinal sequence of ranks strictly below $G(\kappa)$ fixed by both maps and transport the restrictions there. The image on each such fixed rank is elementary on that rank. The union is elementary by the application lemma. The application preserves the fixed markers. Its restriction to $V_\nu$ agrees with that of $e(t)$ by taking images of the bounded pieces of $t$ below $\nu$. If $e(t)(\kappa)>\kappa$, the pair $w,e(t)$ gives a smaller target, since $e(t)(\kappa)<L$.

Consequently every $e(t)$ fixes the minimum $c$, by reading the entire low problem inside $V_{G(L)}$. In particular, for a minimizing $t$ its image has critical point $e(c)>c$. The equality $d(c)=e(c)$ implies that $d$ moves $c$. Since $d_0\in A$, we get

$$
 \operatorname{crit}d=\operatorname{crit}e=c.
$$

In particular $\sigma<G(\kappa)+\omega$, since a genuinely higher domain would see and fix $c$. This argument **cannot** conclude $d(c)=c$ at the exact domain $V_{G(\kappa)}$. The definition of $c$ quantifies over the full collection of self-maps of that very rank.

One can also minimize the second image among the maps of critical point $c$ in $A$. If $\delta$ is the least rank Berkeley cardinal and the ranks are high enough for the no-fixed-point conclusion of [note 27](../../2026-12-25/obstructions/27-rank-berkeley-finite-obstructions.zh-CN.md), this minimum is strictly below $d(c)$. Indeed it is fixed by $e(t)$ for a minimizing $t$, whose critical point is $e(c)=d(c)$ and which has no fixed ordinal between that critical point and $\delta$. The minimum second image over the whole low class need not itself have a companion fork.

## 2. Why a successor-width seed is insufficient

If $U$ is derived from an elementary map $j$ at an ordinal seed $\beta$ below $j(\gamma)$, define $R(U)$ as the order type of the regressive product of the nonzero ordinals below $\gamma$ modulo $U$, whenever $U$ avoids zero. This quotient is well-ordered by evaluation at the seed. In particular $R(U)\le\beta$.

Take the seed $\beta=\kappa+\omega<L$ using $e$ on subsets of $\kappa$. Since $e[\kappa]\subseteq\kappa$, the corresponding ultrafilter $D$ is uniform on $\kappa$. It concentrates on ordinals $\alpha+\omega$ with $\alpha$ an uncountable regular cardinal. We have

$$
 R(D)=\kappa+\omega.
$$

The upper bound is evaluation. The eventual constants already have order type $\kappa$. Above them, take the functions $\alpha+\omega\mapsto\alpha+n$ for $n<\omega$, with arbitrary valid values elsewhere. The same calculation at smaller heights shows the issue with using this rank for strict comparisons. Namely, if a map $r$ has $r[\alpha]\subseteq\alpha<r(\alpha)$ at an uncountable regular $\alpha$, the local ultrafilter on $\alpha+\omega$ derived at that very seed $\alpha+\omega$ is concentrated below $\alpha$, yet its regressive rank is still $\alpha+\omega$. The width of the product is therefore exhausted. Nonuniformity alone does not give a strict bound on that rank.

Using instead a closed singular height as seed makes strict local bounds easier in cases of nonuniformity but removes the precise global rank bound needed to identify the rank under both maps. No contradiction has been obtained by this change.
