# 44. The algebra of ordinal definitions and small families of target conditions

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Assume ZFR with [33](33-registering-positive-theories.md), [36](36-locally-checked-prefix-tree.md) and [40](40-transporting-the-hod-codes.md). This is the usual Vopěnka argument with shifted predicates, followed by a calculation about cofinality on small families. See [Schlutzenberg, §3.2, particularly Lemma 3.9](https://arxiv.org/pdf/2002.01215#page=8) for a related use of genericity over inner models in the Reinhardt setting. All the properties used below are checked directly.

Let $Y={}^\mu\mu$ in the ambient universe, $M=\mathrm{HOD}_{q,s}$, $H=\mathrm{HOD}_A$, and $M'=\mathrm{HOD}_{q',A(s)}$, with $q=A\cdot A,\ q'=q\cdot q$. Use $a=A|\mu$ and $q_0=q|\mu=A(a)$.

## A canonical algebra

Consider all subsets of $Y$ ordinal-definable with predicate $q$ and constant $s$, including the empty set. Use least ordinal definitions as in 40 to order this family and let $e$ be the enumeration by ordinal positions without repetitions. Write $\mathbb B$ for the Boolean algebra on these positions, with order and Boolean operations induced by inclusion, complements and finite intersections. Then $\mathbb B\in M$, though individual sets on the list need not be in $M$. It is complete in $M$. For each $I\in M$ consisting of indices, the union of the corresponding sets is again definable with the same predicates and ordinal parameters, so its position gives the join.

For every sufficiently high witnessing $B$ of 36,

$$
                  B(e)=A(e)=e',\qquad B(\mathbb B)=A(\mathbb B)=\mathbb B',
$$

where the primes use the shifted predicate and tag. Indeed $B(Y)=A(Y)=Y$, and the proof of 40 with a common upper bound on all least definition ranks applies unchanged. This does not say that the image of an individual index is independent of $B$.

For each actual $g\in Y$ put $U_g=\{i:g\in e(i)\}$. This is a generic ultrafilter on $\mathbb B$ over $M$. In fact every maximal antichain in $M$ has union of its represented sets equal to $Y$, by the join calculation. Moreover

$$
                       M[U_g]=\mathrm{HOD}_{q,s,g}.
$$

The right side contains $M,U_g$. For the reverse, every subset of an ordinal in the right side has a definition with $g$ as one parameter. At each argument of that ordinal, take the set of all $y\in Y$ for which the same defining formula holds with $y$ in place of $g$. The sequence of their positions belongs to $M$, and testing membership in $U_g$ recovers the subset. Arbitrary sets of the right side can be coded by ordinal relations there using its wellordering principle. This proves the equality.

In particular $U_a\in H$. For $g\in W$ and any sufficiently high witness $B$, the equation $B(g)=q_0$ gives

$$
                           B(U_g)=U'_{q_0}=A(U_a).
$$

Thus every witness transports its own generic to the same target generic. The target extension $M'[U'_{q_0}]$ need not be identified with $\mathrm{HOD}_q$ merely from this computation: the graph $q_0$ is bounded, whereas $q$ is the whole class predicate.

## A partial cofinality property

Let $\theta=(\mu^+)^M=(\mu^+)^H$, fixed by $A$ according to 40. Suppose $X\in M$ is a family of conditions of $\mathbb B$, of $M$-cardinality at most $\theta$. For each $z\in U'_{q_0}\cap A(X)$ there is a $d\in U_a$ with

$$
                               A(d)\le z .
$$

First let $X$ have size at most $\mu$ and take an enumeration $b:\mu\to X$ in $M$, with repetitions if needed. Select a length $\ell<\mu$ so that $z$ occurs in $A(b)|A(\ell)$. The truth pattern

$$
                         I=\{i<\ell:b(i)\in U_a\}
$$

is in $M$, by $V_\mu^H=V_\mu^M$ from 14. Intersect the first $\ell$ conditions or their complements according to $I$, obtaining $d\in U_a$. Its image enforces the corresponding decisions on the whole target list through length $A(\ell)$, including $z$. For size $\theta$ use an enumeration of length $\theta$ and take a proper initial segment whose image covers $z$, by $A(\theta)=\theta$. That segment has size at most $\mu$ in $M$, so the first case applies. The same reasoning handles a collection of target conditions lying in a **single** transported list of length $<\mu$ by one common $d$.

Here is a related closure fact. Every sequence belonging to $H$ of length $<\mu$ of indices from one such $X$ belongs to $M$. Reduce to a sequence of ordinals below $\theta$ by a fixed enumeration in $M$. The range is bounded in $\theta$ by regularity there in $H$. Use in $M$ an enumeration of that bound of length at most $\mu$, and take least preimages. They are bounded in $\mu$ in $H$, and the resulting code is in $M$ by the same rank agreement. Thus if all the listed conditions belong to $U_a$, their meet computed in $M$ still belongs to $U_a$, using the represented intersection.

These facts do not put the full set of candidate conditions in an $M$-family of size $\theta$, nor do they make a sequence of $\mu$ many decisions belong to $M$. Those distinctions matter for attempts to amalgamate a new graph of length $\mu$ by this method.
