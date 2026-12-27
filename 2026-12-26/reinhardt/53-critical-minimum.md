# 53. The first occurrence of the critical point at a repeated minimum

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use [51](51-independent-descriptions.md) and [52](52-nested-height-tests.md). This note retains the large ordinal movement conclusion while controlling the critical point. All computations stay in the weak version with the system $\mathcal F$. No contradiction has been obtained.

## 1. A fixed set of predictions

Let $\mathcal S$ be the set of all allowed normalized row arrays in $D=\mathrm{OD}_{\mathcal F}$. This is itself in $D$ and has a uniform rank bound. Require $\mathcal S$ to be fixed by all the maps, and require the critical point of each realizing map to be below $\lambda$, with critical sequence cofinal there. These requirements may be imposed at the start of the calculation of 51 §2. All sufficiently late shifts fix $\mathcal S$, by the definition from the fixed ordinals and $\mathcal F$. The new rank margins can be chosen before the fork argument. In particular the family of permitted predictions used in the construction remains the same.

For a description $d=(\pi,A,s,a)$ the critical point is read from the ordinal action $a=e|\nu$. For a family $P$ of descriptions let $P[c]$ be its part with this critical point $c$. Define

$$
       m(P)=\min\{c<\lambda:\exists\pi\ \forall s\in\mathcal S\
                   \exists A,a\quad(\pi,A,s,a)\in P[c]\}
$$

when the set is nonempty, and use the default $\lambda$ otherwise. As a predicate on $P,c,\pi$, require also that $\pi$ be from a supplied fixed set of parameters in $D$, obtained by intersecting the whole parameter space with $D$. This set can also be included among the fixed constants. This last condition is needed for the definition of the predicted array in 50 to belong to $D$; a complete prediction for an arbitrary nondefinable parameter is not supplied by 49.

In the notation of 52 put $c_i=m(D_i)$. Then $c_i<\lambda$ for all $i\le\Theta$. In fact for the prescribed markers in 52 §2 the upper maps of the single run of [49](49-paired-seeds-and-true-tables.md) all have the same critical point $m(x)$ of the fork calculation, independent of the target predicted. This gives a common bound below $\lambda$ for the $c_i$'s. The sequence is nondecreasing, since the predicate witnessing a given $c,\pi$ is positive in $P$.

For every $i$, a $\pi$ witnessing $c_i$ supplies a complete predictor for the row construction using $D_i[c_i]$: the recursively constructed array is in $D$, hence in $\mathcal S$. The short-table and transfer tests for all members of this family are part of their descriptions. The proof of 51 §3 therefore gives a number

$$
                 B_i=B_*(D_i[c_i])<\nu
$$

with

$$
     \sup\{a^n(B_i):(\pi,A,s,a)\in D_i[c_i],\ n<\omega\}=\nu.       \tag{1}
$$

Indeed the orbit of $B_i$ dominates the orbit of the smaller bound for the particular $\pi$, and the latter have cofinal suprema by that proof. Every description in (1) has realizations passing $C_i$ with arbitrarily high markers.

## 2. An ordinal closed under each witnessing map

Suppose $j<i$, $c_j=c_i=c$, and $j$ is the first occurrence of $c$. Fix any realizing $e$ of critical point $c$ passing $C_i(e,R)$. In its rank the sequence

$$
                   b_h=m(L_h^\sigma(R))
$$

is definable from fixed objects, is nondecreasing, and agrees with $c_h$ for $h<i$. Thus

$$
     b_{e(j)}=e(c)>c,\qquad
     b_{e(h)}=e(c_h)=c_h<c\qquad(h<j).
$$

It follows that

$$
                 e[j]\subseteq j,\qquad e(j)\ge i.                \tag{2}
$$

In particular any ordinal strictly between $j$ and $i$, or $i$ itself, fixed by all such realizations is impossible. Also

$$
                         j<\nu\quad\Longrightarrow\quad B_i\ge j   \tag{3}
$$

by (1) and closure of $j$. For $j\ge\nu$ this latter argument says nothing.

Write $J_d$ for the first occurrence of any earlier value $d<c$. Then $e(J_d)=J_d$, since $J_d$ is computed from $d$ using the internal sequence, and $d$ is fixed. Upper bounds determined from such a $J_d$ and the fixed constants are therefore fixed too. This does not automatically fix $\sup_{d<c}J_d$, since $c$ itself moves.

## 3. How many earlier values are needed?

A repeated value $c$ has exactly $c$ many distinct earlier values, in the sense that the order type of their set is $c$. It is at most $c$. If it were $\xi<c$, the index $j$ would be the first occurrence of the $\xi$-th distinct value in the internal sequence. This defines $j$ from a fixed ordinal, contrary to (2).

There is a more general version. Suppose a property of positions $h$ in the internal sequence is definable from fixed parameters using only values below $i$ for all $h\le j$, and is true of $j$. Suppose also it selects only first occurrences. Then the earlier selected positions have order type exactly $c$. Otherwise the order index of $j$ in this definable class of positions is fixed, giving the same contradiction. For example if $\zeta>0$ is fixed and $j+\zeta<i$, then already $c$ earlier distinct values have a constant interval through their respective first position plus $\zeta$. The defining test looks only up through $j+\zeta$.

## 4. The terminal interval

For any regular fixed parameter $\Omega>\lambda$ within the length of the calculation, $c_h$ is constant on a final interval $[j,\Omega)$, by regularity and the common bound. But $c_\Omega$ strictly exceeds this value: at $i=\Omega$, (2) would contradict $e(\Omega)=\Omega$. In particular, for $\Omega=\nu$, the corresponding $B_i$ for $j<i<\nu$ lie at or above the first index $j$, while realizations of the one critical point send $j$ arbitrarily high in $\nu$. This leaves open how to control the first index itself.
