# The finite expanded iterates have intersection exactly L(X)

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is a Bukovský–Dehornoy type calculation. The proof below also yields an external closure fact for $M$ relative to $N_0$. No determinacy or rank Berkeley assumption enters.

## 1. Statement

Assume ZFC and proper I0 as in [01](01-escape-and-stationarity.md). Write

$$
 X=V_{\lambda+1},\quad M=L(X),\quad N_n=M[J_n],\quad
 P=M_\omega,\quad G=P[J_\omega].
$$

The $J_n$ are the successive proper shifts. Use the expanded iteration $\widehat I_{n,m}:N_n\to N_m$ and $\widehat I_n=\widehat I_{n,\omega}:N_n\to G$, restricting on $M$ to $I_{n,m}$ and $I_n$. Then:

1. $N_{n+1}\subsetneq N_n$ for all $n$, and $\bigcap_{n<\omega}N_n=M$.
2. If $F\in N_0$ has domain $X$ and **each individual value** belongs to $M$, then $F\in M$. The same holds for any domain which is an image of $X$ in $M$.
3. For the coloring $h$ in [21](21-shift-coloring.md), the least finite bound on colors on some unbounded subset of $\Theta$ computed in $N_n$ is exactly $n$. There is no such bound in the intersection.

Thus new sets appear at $\Theta$, but functions with any fixed ordinal domain below $\Theta$ and old values do not change, with no bound on the ranks of their values. The closure claim also applies to $X$, which is not wellorderable in $M$.

## 2. The iteration data we use

By [Schlutzenberg, Lemma 3.12, Theorems 4.2 and 4.4, and Lemmas 6.2 and 6.4](https://arxiv.org/pdf/2006.01077), the expanded finite ultrapowers are internal to $N_0$, their systems up to $\omega$ are uniformly definable there using the initial measure, and $G\subseteq M$. The latter inclusion can also be seen from eventual stability of $J_\omega|\Theta$ and the base at the limit. In the finite stages $N_n=L(X,J_n|\Theta)$, where the ordinal action suffices. Indeed cofinally many fixed good levels can be read off with the ordinal graph, and their low parameter action is given by $i_n=J_n|V_\lambda\in X$. See [01](01-escape-and-stationarity.md) and the proof of Theorem 6.10 in the reference. In particular $N_n$ has a definable class of codes from an ordinal and one member of $X$, allowing the measure or embedding predicate as an additional fixed parameter.

For every ordinal $\xi$ there is an eventual constant

$$
             \xi^*=\lim_{n\text{ eventually}} I_n(\xi).
$$

Indeed the proper shifts eventually fix $\xi$. The operation $\xi\mapsto\xi^*$ is definable over $M$ from $i_0$ by Lemma 6.2 of the reference. It is important that we use this eventual value only on the ordinals, not on arbitrary members of $X$.

The sequence $\langle I_n|X:n<\omega\rangle$ belongs to $M$. Take the sequence of maps on $V_\lambda$ in [06](06-stationary-at-the-limit.md) and extend them to $X$ by taking unions on bounded restrictions, using continuity at $\lambda$. Thus for $x_n=I_{n+1}(i_n)$ as in [迭代 03](../iterations/03-prikry-presentation.md), the entire sequence $\vec x$ is in $M$.

## 3. Simultaneous transport

Suppose $F\in N_0$ has domain $X$ and $F(y)\in N_n$ for every $n$ and every $y$. Then

$$
             (n,y)\longmapsto \widehat I_n(F(y))                    \tag{1}
$$

belongs to $M$.

Here are the details that avoid a choice of representatives indexed by $X$. Each element of $N_n$ has the form $\widehat I_{0,n}(f)(s_n)$ for some $f:X^n\to N_0$ in $N_0$, where

$$
          s_n=\langle I_{r+1,n}(i_r):r<n\rangle.
$$

This follows inductively by adding one ultrapower seed at the end. At the next stage represent the previous-stage function with domain $X$ by a function of the earlier seeds, evaluating its value at the last coordinate, using a default when ill typed. In particular $\widehat I_n(s_n)=\vec x|n$.

In $N_0$ construct a partial array $E(n,y,z)$, $y,z\in X$. Among all codes for such functions $f$ with parameter $z$ and $\widehat I_{0,n}(f)(s_n)=F(y)$, use the one with least ordinal index, outputting $f$ itself. Some $z$ works for each $(n,y)$ by the coding of $N_0$, since several $X$-parameters can be tagged into one. This is a set by Replacement, using the internal definability of the iteration. There is no assertion that the entire array belongs to $M$.

Now $\widehat I_0(E)\in G\subseteq M$. Evaluate this partial array only at

$$
           (n,I_0(y),I_0(z)),\qquad z\in X .
$$

For every defined entry take the resulting function and evaluate it at $\vec x|n$. All these calculations can be made in $M$. For each $n,y$ at least one value occurs and each such value is

$$
 \widehat I_0(f)(\vec x|n)
 =\widehat I_n\bigl(\widehat I_{0,n}(f)(s_n)\bigr)
 =\widehat I_n(F(y)).
$$

Thus the partial array defines the single-valued map (1) in $M$. Using the actual images of $z$ is essential, as there may be extra entries outside this range.

## 4. Decoding

Let $p$ be a fixed parameter-free definable class surjection $\mathrm{Ord}\times X\to M$ over $M$, allowing $X$ as a named base. For $F$ as in §3 suppose in addition that every element of every $F(y)$ belongs to $M$. Choose $\rho$ high enough that these elements are all in $p[\rho\times X]$. This only requires a bound by least ordinal codes. Let $p_*$ be the corresponding class over $P$ with base $X_*=I_0(X)$.

For $y,z\in X$ and $\xi<\rho$ the following test is correct:

$$
 p(\xi,z)\in F(y)
 \quad\Longleftrightarrow\quad
 \forall^\infty n\quad p_*(\xi^*,I_n(z))\in\widehat I_n(F(y)).
$$

Indeed for all sufficiently large $n$ the left argument in the right-hand membership test is exactly $I_n(p(\xi,z))$. All the data for the right side are available in $M$. This reconstructs $F$ in $M$.

This proves assertion 2 by transitivity. Other domains follow by precomposing with a surjection belonging to $M$. If there were an element of the intersection outside $M$, take one of least rank. Its members all belong to $M$, so apply the decoding to the constant function with this value. This proves the intersection equality.

## 5. Strictness and the numerical spectrum

The internal one-step ultrapower in $N_n$ is $N_{n+1}$. Equality would give a nonidentity parameter-definable elementary self-embedding of the universe in $N_n$ via the ultrapower, contradicting Suzuki's theorem, as in [Schlutzenberg, Lemma 5.1](https://arxiv.org/pdf/2006.01077#page=27). Thus the inclusions are strict. The graph $J_m|\Theta$ belongs to $N_n$ exactly for $m\ge n$. For $m<n$ this follows from strictness and the coding $N_m=L(X,J_m|\Theta)$. Apply [21 §3](21-shift-coloring.md) to obtain assertion 3.

In particular, each $N_n$ individually destroys the stationarity of the set $A$ in [20](20-single-nonreflection.md), while the intersection regards $A$ as stationary. A club witnessing the destruction cannot be treated as a common parameter of the entire family.
