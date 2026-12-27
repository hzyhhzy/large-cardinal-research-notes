# 05. Coherent families with a common critical point

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

*Unverified candidate over ZF. This note gives model lower bounds, not a consistency proof. See [04](04-one-power-set.md) for the local test.*

Let $\Theta$ be closed and $A\subseteq V_\Theta$. Write $E_A$ for the elementary selfmaps of $(V_\Theta,\in,A)$, and $U_k=\{X\subseteq\lambda:\lambda\in k(X)\}$ when $\operatorname{crit}(k)=\lambda$.

## Rule

For every $A$ require a nonempty set $K\subseteq E_A$, all of whose members have the same critical point $\lambda$. Put $S=\{k(\lambda):k\in K\}$. Require

$$
 \sup(S\cap\operatorname{Lim}(S))=\Theta
$$

where $\operatorname{Lim}(S)$ denotes the proper limit points of $S$ below $\Theta$. Whenever $i,k\in K$ and $i(\lambda)<k(\lambda)$, require

$$
 i(k(X))=k(X)\quad(X\subseteq V_\lambda),\qquad
 F_i\cap k(\lambda)\in k(U_k), \tag{C}
$$

where $F_i$ is the set of ordinals below $\Theta$ fixed by $i$.

There is no enumeration of $K$ and no assignment choosing maps at its different jumps.

## What is shared

Write $b=i(\lambda)<k(\lambda)$. For $X\subseteq V_\lambda$, the identity $k(X)\cap V_\lambda=X$ gives

$$
 i(X)=k(X)\cap V_b .
$$

In particular $U_i=U_k$. For two members with the same first jump, compare both to a member with a larger jump. Thus all the measures are one $U$. Moreover the restrictions of members to $V_{\lambda+1}$ are uniquely determined by their first jumps and compatible under truncation.

For each $X\subseteq V_\lambda$, write $P(X)=\bigcup_{k\in K}k(X)$. This is a predicate on $V_\Theta$, and every $i\in K$ satisfies $i^+P(X)=P(X)$, by taking the union over the higher jumps. The codomain here is the space of predicates. No claim that this union is elementary at the successor rank is needed.

The maps in $K$ make any increasing tuple of jumps behave like a sequence of fixed cut points for all earlier maps. The reverse preservation is prohibited: no later map can fix an earlier first jump $b$, as its own image of $\lambda$ is already greater than $b$.

## Lower bounds

For $H=k(\lambda)\in S\cap\operatorname{Lim}(S)$, use

$$
 p=k\restriction V_{\lambda+\omega\cdot2},\qquad
 r=i\restriction V_{H+\omega},\quad i(\lambda)<H .
$$

The defining equations of [04](04-one-power-set.md) hold. The lower jumps here are cofinal in $H$. Thus there are arbitrarily high genuine targets of 04 at a single $\lambda$, as computed in $V_\Theta$ and also in the ambient universe. In particular $J(\lambda)$ holds in the latter and its strengthened common-measure version holds with $U$.

Inside $V_\Theta$ the same $\lambda$ satisfies $P(\lambda)$ of [02](02-cofinal-extensions.md). Use as the lower maps all nonidentity $t:V_\lambda\to V_\lambda$ with $F_t\in U$. They meet the cofinal-jump requirements by 04. Arbitrarily high outer embeddings are obtained by restricting members of $K$, and they support the same family since all $U_k$ coincide. For these witnesses it also follows that each such lower map has a unique extension prescribed by the coherent family. Namely

$$
 j_t=\bigcup_{k\in K} k(t).
$$

This is an elementary selfmap of $V_\Theta$: $V_\lambda\prec V_\Theta$ by the cofinal-jump argument of [03](03-joint-lifts.md), so $V_{k(\lambda)}\prec V_\Theta$ for each $k$ by elementarity. The maps $k(t)$ agree on overlaps and act on these elementary substructures. The union fixes $\lambda$ and extends $t$, and $k\cdot j_t=j_t$ for all $k\in K$. If $t$ preserves $A\cap V_\lambda$ as a predicate, $j_t$ preserves $A$ by the same argument.

As $A$ varies, the possible $\lambda$'s meet every club of $\Theta$ by including the club in $A$. Hence $V_\Theta$ satisfies ZF together with the existence of unboundedly many $\lambda$ admitting arbitrarily high targets of 04, each satisfying 02. Each selected $V_\lambda$ satisfies the same assertion by elementarity.

## Deliberate exclusions

* The law is imposed on the image of just $V_{\lambda+1}$. The next level already pulls the countable forbidden family back to its own source.
* If $K$ were closed under ordinary composition, then $i\circ i\in K$ would have larger jump than $i$; the required fixed point $i(i(\lambda))$ of $i$ is impossible. Thus $K$ cannot be the full family of maps with critical point $\lambda$.
* No member of $K$ fixes its entire common parameter set $P[V_{\lambda+1}]$ as a single object in a larger structure. Keeping each named predicate separately differs from preserving an enumeration of them.
* A fixed critical point cannot be required before quantifying over $A$, since $A$ may mark just that ordinal.

An open issue is whether the unbounded jump set can contain unboundedly many of its limit points under (C), rather than just isolated members. This is a real additional requirement in the displayed proposal.
