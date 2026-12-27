# Failure of simultaneous reflection at the OD cutoff

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This note concerns **rank Berkeley** in ZF. It isolates an obstruction to several strategies with the single-parameter HOD models. It uses [rank 01](../rank-forks/01-od-coding.md), [02](../rank-forks/02-separated-pair.md), [04](../rank-forks/04-hod-slices.md) and [06](../rank-forks/06-cofinal-indiscernibles.md). There is no need here for the full well-founded direct limit of 07–09.

Let $\delta$ be the least rank Berkeley cardinal, $b>\delta$ limit, $B=V_b$, $X=V_{b+1}$ and

$$
     \theta=\min\{\gamma:\text{no OD partial surjection }X\rightharpoonup\gamma\}.
$$

Work with $\mathrm{HOD}_z$ allowing $z$ as a single parameter, with hereditary ordinal definability as in [04](../rank-forks/04-hod-slices.md). The parameter itself need not belong to that model.

**Conclusion.** There exists $a\in X$ such that in $S^+=\mathrm{HOD}_a$, $\theta$ is strongly inaccessible and admits a sequence $\langle A_n:n<\omega\rangle$ of disjoint stationary subsets of $\theta\cap\mathrm{Cof}(\omega)$ such that at every $\alpha<\theta$ of uncountable cofinality, the union of some tail of the sequence is nonstationary in $\alpha$. In particular $\theta$ is not weakly compact there. Each individual set may be taken in ordinary HOD. The sequence itself is definable from an element of $V_{\delta+1}$ and ordinals.

## 1. The fixed partition

In HOD the ordinal $\theta$ is strongly inaccessible by rank 04. Fix in HOD a sequence $\langle B_\xi:\xi<\delta\rangle$ of disjoint stationary subsets of $\theta$ concentrated on ordinals of countable cofinality there. For instance assign each such ordinal an increasing cofinal sequence of length $\omega$. For some coordinate the function sending the ordinal to that coordinate of its sequence has $\theta$ many stationary fibres. Otherwise the union of the sets of values having a stationary fibre over all coordinates is bounded. Above this bound some coordinate exceeds it on a stationary set, contradicting pressing down.

For every $a\in X$, every club of $\theta$ in $\mathrm{HOD}_a$ contains a club in HOD. Indeed write the next point function using $a$ and ordinal parameters. Vary the input parameter over $X$, treating failures as zero. For each input ordinal the supremum of all outputs plus one is below $\theta$ by the OD noncofinality in rank 02. The resulting bounding function is in HOD, and its limit closure points give the promised club. Thus every $B_\xi$ stays stationary in every $\mathrm{HOD}_a$. This is the argument of [rank 09 §2](../rank-forks/09-same-height.md) with HOD as the smaller model.

## 2. Recovering the bounded maps

Use the maps $q_n$ of rank 06, demanding that their fixed markers include this partition and the uniform surjections $\pi_\alpha:X\rightharpoonup\alpha$, $\alpha<\theta$. Let $a_n=q_n|B$, $a=a_0$ and $c_n=\operatorname{crit}(q_n)$. The $c_n$ strictly increase to $\delta$. Each $\alpha<\theta$ is fixed by every sufficiently late $q_n$.

The recurrence $a_{n+1}=a_n^+(a_n)$, with $a_n^+(u)=\bigcup_{\xi<b}a_n(u\cap V_\xi)$, shows that the sequence $\langle c_n:n<\omega\rangle$ belongs to $S^+$. It is coded in $V_{\delta+1}$ as a subset of $\omega\times\delta$. Whenever $q_n(\alpha)=\alpha$, the image $q_n[\alpha]$ is precisely

$$
                       \pi_\alpha[a_n^+[X]]
$$

on the part where the partial function is defined. The increasing enumeration recovers $q_n|\alpha$ in $S^+$. This uses only ordinal definability from $a$ and the fact that all graph entries have ordinal coordinates.

## 3. The failure

Set $A_n=B_{c_n}$. Let $\alpha<\theta$ have uncountable cofinality in $S^+$. For every sufficiently large $n$, the limit closure points of $q_n|\alpha$ form a club $C_n$ in $\alpha$ belonging to $S^+$. If $\beta\in C_n\cap A_n$, the HOD cofinality of $\beta$ is $\omega$, so in the outer universe $q_n$ is continuous at $\beta$ and $q_n(\beta)=\beta$. But $q_n$ fixes the partition as an object and sends the index $c_n$ to a larger index. This puts $\beta$ in two disjoint sets. Thus $C_n\cap A_n=\varnothing$.

All these individual failures are true in $S^+$. They need no internal definition of the full sequence of maps. Countable choice in that model and its computation of the cofinality of $\alpha$ now give a single club missing the tail union. This proves the claim. Indeed a weakly compact $\theta$ would reflect simultaneous stationarity of the countable sequence to an inaccessible below $\theta$ by $\Pi^1_1$ indescribability, using the sequence as a predicate.
