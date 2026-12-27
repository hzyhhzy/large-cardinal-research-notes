# Finite cutoffs and a uniform escape phenomenon

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This note gives a necessary consequence of rank Berkeley. The final projection problem remains open.

## Setup

Work in ZF. Let $\delta<\alpha<\Lambda$ be infinite cardinals with $\alpha,\Lambda$ regular and $\Theta(V_\alpha)<\Lambda$, where $\Theta(X)$ is the least ordinal that is not a partial surjective image of $X$. Assume there is an elementary self-embedding $p$ of $V_\Lambda$ fixing $\delta,\alpha$, with critical point below $\delta$. Such parameters exist arbitrarily high under rank Berkeley by the ordinal marker argument and [note 106](../../2026-12-25/Rank-Berkeley-Mahlo.md).

Write $\mathcal Q$ for all elementary self-embeddings $q$ of $V_\eta$ for limit ordinals $\alpha+\omega<\eta<\Lambda$ fixing $\delta,\alpha$ with critical point below $\delta$. The height of $q$ is denoted by $a(q)$. For $\delta+\omega<\xi<\alpha$, call $q\restriction V_\xi$ a label of length $\xi$. Its rank is less than $\alpha$. For a potential label $r\in V_\alpha$ let $\mathcal Q_r$ consist of all maps with this label. The length is part of the label, recoverable from its domain.

For $A\subseteq\mathcal Q$ put

$$
\begin{aligned}
 P_0(A)&\iff\sup\{a(q):q\in A\}=\Lambda,\\
 P_{n+1}(A)&\iff
 \forall x<\Lambda\ \exists y<\Lambda\
 P_n(\{q\in A:x<a(q),\ q(x)<y\}),\\
 P_\omega(A)&\iff\forall n<\omega\ P_n(A).
\end{aligned}
$$

All these tests are monotone in $A$, and $P_{n+1}$ implies $P_n$. Moreover $P_\omega$ obeys the same one-step clause with itself on the two sides. For fixed $x$, take the supremum of the **least** successful bounds $y_n$ for the finite tests. This supremum is below $\Lambda$ and works for every $n$. No choices of individual maps are involved.

Let $S_n=\{r:P_n(\mathcal Q_r)\}$ and $S=\bigcap_n S_n$. Every label of $p$ belongs to $S$, since the fixed heights of $p$ that are limit ordinals are cofinal in $\Lambda$ by countable continuity. The restrictions to sufficiently high fixed heights always answer an ordinal query $x$ with the same bound $p(x)+1$.

## Bounded tests

For any $n<\omega$ there is a nondecreasing function $F_n:\Lambda\to\Lambda$ with the following property. The formula for $S_n$ has $n$ pairs of ordinal quantifiers $\forall x_i\exists y_i$, a last universal ordinal query $x_n$ asking for a height greater than $x_n$, and then a last existential map witness. Restrict these $2n+2$ variables in order to cutoffs $u_0,\ldots,u_{2n+1}$, meaning that each ordinal is strictly below its cutoff and that a map witness must have height strictly below its cutoff. If

$$
 u_0>F_n(0),\quad u_{i+1}>F_n(u_i),
$$

the truncated definition has the same extension as $S_n$ for **all** potential labels at once. We can and do require $F_n(x)>\alpha+\omega+x$.

Indeed at each position and with a fixed prior tuple and fixed label, record the least successful ordinal at a true existential quantifier or the least counterexample at a false universal quantifier. At the final quantifier record only the least possible height. Bound these recorded ordinals plus one simultaneously for the finitely many positions, all earlier tuples drawn from $x$, and all labels in $V_\alpha$. The result is below $\Lambda$. For a fixed tuple the range indexed by $V_\alpha$ has order type below $\Theta(V_\alpha)$ and hence is bounded by regularity. The remaining tuples form a well-orderable set of cardinality below $\Lambda$. Taking these bounds as $x$ varies gives the claimed function by the usual backward induction on quantifiers. There is no need for a function choosing a map witness.

