# 43. Obtaining the same colour at two reflecting cofinalities

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Assume ZFR with the parameters of [11](11-preserved-local-colors.md) and [42](42-simultaneous-reflection-above-fixed-cofinalities.md). At sufficiently high fixed regular $\Theta$ we can obtain a stationary pattern in which the same colour occurs on two fully reflecting atoms. For the ordinal colour $\Gamma$, the lower cofinality in any such pair must move differently under every critical upper witness and the genuine map. We also give the corresponding conclusion for full sets of ordinal actions. Neither assertion identifies a common fixed point for those two witnesses.

## Picking comparable atoms

Use [Goldberg, *Measurable cardinals and choiceless axioms*, Theorems 3.3, 4.11–4.13 and Lemma 3.5](https://arxiv.org/pdf/2106.05916#page=21), including the observation after Theorem 4.13 that the width bound holds for atom classes modulo the nonstationary ideal. Here $p\prec q$ means that a representative of $p$ reflects at all but a nonstationary set of points of a representative of $q$. This is invariant under changing representatives when the upper cofinality is uncountable.

Given a set $Y$, first choose a wellordered increasing list of many $A$-fixed regular cardinals $\sigma$, all above any prescribed threshold. This is possible by recursion, taking fixed ordinal bounds by countable iteration and then the first regular above each such bound. Choose a still larger $A$-fixed regular $\Theta$ satisfying the theorems just cited, with the club filter closed under intersections indexed by subsets of $Y$. This choice is made after the length of the list is fixed.

Consider any colouring of the limit points below $\Theta$ by members of $Y$. On each atom on $S^\Theta_\sigma$ exactly one value occurs modulo the nonstationary ideal, by the indicated closure and atomicity. To count without choosing atoms, assign to each $\sigma$ the nonempty set of all colours so obtained, a member of $\mathcal P(Y)$. Choose the original list so long that some such value occurs at more than $\lambda$ indices. For example, if every fibre has cardinal at most $\lambda$, each has order type below $\lambda^+$. The list injects into $\mathcal P(Y)\times\lambda^+$ by the value and the position in its fibre. The Hartogs number of that set therefore suffices for the original length.

Choose one colour from the repeated value. All atom classes of this colour on the cofinalities of that fibre cannot be pairwise reflection incomparable. Otherwise their cardinality is at most $\lambda$, by Theorem 4.13, but the cofinality map from them is onto the fibre. For a wellordered domain this would bound the size of the range by taking least preimages. Thus there are two classes of this colour with $p\prec q$, on cofinalities $\sigma,\rho$ from the list. Necessarily $\sigma<\rho$, since at a point of cofinality at most $\sigma$ a club of points of cofinality below $\sigma$ can be constructed as in 42. In particular stationarily many $\theta$ of cofinality $\rho$ have that colour and stationarily many points of the same colour and cofinality $\sigma$ below them. The upper points can also be required to belong to any chosen club.

## Ordinal colours

Apply this to $Y=\mu$, using the colour $\Gamma$ of 11. Choose an upper $\theta$ closed under $A$. Since $\rho$ is $A$-fixed, $A(\theta)=\theta$ by 42, hence all $A_m$ fix $\theta$. Fix $m$, and choose any $B\in W_{m,\theta}$ differing from $A_m$ at $c=c_{m,\theta}$. Write $d=\Gamma(\theta)\ge c$.

Then

$$
                          B(\sigma)\ne A_m(\sigma).
$$

There are two ways to see the issue. If $B(\sigma)=A_m(\sigma)=\sigma$, pick a point of colour $d$ of cofinality $\sigma$ below $\theta$ closed under both maps. Both fix it, contrary to 11.

For a version independent of fixation, define

$$
 Z_\theta(\sigma)=\{e<\mu:\{\alpha<\theta:\operatorname{cf}\alpha=\sigma,\
                                    \Gamma(\alpha)=e\}
                              \text{ is stationary in }\theta\}.
$$

For every sufficiently large $\rho=\operatorname{cf}\theta$ this set has cardinality at most $\lambda$. Indeed pull the colouring back along a strictly increasing continuous cofinal sequence $\rho\to\theta$. On limit indices cofinalities are preserved. A stationary fibre at $\theta$ of infinite cofinality $\sigma$ pulls back to a stationary set on $S^\rho_\sigma$. Use the partition there into at most $\lambda$ atoms, and the completeness for that many indices, to inject the distinct stationary fibres into the wellordered index set of the partition.

Consequently each position in the increasing enumeration of $Z_\theta(\sigma)$ is below $\lambda^+$, where the successor cardinal is computed in the ambient universe. The maps agree on all such positions. In fact they fix $\lambda^+$, which is computed correctly in the high ranks, and a wellordering of a subset of $\lambda$ can be coded in $X=V_{\lambda+1}$. For each $\xi<\lambda^+$, applying either map to such a code of order type $\xi$ gives the same result by the common low action. This argument also handles any other lower cofinality $\sigma$ with common image under the two maps. The set $Z_\theta(\sigma)$ is definable from the preserved $\Gamma|\theta$ and the other named parameters. Thus a common image of $\sigma$ implies a common image of every member of $Z_\theta(\sigma)$, making the latter strictly below $c$. This contradicts $d\in Z_\theta(\sigma)$.

More generally if $J\subseteq\rho$ is a set of infinite regulars with the same image under the two maps and $|J|<\lambda^+$, all colours in $\bigcup_{\sigma\in J}Z_\theta(\sigma)$ are below $c$. To see this first enumerate $J$ in increasing order, so its individual entries also have the same images.

## Full sets of actions

One can instead colour $\xi$ by the set $W_\xi$ of ordinal graphs $B|\mu$ of square roots on the rank $G(\xi)$ of 11 at level $m=0$. Take $Y=\mathcal P({}^\mu\mu)$. If desired include the extra transport requirement for the coding tables in 36, uniformly at all these heights. In either case the same thinning argument gives a pair of fully reflecting atoms and an upper $\theta$ fixed by $A$. The colour $W_\theta$ is an ordinal-definable family with predicate $q=A\cdot A$ and low parameter $s=A|V_\lambda$ in the sense of 33. It contains $A|\mu$.

If every witnessing graph in $W_\theta$ has a witness $B$ fixing the lower cofinality $\sigma$, choose for each comparison separately an $\alpha<\theta$ of cofinality $\sigma$ with $W_\alpha=W_\theta$ closed under $A,B$. Then $A(\alpha)=B(\alpha)=\alpha$. The bounded formula defining $W_\alpha$ uses the common images of the lower parameters. In particular the image of the bounded predicate of the square is the corresponding next predicate, by left distributivity. Hence

$$
                    B(W_\theta)=B(W_\alpha)=A(W_\alpha)=A(W_\theta).
$$

This last equality for all the witnessing graphs is impossible. Let $T$ be the projection to nodes of $W_\theta$ and $\delta$ the first input with $\mu$ many possible outputs in $T$, equivalently an unbounded set of outputs. It exists by the domination obstruction of [13](13-ordinal-parameters-and-fibres.md), or the direct tree argument in [40 of the main series](../main/40-full-splitting.md). The set of pairs $T$ is in $\mathrm{HOD}_{q,s}$, so the calculation of unboundedness is absolute. Exact equality of its two images would give $B(\delta)=A(\delta)$ for every witness, contradicting unboundedness.

Thus in the full-family version at least one graph has no witness fixing the lower cofinality. The unrestricted same-colour reflection follows from the width bound. Fixation of the lower cofinality by all relevant upper witnesses is an additional assertion.
