# 7. Eventual stationarity and exact recovery of fixed points

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

**Status.** Necessary consequences of ZFR, using [note 1](01-iterated-cut.md).

Put $P=M_\omega=(N_\omega,j_\omega)$, $H=\mathrm{HOD}_P^V$ and $H_m=\mathrm{HOD}_{j_m}^V$ for $m<\omega$. Let $\mu$ be the common cut in note 1, regular and uncountable in each of these ZFC inner models. Then $H\subseteq H_{m+1}\subseteq H_m$, and in the theory with the predicate, $j_m$ carries $H_m$ to $H_{m+1}$ and $H$ to itself.

## The star map

Write $s(\alpha)=i_{\omega,\omega+\omega}(\alpha)$ and $I_m=i_{m,\omega}$. The function $s\restriction\mu$ belongs to $H$, is strictly increasing, and is cofinal in $\mu$. It is computable using $P$ by forming the next limit iterate, and $s(\mu)=\mu$ by note 1. By [Schlutzenberg, Lemmas 3.4–3.6](https://arxiv.org/pdf/2002.01215), if an ordinal $\alpha$ is fixed by all the $j_n$ for $n\ge m$, then $s(\alpha)=I_m(\alpha)$. Every ordinal has this property for sufficiently large $m$.

The map $s$ is continuous at any $\alpha<\mu$ of cofinality $\omega$ in $H$. Take a cofinal sequence $a\in H$ of length $\omega$ in $\alpha$. It is definable using $P$ and finitely many ordinal parameters. Each sufficiently late $j_n$ fixes those parameters and preserves $P$, hence fixes $a$ as a set and also each of its terms. Beyond this common threshold,

$$
                s(\alpha)=I_m(\alpha)
                   =\sup_{k<\omega}I_m(a(k))
                   =\sup_{k<\omega}s(a(k)).
$$

This needs a simultaneous threshold for the whole sequence. Eventual stabilization for individual terms alone would not suffice.

## Eventual stationarity

**Theorem.** If $S\in H$ is stationary in $\mu$ in $H$ and concentrated on points of cofinality $\omega$ there, it is stationary in every sufficiently late $H_m$.

Suppose instead that $S$ is nonstationary in some $H_m$ after all the ordinal parameters in its definition from $P$ have stabilized. Choose any club $C\in H_m$ disjoint from $S$. Its image $C^\ast=I_m(C)$ belongs to $\mathrm{HOD}_{j_\omega}^{N_\omega}$ and therefore to $H$: the definition of this set of ordinals in $(N_\omega,j_\omega)$ can be used in $V$ with the predicate $P$. The set $C^\ast$ is a club in $\mu$ disjoint from $I_m(S)$, by elementarity and absoluteness of unboundedness and closedness.

For every $n\ge m$ we have $I_n(S)=I_m(S)$, since each transition fixes $S$. For any $\alpha\in S$, taking $n$ sufficiently large for that individual $\alpha$ gives

$$
                       s(\alpha)=I_n(\alpha)\in I_m(S).
$$

In $H$ take the club of common limit closure points of $s\restriction\mu$ and the increasing enumeration of $C^\ast$. At such a point $\alpha$ of cofinality $\omega$ in $H$, continuity and monotonicity give $s(\alpha)=\alpha\in C^\ast$. Thus the club misses $S$, a contradiction.

The same proof shows that if $S$ is fixed already by $j_m$ and by every later $j_n$, it is stationary in $H_m$.

## A fixed partition

Let $\langle S_\xi:\xi<\mu\rangle\in H$ be a partition of the ordinals of cofinality $\omega$ in $H$ into stationary pieces, fixed as an object by every $j_n$, as in note 1. Then

$$
       \boxed{\quad S_\xi\text{ is stationary in }H_m
                  \quad\Longleftrightarrow\quad j_m(\xi)=\xi .\quad}
$$

If $j_m$ fixes $\xi$, then so does every later $j_n$ by self-application. Apply the theorem in its fixed-set form. Otherwise the club of closure points of $j_m\restriction\mu$ in $H_m$ misses $S_\xi$: any member of the intersection would be fixed by $j_m$ by countable cofinality, yet the image color differs.

The surviving labels are cofinal. Their set, together with the common family of surjections $F_b$ in note 1 and the low graph $j_m\restriction V_\nu$, recovers the whole ordinal graph $j_m\restriction\mu$. For input $\alpha$, find a surviving $b>\alpha$ and evaluate $F_b$ with each input replaced by its $j_m$-image. Because $j_m(b)=b$, the same surjection works on both sides. Note 3 implies that this surviving label set for $m=0$ is not uniformly available from $q=j_1$ and a parameter in $V_{\nu+1}$.

The labels $\kappa_m$ give a succession of different failures in different inner models. There is no single stage at which all pieces simultaneously survive.
