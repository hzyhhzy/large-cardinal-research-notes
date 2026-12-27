# 46. Short lists of disagreement ranks for low labels in ZFR

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is a conditional obstruction, not a refutation. The subtlety is the choice of the predicate to be held fixed in a test for ultrafilters.

## Parameters

Use [the root calculation](../reinhardt/11-preserved-local-colors.md) with finite parameters as in [45](../reinhardt/45-ambient-row-at-the-escape.md). Assume its consequences. We have $\lambda<\mu<\nu$, with $\nu$ regular, $H>\nu+\omega^2$ initial, and a finite tuple $p$ including these ordinals and the low coding data. All members have rank below $H+\omega$. Write $B=V_{H+\omega}$. The colour $\Gamma:\mathrm{Ord}\to\mu$ is computed with root height

$$
 D(\eta)=H+\omega^5\cdot(\eta+1).
$$

The proof in note 11 uses the common fixed cut $H+\omega^5\cdot\eta+\omega$ in the enlarged interval. Each ordinal is fixed by all sufficiently late shifts $A_m$. They have critical point below $\lambda$, and sufficiently late ones fix $p$ and are elementary with the class predicate $\Gamma$. Every ordinal below $\mu$ uniquely definable in $V_{D(\eta)}$ from $p,\eta,\Gamma\restriction\eta$ is strictly below $\Gamma(\eta)$.

Let $Q(\eta)$ be any low label of rank below $\nu+\omega$ for $\eta>H+\omega$, uniformly computable from these same parameters over $V_{J(\eta)}$, where

$$
 G(\eta)=H+\omega^3\cdot(\eta+1),\qquad J(\eta)=G(\eta)+\omega^2.
$$

For $\xi<\eta$, $J(\xi)+\omega<G(\eta)$. We only need labels at regular cardinals, and use a default elsewhere.

## A fork respecting the label

At $a>H+\omega$ let $\mathcal H_a$ be the elementary selfmaps of $V_{G(a)}$ fixing $p,a,\Gamma\restriction a,Q(a)$, of critical point below $\lambda$. The last two marks are actual parameters. The domain need not compute its own label. Such maps exist by restricting late shifts.

Use the least upper image proof of [106](../../2026-12-25/Rank-Berkeley-Mahlo.md). Require $d,e$ on limit heights $\sigma\le\tau$ to fix $p$, have critical points below $\lambda$ and agree on $B$. At the tested argument $u>H+\omega$, require

$$
 u\le d(u)=a<e(u)=z,\quad G(a)\le\sigma,\quad G(z)\le\tau,
$$

and require each $h=d,e$ to send $\Gamma\restriction u,Q(u)$ to the corresponding marks at $h(u)$. Smaller arguments inherit these transports by the rank margins.

Such pairs exist. First take maps on initial heights fixing $p$, preserving the restricted colour with critical point below $\lambda$. Images of some ordinal are unbounded. Otherwise define a strictly increasing sequence of length $\lambda+1$ bounding at each successor all images of its preceding value. Reflect the defining formulas with the colour to a sufficiently correct set segment. A late shift fixing this segment height and restricted to a still larger fixed initial height fixes the sequence. This contradicts the bound at its critical point. The restrictions on $B$ belong to a set. For one restriction images are unbounded, so choose two maps with increasing heights and images. Both preserve the labels in question by bounded computation.

Take the smallest $z$. If $u<a$, choose $t\in\mathcal H_u$ of least critical point. Both domains can compute this family and its least critical point. The transports $d(t),e(t)$ belong to the families at $a,z$, have equal low restrictions, and their common critical point is the least one at $a$. If $e(t)$ fixes $a$, it fixes this least critical point by internal computation, impossible. Otherwise the two maps give a smaller upper value at $a$. Thus $u=a=\kappa$.

For $i<\kappa$, $e(i)\le d(i)<\kappa$ by the same minimum. If $\kappa$ were singular, both maps would fix its cofinality, so transferring a cofinal sequence would be impossible. Thus $\kappa,z$ are regular. We may restrict $d$ to $G(\kappa)$. Since the labels are in $B$,

$$
                       Q(z)=e(Q(\kappa))=d(Q(\kappa))=Q(\kappa).
$$

Let $U=\{S\subseteq\kappa:\kappa\in e(S)\}$. It contains every final segment and

$$
 \{\alpha<\kappa:Q(\alpha)=Q(\kappa)\}\in U,\qquad
                      \operatorname{Fix}_\kappa(h)\in U
                           \quad(h\in\mathcal H_\kappa).                 \tag{1}
$$

Use a default for very small ordinals. The first formula follows by definition of the label sequence below the argument. For the second compare $d\cdot h$ and $e(h)$ at $\kappa$ as in [27 §6](../rank-forks/27-unbounded-upper-fork.md). The former is obtained by the bounded application lemma, fixes the supplied marks and lies in $\mathcal H_\kappa$. The latter is in $\mathcal H_z$. They agree on $B$. If $e(h)$ moves $\kappa$, it gives a smaller upper value. Thus $e(h)(\kappa)=\kappa$, as claimed. Also every $f:\kappa\to\nu$ is bounded modulo $U$, since $e(f)(\kappa)<e(\nu)=\nu$, and $e[\nu]$ is cofinal there.

