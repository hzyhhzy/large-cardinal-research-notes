# Scope of the finite tests and a second way to see the loss of a level

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Continue with [04](04-finite-games.md). These are consequences of the bounded tests, and two failed routes to a contradiction.

## 1. Small unions

For each finite $n$, let $I_n$ be the family of sets $A\subseteq\mathcal Q$ for which $P_n(A)$ fails. Suppose $\Theta(Y)<\Lambda$. For any family $(A_y:y\in Y)$ of members of $I_n$, the union also belongs to $I_n$.

At $n=0$ bound each height set by its supremum plus one, then take the supremum over $Y$. The order type of the range of any such assignment to $\Lambda$ is below $\Theta(Y)$, so regularity suffices. At stage $n+1$ take, for each $y$, the least ordinal question $x_y$ witnessing failure, and use an upper bound $x<\Lambda$ on all of them. For any answer $v$, imposing $x<a(q)$ and $q(x)<v$ on $A_y$ gives a subset of the set that results from imposing the same answer to $x_y$. Apply induction at $n$.

In particular, for labels $\ell:\mathcal Q\to Y$ a set $A$ has a fiber with $P_\omega$ iff $A$ cannot be covered by a countable family of unions of whole fibers in $A$ each of which belongs to some $I_n$. For the forward implication use that the cover consists of whole fibers. For the reverse implication group all labels by the least failed depth, and apply the preceding union fact. General countable covers are **not** justified by this proof.

## 2. A strict step for a label refinement

Let $X$ be a label space, with $\ell(q)$ determined by a bounded absolute test in fixed parameters. Require that the label includes the critical point and that the critical point is decoded by a fixed rule. Write

$$
 C_n=\{x\in X:P_n(\ell^{-1}(x))\},\qquad C=\bigcap_n C_n .
$$

Assume the cutoff calculation of [04](04-finite-games.md) applies with these labels and $p$ has one common label on a cofinal set of its fixed-height restrictions. Let $b$ be the least critical point of a label in $C$.

Take a finer label recording, in addition to $\ell(q)$, the sequence $(q(C_n):n<\omega)$. Let $b'$ be the least critical point with a fiber of this finer labeling satisfying $P_\omega$. The common restrictions of $p$ still work, provided the sets $C_n$ are uniformly low. Then

$$
 b'>b.
$$

Indeed take a fiber with $P_\omega$ at $b'$. Finite transfer on that fiber implies that its recorded $n$th value equals $C_n$ for every $n$. Thus every map in the fiber fixes the whole sequence and $C$, and so fixes $b$. Since its critical point is at least $b$, equality is impossible.

The record may be replaced by any ordinary restriction $q\restriction V_\xi$ which determines all the values $q(C_n)$. Thus along a specified sequence of fixed ranks with space to store each preceding test one obtains strict increases. This does not give a sequence of arbitrary length. A map fixing a long sequence need not fix its indices one by one. At a moving rank the correct target of the finite transfer is the label space at its image, which prevents the same argument.

## 3. Attempts that do not follow

Taking $P_\omega$ before projecting away the label is stronger than requiring $P_\omega$ of the projection. Even when the answer to each ordinal query can be bounded uniformly over countably many finite depths, the **exact answer** to a natural-number query may vary without stabilization.

For example if $q$ has critical point $b$, the most direct exact question is the first $n$ with $x\notin q(C_n)$, for a fixed $x\in C$ of critical point $b$. Such an $n$ has to exist because $q(C)$ has least critical point $q(b)$. Finite transfer nevertheless makes this first failure arbitrarily late. Treating the unbounded answers as a single successful answer would bypass precisely the strict-step phenomenon proved above.

A related proposed recursion sets $m_i$ equal to the least critical point of any map satisfying $q(m\restriction i)\restriction i=m\restriction i$. Long constant portions force the beginning of the final portion to be moved past the current truncation. Strengthening the test to $q(m\restriction i)=m\restriction q(i)$ presupposes the recursion already beyond $i$. A truncation at $i$ does not provide this stronger equation.
