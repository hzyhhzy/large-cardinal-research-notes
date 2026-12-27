# I0 implies failure of simultaneous stationary reflection at $\Theta$

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This argument does not use any Berkeley assumption or the canonical-model manuscript. In the setting of [01](01-escape-and-stationarity.md), put $X=V_{\lambda+1}$, $M=L(X)$ and $\Theta=\Theta_X^M$. Let $J$ be a proper I0 embedding with critical orbit $\langle\kappa_n:n<\omega\rangle$ cofinal in $\lambda$. Let $i=J|V_\lambda\in X$ and $R=\mathrm{HOD}_i^M$, using the code as a single parameter. Write $R_0=\mathrm{HOD}^M$.

**Conclusion.** In both $M$ and $R$ there is a sequence of disjoint stationary $A_n\subseteq\Theta\cap\mathrm{Cof}(\omega)$ such that, at every $\alpha<\Theta$ of uncountable cofinality as computed in the respective model, $\bigcup_{n\ge m}A_n$ is nonstationary in $\alpha$ for some $m<\omega$. The sets can individually be taken in $R_0$ and the sequence can be defined in $M$ from $\lambda$ and the critical sequence. In $R$, $\Theta$ is therefore inaccessible but not weakly compact. More generally the same failure holds in **each** ZF inner model of $M$ containing $R$.

## 1. Stationarity and a uniform table

In $M$ there is no cofinal map from $X$ into $\Theta$, and $\Theta$ is regular by [Schlutzenberg, Proposition 3.1](https://arxiv.org/pdf/2006.01077#page=8). All clubs of $\Theta$ in $M$ contain a club of $R_0$. Given such a club, describe its next point function in $M$ by one formula, one ordinal tuple and a member of $X$. This is possible by constructibility over $X$.
 Vary this last parameter over $X$, assigning zero to failures, and take the supremum of the resulting values plus one at each input. This bounds the function by a member of $R_0$, whose limit closure points suffice. In particular each stationary subset of $\Theta$ in $R_0$ remains stationary in $M$ and every intermediate model.

For every $\beta<\Theta$, $\mathcal P^M(\beta)$ is a surjective image of $X$ in $M$ by [the Coding Lemma](https://arxiv.org/pdf/2006.01084#page=24), as used in [02](02-one-test.md). Thus neither $R$ nor $R_0$ has an injection $\Theta\to\mathcal P(\beta)$, and $\Theta$ is inaccessible in both. Let $\langle B_\xi:\xi<\Theta\rangle$ be the canonical least partition in $R_0$ of its countable cofinality points below $\Theta$ into stationary sets. Existence follows as in [18](18-no-common-reflection.md), adding leftovers to the first piece. The partition is definable in $M$ from $\Theta$ and $X$ alone, using the canonical order of ordinal definitions. Put $A_n=B_{\kappa_n}$.

Likewise in $M$ choose uniformly from $X,\Theta$ a sequence of OD partial surjections $\pi_\alpha:X\rightharpoonup\alpha$, $\alpha<\Theta$. For each $\alpha$ start with a partial surjection defined from ordinals and an $X$-parameter, absorb this extra parameter into the input, and take the least successful OD code. Products of $X$ are coded by finite tagging.

## 2. The shift test

Use the standard proper finite iterates $J_n:M\to M$ of the I0 embedding, with $\operatorname{crit}(J_n)=\kappa_n$ and $J_n(\kappa_n)=\kappa_{n+1}$. They fix $\lambda,X,\Theta$, the partition and the table. Every ordinal $\alpha$ is fixed by every sufficiently late shift. Otherwise the positions $(n,\alpha)$ in the direct limit at $\omega$ would give an infinite descent along the infinitely many strict movements. Here we use [Schlutzenberg, Theorem 4.2 and §6](https://arxiv.org/pdf/2006.01077#page=20) for the iterations.

The low codes $i_n=J_n|V_\lambda$ are obtained from $i_0=i$ by $i_{n+1}=i_n^+(i_n)$, where $i_n^+(u)=\bigcup_{\xi<\lambda}i_n(u\cap V_\xi)$ for $u\in X$. This is the action of the shifted embedding on the low graph, or follows by applying the iteration to its bounded restrictions. Thus for each $\alpha<\Theta$ and each $n$ with $J_n(\alpha)=\alpha$, the increasing enumeration of

$$
                         \pi_\alpha[i_n^+[X]]
$$

is $J_n|\alpha$ and belongs to $R$. As in [18](18-no-common-reflection.md) one uses the defined part of the partial map. For each fixed $\alpha$ there is a natural number $m$ after which the entire tail of these ordinal graphs belongs to $R$ as a sequence, by that uniform formula. There is no need to recognize the correct threshold uniformly.

Given $\alpha$ with uncountable cofinality in any of the indicated models, there is a club of simultaneous limit closure points of the tail graphs. Use the common sequence in $R$ and close at each step under every map, iterating countably often. At a closure point $\beta$ in any $B_\xi$, there is a countable cofinal sequence in $\beta$ in $R_0$, so $J_n(\beta)=\beta$ for all $n\ge m$. Since the partition is fixed and its pieces disjoint, $J_n(\xi)=\xi$ for all $n\ge m$. Taking $\xi=\kappa_n$ is impossible. The club therefore misses the tail union. This proves the conclusion.

## 3. A bound on the number of pieces that can reflect

Let $\alpha<\Theta$ have uncountable cofinality in $M$. In $M$ form

$$
       D_\alpha=\{\xi<\Theta:B_\xi\cap\alpha\text{ is stationary in }\alpha\}.
$$

If $J_n(\alpha)=\alpha$, then $J_n(D_\alpha)=D_\alpha$ by definability and every member is fixed, using the club for this one map. Therefore the increasing enumeration of $D_\alpha$ is fixed and its index set is fixed pointwise. We obtain

$$
                           \operatorname{otp}(D_\alpha)<\kappa_n<\lambda .
$$

For if the order type were larger than $\kappa_n$, the value at $\kappa_n$ would move. Equality is excluded since the order type itself is fixed. This exact order-type argument is for $M$ and does not assume $J_n$ fixes $R$.
