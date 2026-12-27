# All inner games on arbitrary alphabets have outer winning strategies

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Assume the conclusions of the manuscript on the canonical model in an ambient ZFC universe with a proper class of supercompact cardinals. Write $N$ for the draft's inner model. This note extends the argument of its Theorem 2.10 to arbitrary alphabets. The argument is conditional on the draft. It merits independent review, especially the change of alphabet in the tree construction.

## The proposed theorem

For any nonempty $X\in N$ and $A\in N$ with $A\subseteq X^\omega$, the game on $X$ with payoff $A$ for player I has a winning strategy in **the outer universe $V$**. Membership in $X^\omega$ agrees in $N$ and $V$, by the draft's Proposition 2.4.

For every prescribed size bound on forcing there is a pair of trees on $X$ with ordinal auxiliary coordinates projecting to $A$ and its complement and remaining complementary after all forcing below the bound. The trees too are initially taken in $V$.

We use [Steel, The Derived Model Theorem, §4](https://math.berkeley.edu/~steel/papers/dm.pdf#page=17) for the method of producing trees and [Neeman, Corollaries 6.7 and 6.10](https://www.math.ucla.edu/~ineeman/detLR.pdf#page=54) for determinacy. Neeman states the corollaries for an arbitrary alphabet in $V_\zeta$ for a Woodin cardinal $\zeta$. We use these corollaries directly, since his definition of universally Baire sets in the next part of that exposition assumes a hereditarily countable alphabet.

## Step 1. Canonical alphabets

By Proposition 2.4, $X$ is a surjective image, in $N$, of some $C_\eta=\mathcal P(\eta)\cap N$. Pull the payoff back coordinatewise. Transferring a winning strategy on $C_\eta$ back to $X$ uses a fixed section of the surjection in $V$. The same section pulls the complementing trees back by continuous substitution. It suffices to work with $X=C_\eta$.

Let $\kappa$ be supercompact above $\eta$ and the desired forcing size. Choose $S\in C_\xi$ and a formula $\psi$ that define $A$ in the structure of $N$, with its club predicate. We may first choose this definition and then take $\kappa$ larger than all the displayed low parameters. The existence of a single such parameter is as in Lemma 2.6 of the draft. For a generic stationary tower embedding $j:V\to M$ at $\kappa$, both

$$
 T=j(S),\qquad h:X\to V,\quad h(x)=j(x)
$$

are fixed ground-model data independent of the generic by Theorem 2.3. In particular $h$ can be collected using the forcing relation.

For $z\in X^\omega$ write $h_*z=\langle h(z(n)):n<\omega\rangle$. Let $\Phi(z,a)$, with $a=(h,T,\kappa)$, assert that collapse forcing $\mathrm{Col}(\omega,{<}\kappa)$ forces the resulting canonical model to satisfy $\psi(h_*z,T)$. The model name includes the designated predicate. As in Theorem 2.10, if $G$ is stationary tower generic and $g\in V[G]$ is $V$-generic for a forcing in $H_\kappa$, then for $z\in X^\omega\cap V[g]$,

$$
 V[g]\models\Phi(z,a)\quad\Longleftrightarrow\quad h_*z\in j(A).             \tag{1}
$$

Indeed use the common extension with a collapse generic $H$ of Theorem 2.3(4) and the proof of Theorem 2.31. The canonical models with their predicates agree there. To absorb $g$, note that its forcing becomes countable in $V[H]$, and the common extension is countably distributive over $V[H]$. Thus $g\in V[H]$, and the usual absorption of small forcing by the collapse gives a presentation of $V[H]$ as a collapse extension of $V[g]$. Equivalently one can pass to a further common collapse and use homogeneity. The parameters $h_*z,T$ are present on both sides. In the tower ultrapower the defining formula gives exactly the right-hand side. In particular for ground-model $z$ this right-hand side agrees with $z\in A$.

The essential change from reals is the map $h_*$. Replacing it by the identity for arbitrary letters would invalidate (1).

## Step 2. Correctness in countable elementary submodels

Fix a cardinal $\rho<\kappa$ large enough to include $X$ hereditarily and all desired forcings. Take a transitive set $P$ of size less than $\kappa$ and an elementary collapse map

$$
 e:P\to V_\nu,\qquad e\upharpoonright H_{\rho^+}=\mathrm{id},
 \qquad e(a^*)=a.
$$

Take $\nu$ sufficiently correct for the finitely many formulas in question, including their forcing versions. Such a hull exists by ordinary reflection and Löwenheim–Skolem, since $\kappa$ is strongly inaccessible. Only a finite fragment of ZFC is needed.

For a countable $Z\prec P$ containing $X,A,\rho,a^*$ with collapse $\pi:\bar P\to Z$, impose the following condition. In this display $A$ is low, since we chose $\rho$ large enough, and the bar notation denotes preimages under $\pi$.
For every $\bar P$-generic $g$ in $V$ for a poset in $(H_{\bar\rho})^{\bar P}$ and every $z\in\bar X^\omega\cap\bar P[g]$,

$$
 \bar P[g]\models\Phi(z,\bar a)
 \quad\Longleftrightarrow\quad \pi_*z\in A.                              \tag{2}
$$

Here $\bar a=\pi^{-1}(a^*)$ and $\pi_*z$ is formed externally, letter by letter.

These $Z$ contain a club. Otherwise use the complement as a stationary tower condition at $\kappa$. In its generic ultrapower, $j[P]$ is a counterexample for the image statement. Its collapse is $P$ with uncollapse $j\upharpoonright P$. Thus there is a $g\in M$, generic over $P$ for a small poset in $H_\rho$, and a $z\in X^\omega\cap P[g]$ witnessing

$$
 P[g]\models\Phi(z,a^*)\quad\text{disagrees with}\quad h_*z\in j(A).
$$

The poset and its dense subsets are in $H_{\rho^+}\subset P$, so $g$ is $V$-generic. The collapse map $e$ lifts to the small forcing extension, and the lifted map fixes the alphabet and all such individual sequences. Hence $P[g]\models\Phi(z,a^*)$ iff $V[g]\models\Phi(z,a)$, contradicting (1).

This formulation uses the actual relation $\pi_*z\in A$ in the ground universe. It avoids any need for a generic correctness principle about formulas with arbitrary large set parameters beyond (1).

## Step 3. Two trees

Fix countably many finitary functions on $P$ guaranteeing that any countable subset closed under them is a hull as in (2). For $x\in X^\omega$ let the positive tree search for the following witnesses.

1. A one-to-one enumeration $s:\omega\to P$ with range closed under the chosen functions, containing the designated elements. Code the membership relation on its range by a real $r$, so $r(n,m)=1$ iff $s(n)\in s(m)$.
2. A small poset and a generic filter over the countable structure coded by $r$. In that structure choose a name for a sequence $z$ in the interpreted alphabet such that the extension satisfies $\Phi(z,\bar a)$.
3. A sequence of integers $d(n)$ naming the successive letters of $z$ in that structure, with $x(n)=s(d(n))$.

Use the negation of $\Phi$ for the negative tree. These are trees on $X$ with a set of auxiliary coordinates which can be well-ordered in $V$. For precision, closure under the functions can be witnessed by indices recording the location in $s$ of each required value. Correctness of the relations between $r$, the designated elements, $s$, and $x$ then consists of countably many finite checks. The remaining test on the countable structure uses the definable forcing relation for the fixed formulas, genericity for the dense sets present in the structure, and the evaluations of the named letters. All can be coded by arithmetical conditions on reals and number parameters, with witnesses for existential number quantifiers recorded as extra coordinates. The structure is automatically well-founded because its relation is isomorphic via $s$ to membership on a subset of $P$. These descriptions therefore give ordinary trees by projecting the closed finite-check conditions. They work in any of the small forcing extensions as well.

By (2), in $V$ the projections are contained respectively in $A$ and its complement. Their disjointness persists by well-foundedness of the tree searching for simultaneous branches with the same first coordinate.

In any $V[g]$ for a poset in $H_\rho$, every $x\in X^\omega$ lies in one projection. Take a countable elementary substructure of the sufficiently large set structure with $P[g]$, the ground predicate $P$, $g$, the chosen functions, all designated parameters and $x$. More explicitly one can take a countable elementary substructure of a high $H_\chi^{V[g]}$ containing these objects and all relevant name-evaluation maps. Its intersection $Z$ with $P$ is closed under the chosen functions. The restriction of $g$ to the collapsed poset is generic over the collapse of $Z$, since each dense set represented there has a point of $g$ represented there. The name of $x$ can be taken in $Z$ because $P$ contains the small nice names for such sequences. Its interpretation in the collapsed extension has letters which uncollapse to $x(n)$, by the forcing theorem applied to each coordinate. One of $\Phi$ and its negation holds in that countable extension, supplying the positive or negative witness. This proves coverage, including in $V$ itself.

## Step 4. Determinacy and the internal winner

Choose a Woodin cardinal $\zeta$ above the rank of $X$, and choose $\rho,\kappa$ large enough for the two trees $T^+,T^-$ to stay complementary after $\mathrm{Col}(\omega,\zeta)$. By Neeman's Corollary 6.10, if player I lacks a winning strategy for $p[T^+]$ in $V$, player II wins against that projection after the collapse. By Corollary 6.7, if player II lacks a winning strategy for the complement of $p[T^-]$ in $V$, player I wins for that complement after the same collapse. Since the projections remain complementary, both failures are impossible together. This proves the asserted determinacy.

If an external strategy is winning, the countable boards $s\subseteq X$ closed under the strategy contain an external club. For each such $s$ the strategy restricted to $s$ lies in $N$ by countable closure and wins in $N$ on that board. Thus $N$ recovers the winner from its normal fine measure $\mu_X$ of Theorem 2.8. It takes the $\mu_X$-almost everywhere winner on the countable restrictions $A\cap s^\omega$. This also works for each family of games defined on a common board.

A decisive distinction is that $N$ need not contain the strategy on the full board. Otherwise player I could first play a countable ordinal and player II could be required to give a real coding that ordinal by successive integer moves. An internal strategy for II would choose one distinct real for each countable ordinal, contrary to AD. Player I has no winning strategy there either, since each individual ordinal is countable.
