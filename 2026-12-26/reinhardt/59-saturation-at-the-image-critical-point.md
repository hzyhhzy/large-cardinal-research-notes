# 59. Maps between different heights and the last local stage

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is a variant of [the position calculation](../main/49-cofinal-positions.md). It retains the two scores but allows distinct source and target heights. It gives a precise form for the remaining obstruction. The endpoint marker used below is an actual element of the corresponding rank.

## 1. Heights and maps

Use the fixed low parameters and tables of [the earlier count](../main/48-counting-profiles.md) and [51](51-independent-descriptions.md). In particular all admissible tests on a seed pair $(u,a)$ defined by $D=\mathrm{OD}_{\mathcal F}$ are available. Require the critical point $c$, and $\eta$ as well as each $\xi<\eta$, to be readable at the first seed $u$ as there. Fix a length $\Theta>\lambda+1$. Take a fixed ordinal $\chi$ above the required margins and put

$$
                  B(\alpha)=\chi+\omega^3\cdot(\alpha+1).
$$

These heights contain their indices and separate the calculations of consecutive indices by enough room for bounded truth definitions.

Allow a realization of target index $\sigma$ to use an elementary map

$$
     e:V_{B(\alpha)}\longrightarrow V_{B(\sigma)},\qquad
                  e(\alpha)=\sigma .
$$

Require that $e$ fix the common parameters, including $\chi$ and $\Theta$. Keep all low tests, the critical orbit condition, and $C=e(c)<\lambda$. Require also that $C$ be an uncountable regular cardinal with $\operatorname{Hartogs}(\mathcal P(\eta))<C$. These hold for the genuine realizations since $C$ is the critical point of the higher image map in 49, which fixes the domain $V_{\eta+\omega}$ pointwise. A well-order on a subset of $\mathcal P(\eta)$ can be coded in that domain. Hence a surjection onto $C$ would contradict that critical point.

For $\gamma<\alpha$, $e|V_{B(\gamma)}$ is a map of this form with target index $e(\gamma)<\sigma$. Its low data are unchanged. This follows by elementarity and the definition of $B$, without requiring $e$ to be continuous at either index. No condition on cofinality of the map is imposed.

Use the notation $A,b,T,w(e),s_t,l(t)$ from the position calculation, in particular

$$
        l(b)\le w(e)<l(A)<C,\qquad
        F(A)<l(A)\quad\Longrightarrow\quad F(A)=F(b)<l(b)
        \tag{1}
$$

for ordinal-valued tests $F$ available at the realization. Indeed compare individual bits of the two entries using the readings of $\xi<\eta$, and use that the shorter enumeration is an initial segment with no repetitions. The proof only uses the low tests. The test language includes ordinary formulas over $V_{B(\sigma)}$ with variable $t$, the common parameters, $\sigma$, the mentioned readings and images of ordinal parameters. Compute the source test over $V_{B(\alpha)}$ with index $\alpha$ in place of $\sigma$, using set satisfaction and the given ordinal parameters. It is a $D$-subset of the low base. Its image is exactly the low set defined by the target formula. Neither satisfaction of an unrestricted truth predicate within one rank nor correctness of a history **at the source** is required.

## 2. The two scores

At stage $i$, given $D_j$ for $j<i$, require of a realizing map with target index $\sigma$

$$
            C_i(e):\quad W_j^\sigma=D_j\quad(j<i).
$$

In this variant there is **no additional demand** for an earlier simultaneous bound. That demand would require extra room between the bound and a target obtained by restriction.

Write $X_i^\tau(t)$ for the set of positions of maps with target index $\tau$, table $t$, passing $C_i$. The set $W_i^\sigma$ scores $t$ in either of the following situations.

1. At some $\rho<\tau<\sigma$, a realizing map $f$ at target $\tau$ passes $C_i$, has table $t$, and has $\rho$ in its range with $w(f)\in X_i^\rho(t)$.
2. At some $\rho<\sigma$, $X_i^\rho(t)\ne\varnothing$ and $\sup X_i^\rho(t)=l(t)$.

Use the supplied earlier values also at lower indices. Define $D_i$ by removing the outer bound on target indices. This is an ordinary set recursion through $i<\Theta$ as in [52](52-nested-height-tests.md). Each $D_i$ is computed correctly at all sufficiently large indices with the actual earlier values supplied, by bounding the first witnessing indices for each table. The sets decrease and are nonempty: use a fresh true realization fixing two sufficiently large indices and the common parameters and restrict to the corresponding ranks. The smaller index is then in the range of the later map. The ranks for the fixed parameters are chosen before making this run.

For an index $\sigma$ let $L^\sigma$ compute the same scores internally, using its **own** preceding values. A map passing $C_i$ thus has $L^\sigma|i=\vec D|i$. The local sequence is nonincreasing, since at each stage the earlier accuracy conditions are retained. Calculations with indices below $\sigma$ fit into the indicated rank: in particular a map to a smaller target index has source index no larger than its target. Its graph and the bounded satisfaction checks at those ranks have the required margins.

## 3. The first repetition

