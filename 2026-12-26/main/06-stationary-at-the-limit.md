# The nonstationary quotient at the first successor

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Here is a calculation under ZFC + I0, independent of any contradiction claim. Use the proper iteration of [Schlutzenberg, Theorem 4.2 and §6](https://arxiv.org/pdf/2006.01077). Write $M=L(V_{\lambda+1})$, $P=M_\omega$, $I_m=i_{m,\omega}:M\to P$, and $\kappa_m=\operatorname{crit} I_m$. Let $\lambda_* = I_m(\lambda)$ and $\nu=(\lambda^+)^M$. In the finite stages the universe is the same $M$, the critical points increase to $\lambda$, and $P\subseteq M$. No assumption here that the full maps $I_m$ are predicates available in $M$.

## The common successor and the restricted maps

We have $\nu=\lambda^+$ in the ambient ZFC universe. Every well-ordering on a subset of $\lambda$ is coded in $V_{\lambda+1}$ using the usual flat coding. In particular $\nu$ is regular in $M$. The finite-stage representations of ordinals in the limit show that $|\lambda_*|=\lambda$ in the ambient universe: every ordinal below $\lambda_*$ has the form $I_n(\alpha)$ for some $n<\omega,\alpha<\lambda$. Hence $\lambda_*<\nu$. By elementarity and $P\subseteq M$,

$$
 \nu\le I_m(\nu)=(\lambda_*^+)^P\le\nu .
$$

For the last inequality $\nu$ remains a cardinal in $P$ and is strictly above $\lambda_*$. Thus $\nu$ is a common regular cardinal.

The sequence $\langle I_m\restriction\nu:m<\omega\rangle$ belongs to $M$. To check this without assuming amenability, first take the sequence $\langle I_m\restriction\lambda:m<\omega\rangle$ in the ambient universe. It is a sequence of ordinal functions into $\lambda_*<\nu$. Code it by a relation on $\lambda$ and a well-order of type $\lambda_*$ on a subset of $\lambda$. Thus it belongs to $M$. For each relation $R\subseteq\lambda^2$ one must use some care: the mere image of the ordinals is not the action on arbitrary bounded subsets. Instead take the entire sequence $\langle I_m\restriction V_\lambda:m<\omega\rangle$. Its elements have values in $V_{\lambda_*}^P$, which as a set has ambient cardinality $\lambda$ by the same direct-limit representation using $\bigcup_{n<\omega}I_n[V_\lambda]$ and $|V_\lambda|=\lambda$. Encode the maps and the transitive structure on this set at once by well-founded extensional relations on subsets of $\lambda$, obtaining the sequence in $M$. Now $I_m$ is continuous at $\lambda$ since $M$ has $\operatorname{cf}\lambda=\omega$. Transport the bounded approximations $R\cap\alpha^2$ and take their union. Reading the order types gives $I_m\restriction\nu$ uniformly from these data.

## Agreement modulo clubs

For $\tau<\kappa_m$ a regular infinite cardinal and $A\subseteq\nu$ in $M$, in $M$ we have

$$
 (A\mathbin{\triangle} I_m(A))\cap S^\nu_\tau(M)\in\mathrm{NS}_\nu^M .
$$

Indeed, for $\alpha$ of cofinality $\tau$ in the club of limit closure points of $I_m\restriction\nu$, continuity gives $I_m(\alpha)=\alpha$. Then $\alpha\in A$ iff $\alpha\in I_m(A)$. In particular $S^\nu_\tau(P)$ and $S^\nu_\tau(M)$ agree modulo this ideal. Each regular infinite $\tau<\lambda$ is covered by choosing a sufficiently large $m$.

The intersection of these countably many explicitly given clubs belongs to $M$. Every limit ordinal in it has the same cofinality in $P$ and $M$, strictly below $\lambda$: in $M$ every cofinality below $\nu$ is below $\lambda$ since $\lambda$ is singular. Thus the set of ordinals below $\nu$ of cofinality at least $\lambda$ in $P$ is nonstationary in $M$.

## Preservation in the other direction at small cofinalities

Let $B\subseteq S^\nu_\tau(P)$ be stationary in $P$, for a regular infinite $\tau<\lambda$. It remains stationary in $M$.

Here the star map $s=i_{\omega,\omega+\omega}$ is useful. Its restriction to $\nu$ belongs to $P$ provided one can compute it from $j_\omega\restriction V_{\lambda_*}$ in $P$. One can either use the same direct-limit calculation at the next iteration, or work in $P[j_\omega]$ and use agreement on subsets of the base to descend the restriction. In detail, the direct-limit calculation also works internally without external choice: representations $(n,\alpha)$ by ordinals below $\lambda_*$ give an enumeration of the ordinals below the next limit image of $\lambda_*$, and $V_{\lambda_*}^P$ admits in $P$ a well-order of cardinality $\lambda_*$ by elementarity. The finite embeddings on that rank are given by finite application of $j_\omega\restriction V_{\lambda_*}\in P$. Computing the relation on the limit of these well-founded set structures and taking its collapse recovers the action on $V_{\lambda_*}^P$. Every bounded approximation for a well-order on a subset of $\lambda_*$ has rank below $\lambda_*$. This computes $s\restriction\nu$ and $s(\nu)=\nu$. Alternatively the latter equality follows by elementarity since the common-successor equality holds at the corresponding next limit. The critical point of $s$ is $\lambda$.

By eventual stability and [Lemma 6.4 of the same paper](https://arxiv.org/pdf/2006.01077), $I_m(B)=s(B)$ for all sufficiently large $m$, and likewise for each individual ordinal, with a bound depending on the ordinal. If $C\in M$ is a club in $\nu$ disjoint from $B$, then for such $m$, $I_m(C)$ is a club in $P$ disjoint from $s(B)$. In $P$ intersect this club with the club of closure points of $s\restriction\nu$. A member $\eta$ of $B$ in this intersection satisfies $s(\eta)=\eta$ by continuity at cofinality $\tau<\lambda$, a contradiction.

Consequently on each small regular cofinality the inclusion of $P$-subsets into $M$ induces a Boolean isomorphism of the two nonstationary quotients. Surjectivity follows from agreement with $I_m(A)$ and injectivity from preservation. This argument deliberately does not assert preservation of $P$-stationarity on cofinality $\lambda$ in $P$, where the star map is discontinuous. The distinction avoids a spurious Kunen argument.
