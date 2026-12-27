# Locked truncations and a unique target

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is a necessary condition derived in the I1 investigation. The argument uses no claim about the consistency of I1. Work in ZFC and fix $\lambda,B,E_m$ as in [the bounded game](../rank-into-rank/02-bounded-tail-game.md). For an inaccessible $b<\lambda$, write $W_b=V_{b+1}=\mathcal P(V_b)$.

Call $e:W_b\to W_\gamma$ a local map if $b<\gamma<\lambda$ are inaccessible, it is elementary, $\operatorname{crit}e=b$, and $e(b)=\gamma$. For each positive integer $n$ let

$$
 T_n(e)=\{\langle Y,z\rangle:Y\subseteq V_b,\quad z\in V_{b+n},\quad z\in e(Y)\}.
$$

The complete sequence is $T(e)$, of rank below $b+\omega\cdot 2$. Let $C_{n,m}$ consist of the pairs $(b,T_n(r|W_b))$ for $r\in E_m$ of critical point $b$. Set $C_n=\bigcap_m C_{n,m}$. For fixed $n,m$, $C_{n,m}\subseteq V_\lambda$ is definable over $B$. There is no use of truth over $B$ as an internal predicate. Say that $e$ is compatible if $(b,T_n(e))\in C_n$ for each $n$. A genuine I1 map restricted to the first critical level supplies such a map.

Let $b$ be the least starting point of a compatible local map. This minimum is taken externally in ZFC. Fix such an $e$.

## Transfer at the bottom of the target

For each fixed $n$,

$$
 e(C_n\cap V_b)\cap V_{b+\omega}=C_n\cap V_{b+\omega}.
$$

Indeed, to determine membership at $z\in V_{b+\omega}$, take $l$ with $z\in V_{b+l}$. For each fixed $m$ there is an $r\in E_k$ with $T_l(r|W_b)=T_l(e)$, for $k$ sufficiently large to preserve the formula defining $C_{n,m}\cap V_b$ with variable cutoff. Consequently $r(C_{n,m}\cap V_b)=C_{n,m}\cap V_{r(b)}$. Truncation transfers membership at $z$. Finally intersections of the countable list of subsets of $V_b$ are transferred by $e$ using the coding of the list as a single subset of $V_b$ and the fact that $e$ fixes $\omega$.

## Uniqueness of the target ordinal

**Proposition.** No two local maps realizing $T(e)$ can have different targets.

Suppose $e'$ has higher target $\gamma'>\gamma$. Inside $W_b$ the following statement holds with the sequence of predicates $C_n\cap V_b$ as parameter:
there is no local map with inaccessible source and target strictly below $b$ satisfying every predicate at the corresponding finite trace. This is a single formula because the sequence has been supplied as a set parameter and satisfaction for the smaller set structures is coded below $b$. All the relevant smaller tests are absolute. By elementarity the corresponding statement holds at $\gamma'$ with the transported predicates. But the original $e$ is a witness there. Its graph, satisfaction relations for both of its structures, and all its finite traces lie below $\gamma'$. Membership of its $n$th trace is correct by the transfer just proved using $e'$. This is a contradiction.

Uniqueness here concerns the target, not all the higher values of the local map.

**Corollary.** There is no $p:V_\lambda\to V_\lambda$ elementary with critical sequence cofinal in $\lambda$ and $b+\omega<\operatorname{crit}p\le\gamma$. Otherwise $p\circ e$ has exactly the same trace and a strictly higher target. In particular every $r\in E_0$ of critical point $b$ has $r(b)>\gamma$: apply the preceding observation to $r\cdot r$.

## What is missing

In the definition of compatibility one cannot replace the witnesses at all finite cutoffs by one global $E_0$ witness. In fact the corollary rules this out at the minimum. An argument that inflates the target by postcomposition while preserving the low trace has to establish the availability of that postcomposition **at the minimum**, not only at the genuine I1 starting point.