Put $r_j=\min\{l(t):t\in D_j\}$, and take the first $i$ with $r_i=r_{i+1}=r$, with $A\in D_{i+1}$, $l(A)=r$. Such a repetition exists by monotonicity and the length, and $r\ge i$. For any realization of $A$ passing $C_{i+1}$, define $I(t)$ as the first index with local minimum length $l(t)$, with a default if there is none.

The existence assertion transfers from $A$ to $b$, with $I(A)=i$ and $I(b)<i$ by monotonicity. Hence $r=i$, since otherwise $I(A)<r$ and (1) gives $I(b)=i$. The equality $l(A)=i$ precludes the individual reading of $i$ at the first seed alone, by transferring this equality to $b$. In particular

$$
                         c<i<C,\qquad \eta<i,
                         \tag{2}
$$

since all ordinals below $c$ are fixed, and $c,\eta$ and the ordinals below $\eta$ have individual readings.

As in the position calculation, alternative 1 is impossible for this $A$ at $i+1$. Indeed if $e$ is the later map and $\rho$ is the earlier target in its range, the parameter $\rho$ is available in the target test. Apply (1) to the supremum of $X_{I(t)+1}^{\rho}(t)$. At $A$ it is at least $w(e)$, so must equal $r$. Transfer nonemptiness and equality to $b$, where $I(b)<i$ and all the required earlier rows are correct. This gives $b\in D_{I(b)+1}$, an earlier repetition.

Consequently alternative 2 holds. In fact for **any** realization $e$ of $A$ at target $\sigma$ passing $C_{i+1}$ there is no $\tau<\sigma$ in its range with the same accuracy through $i$. Otherwise restriction gives alternative 1 with the same table and position.

## 4. A definable last stage

Inside the rank at index $\sigma$ define

$$
 \Delta_j^\sigma=\min\{\tau\le\sigma:\ \forall v\le j\
                    W_v^\tau(L^\sigma|v)=L_v^\sigma\}
                 \qquad(j<\Theta).
$$

The notation emphasizes that the earlier entries used in every bounded check are those of the one local sequence at $\sigma$. The minimum exists using $\sigma$ itself.

For any $\tau$ between this minimum and $\sigma$, the equalities through $j$ still hold by monotonicity of the bounded scores in the outer index. This construction is uniform from $\sigma$ and the common constants with no parameter for $A$ or $i$.

Let $k$ be the first $j<\Theta$ with $\Delta_j^\sigma=\sigma$, using $\Theta$ as default. Both $k$ and the entire $\Delta^\sigma$ are in the range of $e$. Indeed use the same internal definitions at $\alpha$, with $\alpha$ sent to $\sigma$. This uses the marked indices in §1, not a conclusion about arbitrary objects definable with seed parameters.

For $j<i$, $L_{j+1}^\sigma=D_{j+1}\ne\varnothing$ and its score already supplies a lower target index accurate through $j$. Thus $k\ge i$. Equality is excluded by §3. Since $k\in\operatorname{ran}e$ and $i>c$, we have $k\ge C$. If $k>C$, then $\Delta_C^\sigma<\sigma$ is in the range and is accurate through $i$, impossible by §3. We have proved

$$
                         k=C=e(c).
                         \tag{3}
$$

Also $\sup_{j<C}\Delta_j^\sigma=\sigma$, since any smaller supremum would again be an ordinal in the range and a sufficient target for restriction.

All $L_j^\sigma$ for $j<C$ are nonempty. Otherwise the first empty row is in the range below $C$ and hence below $c$, contradicting accuracy through $i$. Therefore $\Delta_j^\sigma$ strictly increases for $j<C$: a positive score at row $j+1$ seen at $\Delta_{j+1}^\sigma$ requires some smaller target index accurate through $j$.

It follows that

$$
  \operatorname{cf}\sigma=C,\quad \operatorname{cf}\alpha=c,\qquad
  \sup e[\alpha]=\sup_{j<c}\Delta_j^\sigma<\sigma .
  \tag{4}
$$

The source conclusions use elementarity, since the increasing sequence at the target is cofinal and its definition is transported. For each $j<c$, $e(\Delta_j^\alpha)=\Delta_j^\sigma$. The source and target ranks have room for the relevant sequences and compute their cofinalities correctly.

## 5. What remains

For each $j<C$, $\Delta_j^\sigma$ is a sufficiently small target for a restriction if $j\ge i$, but none of these indices are in the range of the realizing map. This is distinct from availability in the language of tests. For example $j=\operatorname{Hartogs}(\mathcal P(\eta))$ satisfies $i<j<C$ because $s_A$ enumerates distinct subsets of $\eta$. This $j$ and $\Delta_j^\sigma$ are individually readable from the first seed, since $\eta$ is. That fact alone gives no map to $\Delta_j^\sigma$ by restriction. In fact such a map would have given alternative 1.

Simply excluding targets with cofinality in $(\omega,\lambda)$ would change the set of allowable restrictions. The least index satisfying all earlier equalities could then itself be ineligible, and the first eligible one after it might be the very index being tested. No argument excluding that shift is supplied here.