The bounded test is absolute to any rank segment sufficiently above all its cutoffs. It quantifies only over sets of prescribed bounded ranks, and satisfaction for the individual rank segments can also be evaluated there. For example a margin of $\omega\cdot 3$ above every cutoff suffices.

## Finite transfer

Let $A\subseteq\mathcal Q$ satisfy $P_\omega(A)$. For each $N<\omega$ and each bound $H<\Lambda$ there is a $q\in A$ of height greater than $H$ with

$$
 q(S_n)=S_n\qquad(n\le N).
$$

To see this replace the finitely many control functions by their maximum. Choose $u_0$ sufficiently high and apply the one-step clause to get $v_0$ such that the extra constraint $q(u_0)<v_0$ leaves $P_\omega$ true. Next take $u_1>F(v_0)$, get $v_1$ in the same way, and continue for $2N+2$ steps, increasing bounds to ensure $v_i>u_i$ as needed. At the end choose $q$ above $H$ and all the bounds with the stated margin. In $V_{a(q)}$ the bounded definitions using the source cutoffs and using their images both give the true $S_n$, since $q(u_i)\ge u_i$ and $q(u_i)<v_i$. Elementarity proves the assertion.

This argument applies to other label predicates of the same finite quantifier pattern. In particular a low witness requirement may be added to $\mathcal Q_r$ provided its bounded witness test is absolute within the margin and has a uniform definition from fixed parameters.

## Simultaneous transfer on bounded slices

Define $S_n^{\xi,\gamma}$ by restricting to labels of length $\xi$ with range in $V_\gamma$. Write $S^{\xi,\gamma}$ for the analogous slice of $S$. Suppose $r\in S$ has length $\zeta$, with $\xi,\gamma$ sufficiently below $\zeta$, say $\max(\xi,\gamma)+\omega<\zeta$. Then **every** realization $q\in\mathcal Q_r$ satisfies

$$
 q(S^{\xi,\gamma})=S^{q(\xi),q(\gamma)}.
$$

For each finite $n$, apply finite transfer with $A=\mathcal Q_r$. On the set $S_n^{\xi,\gamma}$ and the two markers all realizations agree, so the equality with $S_n$ in place of $S$ holds for any one of them. Apply $q$ to the sequence of slices, using that $q$ fixes every natural number and that the full sequence is a set below its domain. Taking the intersection gives the result. We did **not** obtain a realization fixing the entire $S$.

## Escape at the first constant value

Let $b_\xi$ be the least critical point of any label of length $\xi$ in $S$. It is nondecreasing since restriction preserves the tests, and at most $\operatorname{crit}(p)<\delta$. Thus $b_\xi=b$ from some $\xi_0$ onwards by regularity of $\alpha$. For any $B\in[\xi_0,\alpha)$ there is a $\zeta_0<\alpha$ such that every $q$ whose label of length $\zeta\ge\zeta_0$ lies in $S$ and has critical point $b$ satisfies

$$
 q(\xi_0)>B.
$$

In fact, for each $\xi\in[\xi_0,B]$ take the least $\gamma_\xi<\alpha$ for which $S^{\xi,\gamma_\xi}$ has a label of critical point $b$. Take $\gamma$ above all these bounds but below $\alpha$, and $\zeta_0>\max(\gamma,B)+\omega$. If $q(\xi_0)\le B$, the source slice $S^{\xi_0,\gamma}$ and the target slice $S^{q(\xi_0),q(\gamma)}$ would both have minimum critical point $b$. Slice transfer forces $q(b)=b$, a contradiction.

In particular $b<\operatorname{crit}(p)$. The argument does not rule out this strict inequality. The full set of minimum labels has rank near $\alpha$, and a map that realizes a smaller label need not send that entire set to itself.
