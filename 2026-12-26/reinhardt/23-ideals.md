# 23. Every ideal gives an inner model

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work in ZFR with [21](21-sparse-models.md) and [22](22-intersections.md). An ideal here contains all finite subsets of $\omega$ and may be improper. For each ideal $\mathcal I$ define the transitive class

$$
       M_{\mathcal I}
          =\{x:\ \forall z\in\operatorname{tc}(\{x\})\
                                    D(z)\in\mathcal I\}.
$$

For the principal ideal modulo finite
$\mathcal I_A=\{T:T\subseteq^* A\}$
this agrees with $M_A$ of note 21. We will prove the following statements.

* Each $M_{\mathcal I}$ is an inner model of ZF between $N$ and $V$.
* Inclusion reflects and preserves inclusion of ideals, and arbitrary intersections correspond to intersections of ideals.
* Every ideal occurs as the least supporting ideal of a single set. Thus the principal models alone need not give a least model for a particular set.

## Closure under definitions

Let $j^{(m)}=A_m\cdot j$, with the dot denoting bounded-graph transport. Write $D^{(m)}$ for the support calculated with that predicate. Since the sequence of finite shifts of $j^{(m)}$ is the transport of the sequence of finite shifts of $j$, for $i\ge m$ we have

$$
             i\in D^{(m)}(z)\quad\Longleftrightarrow\quad
             i+1\in D(z)                                            \tag{1}
$$

for every set $z$. All the predicates in this calculation are on $V$. In particular $D^{(m)}(z)$ and $D^{(m+1)}(z)$ agree modulo finite, even if $z$ belongs to neither of the corresponding ranges. Every ideal on $\omega$ is fixed by the $A_i$. Consequently

$$
                        A_m\cdot M_{\mathcal I}
                              = A_{m+1}\cdot M_{\mathcal I}.        \tag{2}
$$

Here the dot on a class predicate means its transport, and (2) follows by applying (1) throughout the transitive closure.

If $y$ is uniquely defined in $V$ from the predicate $M_{\mathcal I}$ and parameters $x_1,\ldots,x_k$, (2) gives

$$
                       D(y)\subseteq\bigcup_{\ell=1}^k D(x_\ell).
                                                                    \tag{3}
$$

In fact at any position off the right-hand side the two adjacent maps give the same target definition with the same parameters. Any finite list of predicates of this form can be used simultaneously. In particular when $x_\ell\in M_{\mathcal I}$ and $y\subseteq M_{\mathcal I}$, the output belongs to $M_{\mathcal I}$.

Now $N\subseteq M_{\mathcal I}$ by note 22, so the class contains the ordinals and $\omega$. Pairing and Union follow from (3), as does Power Set by forming $\mathcal P(x)\cap M_{\mathcal I}$ in $V$. For Separation and Replacement relativize the given formula to $M_{\mathcal I}$. The output set exists in $V$ by the axioms for definitions with $j$. Its elements belong to $M_{\mathcal I}$, and (3) gives its membership there. The other axioms follow by transitivity and foundation. This proves ZF. In fact the same argument allows additional predicates given by the restrictions of any fixed finite list of the classes $M_{\mathcal J}$.

## Exact order, including arbitrary meets

For $T\subseteq\omega$ write $c_T=\langle\kappa_i:i\in T\rangle$, in increasing order. Then

$$
                            D(c_T)=T,\qquad
                   c_T\in M_{\mathcal I}\ \Longleftrightarrow\
                   T\in\mathcal I .                                \tag{4}
$$

For the first identity the finite shifts send the critical sequence to the corresponding single-deletion sequences. All entries and the individual ordered pairs in the graph belong to $N$. Thus taking transitive closures in the definition of $M_{\mathcal I}$ gives the equivalence. Monotonicity is immediate, and (4) proves order reflection. Arbitrary intersections, including the empty one with value $V$, are computed pointwise in the defining condition.

## One set can require a nonprincipal ideal

For each ideal $\mathcal I$ form the function

$$
                    H_{\mathcal I}=
                       \langle (V_{\lambda+1})^{M_T}:T\in\mathcal I\rangle .
$$

The domain is literally the set $\mathcal I$ of reals. We claim that $D(H_{\mathcal I})=\varnothing$. Indeed $A_m$ transports $M_T$ to $M_{\sigma_m[T]}$ when $T$ is infinite, by the internal sparse calculation (7) of note 21 with $B=\omega\setminus\{m\}$. For finite $T$ the same is true by preservation of $N$. The two index sets $\sigma_m[T]$ and $\sigma_{m+1}[T]$ differ by at most two points, so their associated models are equal. Both maps fix $\lambda$, and fix $\mathcal I$ pointwise as a set of reals and also as an object. This proves the claim. It likewise shows that every individual value has empty support.

We have the exact test

$$
                H_{\mathcal I}\in M_{\mathcal J}
                      \quad\Longleftrightarrow\quad
                      \mathcal I\subseteq\mathcal J .               \tag{5}
$$

If the function belongs to $M_{\mathcal J}$, then for each $T\in\mathcal I$ its value contains $c_T$, so (4) applies. Conversely if $\mathcal I\subseteq\mathcal J$, every value is a subset of $M_{\mathcal J}$ because $M_T\subseteq M_{\mathcal J}$. The empty supports of the values and of the function give membership by the hereditary criterion. Ordered pairs cause no problem by Pairing in $M_{\mathcal J}$.

For example, partition $\omega$ into a sequence of infinite sets $S_r$, and let $\mathcal I$ consist of the sets almost included in a finite union of these blocks. The condition $H_{\mathcal I}\in M_A$ says $S_r\subseteq^* A$ for every $r$. No such $A$ is least modulo finite, since one can remove the first member of $A$ in each block. Formula (5) resolves this failure by allowing all ideals.

More generally, the least ideal of a given $x$ is generated by the finite sets together with $\{D(z):z\in\operatorname{tc}(\{x\})\}$. All ideals are attained already by sets of rank less than $\lambda+\omega$ in (5).