## Compactness at the fixed label

Write $\mathcal W_a(Q(a))$ for all ultrafilters on $a$ containing all final segments and all fixed sets in (1), and such that all $a$-indexed functions to $\nu$ are bounded modulo the filter. A late shift $A$ fixing $a$ and the data fixes each $W\in\mathcal W_a(Q(a))$ individually. Indeed $A(W)$ belongs to the family and contains the fixed set of $A$ on $a$. If $S\in W$ then $A(S)$ intersected with that set is contained in $S$, proving the claim.

Suppose $Q(a)$ is a sequence of length $\nu$. For $i<\mu$, let the test at length $\delta\le\nu$ be

$$
 \{v<a:Q(v)\restriction\delta=Q(a)\restriction\delta,\
                      \Gamma(v)\le i\}\in W
                      \qquad\text{for some }W\in\mathcal W_a(Q(a)).
                                                                    \tag{2}
$$

If it succeeds at all $\delta<\nu$, it succeeds at $\nu$. Otherwise every $W$ fails at some $\delta<\nu$, by boundedness of the first disagreement coordinates modulo $W$. The set of these least failures is fixed as a set and pointwise by a single late shift fixing $a,i$ and the data. It therefore has order type less than its critical point, as witnessed by its increasing enumeration. Since $\nu$ is regular, the failures have a common bound below $\nu$.

More generally this works with any earlier label marker coded by $p,a,\Gamma\restriction a$ and ordinal parameters, used in the definition of $\mathcal H_a$. For a fixed such marker one can bound the failure ordinals for all $i<\mu$ by a single ordinal below $\nu$, applying regularity after the separate argument for each $i$.

For bounded application, if $u,v$ are selfmaps on $V_\theta$ at any limit height, $u\cdot v$ is the union of $u(v\restriction V_\xi)$ for $\xi<\theta$. For each fixed formula, its truth set in $V_\theta$ restricted to tuples in $V_\xi$ is an element, defined by that formula from $\xi$. Transport the preservation equivalence between that set and the one at $v(\xi)$ by $u$. This proves elementarity on the whole union. Also $(u\cdot v)(u(x))=u(v(x))$, which suffices for the common marks. The lower map restricted to $G(\kappa)$ is elementary as the rank is fixed whenever an element of the domain. The upper map $e(h)$ fixes $\Gamma\restriction z$ and therefore carries the earlier restriction and the earlier label at $\kappa$ to those at its image. Its domain has room for the bounded computations there.

## Permanent admissions

Use a recursion on $a>H+\omega$. Assume the full sequences $F^v$ for $v<a$ are available. Form $F^a$ of length $\nu$ by recursion on $\delta<\nu$. Given its prefix at $\delta$, write $P^a_\epsilon$ for the sequence of length $\nu$ obtained by padding its prefix of length $\epsilon<\delta$ with empty sets. Put $i<\mu$ in $F^a_\delta$ just when for some $\epsilon<\delta$ condition (2) holds for the length $\delta$ comparison of the $F$'s using the family $\mathcal W_a(P^a_\epsilon)$. Only $v>H+\omega$ are tested. Here the subscripted family uses the indicated parameter in place of $Q(a)$ in the definition of the maps, without changing the label compared in (2). There is no circularity. Tables of earlier labels have rank at most $\max(a,\nu)+\omega$, and for each earlier position all computations of the families fit into $V_{G(a)}$. For the current position $V_{J(a)}$ suffices.

Let $S^a$ be the union over all $\epsilon<\nu$ of the sets of $i$ successful in this test at **full** length $\nu$ with marker $P^a_\epsilon$. Every $i\in S^a$ eventually always belongs to $F^a_\delta$. There is a club in $\nu$ on which $F^a_\delta=S^a$. Indeed for each fixed $\epsilon$ compactness supplies a bound $b_\epsilon<\nu$ after which no failure at full length for that marker is still admitted. Use the least such bound. Take the club of ordinals closed under these bounds and pass the supremum of the least admission stages for members of $S^a$, which is below $\nu$ since $\mu<\nu$. This needs no stationary pressing-down or choice of a sequence of witnesses. In particular the eventual-membership set is $S^a$.

In fact $S^a=\varnothing$ at every tested $a$. Otherwise let $i=\min S^a$, and choose $v<a$ given by the full test with $F^v=F^a$ and $\Gamma(v)\le i$. Now $i$ is definable at $v$ by reading the least eventual member of $F^v$, contradicting $\Gamma(v)\le i$. Thus each history is empty on a club.

Run the fork for $Q(a)=F^a$. At its lower endpoint $\kappa$ the full test with marker $F^\kappa$ succeeds at $i=\Gamma(\kappa)$, by (1) and $e(\Gamma|\kappa)=\Gamma|z,\ e(i)\ge i$. Hence this history cannot be eventually empty, or an earlier padded marker would be the full marker. More precisely $U$ belongs to none of the $\mathcal W_\kappa(P^\kappa_\epsilon)$. For every $\epsilon$ some map preserving that earlier marker has its fixed set outside $U$. This is compatible with a history supported on an unbounded nonstationary set. Eliminating this possibility is the remaining step in this approach.
