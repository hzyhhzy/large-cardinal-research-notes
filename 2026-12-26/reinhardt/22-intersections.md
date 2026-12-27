# 22. Exact intersections of sparse models

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use [21](21-sparse-models.md) in ZFR. For an arbitrary set $x$ put

$$
           D(x)=\{m<\omega:A_m(x)\ne A_{m+1}(x)\},
           \qquad K_m=A_m[V].
$$

The square-root equalizer argument of 21 gives

$$
                       m\notin D(x)\iff x\in K_m.
$$

We prove

$$
       x\in M_C\quad\Longleftrightarrow\quad
       \forall z\in\operatorname{tc}(\{x\})\quad D(z)\subseteq^* C .
                                                                  \tag{1}
$$

In particular

$$
                        M_A\cap M_B=M_{A\cap B}.                  \tag{2}
$$

There is no countable choice hypothesis. All of the following maps are definable in the language with $j$.

## A tail can be pulled back

Write $T_n=J_{C,n}:V\to M_C$ for the map from stage $n$ of 21. This is also the initial map for the sparse limit retaining $C\cup n$. The tail beginning at $n$ uses only $A_n$, $n$, and $C$ for its definition. Indeed all the later $A_i$ are computed by successive self-application. Although wellfoundedness was proved using the original sequence, calculation of a particular image needs just the tail system. For a representative $u$ at stage $n$, restrict at each later stage to the transitive closure of the singleton of the current image of $u$. The quotient of this set system is the full downward closure of the limit representative. Its collapse calculates $T_n(u)$. This description also gives the same class map whenever the same tail system is used after a different finite prefix.

In particular $T_{m+1}$ is the transport by $A_m$ of a class map on $V$. Use the same formula with the predicate $A_m$ in place of $A_{m+1}$, and keep $m+1,C$ as parameters. They are fixed, and $A_m:(V,A_m)\to(V,A_{m+1})$ is elementary. Two consequences will be used:

$$
\begin{split}
                &T_{m+1}(A_m(z))\in K_m,\\
       x\in K_m\quad&\Longrightarrow\quad
                 \{z:T_{m+1}(z)\in x\}\in K_m.                  \tag{3}
\end{split}
$$

The second set is bounded in rank by the rank of $x$, since elementary maps do not decrease ranks. These consequences only require definability of the indicated images and sets in the target from the displayed parameters.

## The range at any given stage

For arbitrary $x$, the following hold:

$$
\begin{aligned}
         x\in T_n[V] &\Longrightarrow D(x)\setminus C\subseteq n,\\
         D(x)\setminus C\subseteq n
                  &\Longrightarrow x\cap M_C\in T_n[V].         \tag{4}
\end{aligned}
$$

For the first implication, at each $m\ge n$ with $m\notin C$ we have $T_n[V]\subseteq T_m[V]$ and $T_m=T_{m+1}\circ A_m$. Apply (3).

For the second implication put

$$
                          y_r=\{z:T_r(z)\in x\}\qquad(r\ge n).
$$

At a retained index $m$, $y_m=y_{m+1}$. At an omitted index $m$, (3) gives $y_{m+1}\in K_m$. Now

$$
                 z\in y_m\iff A_m(z)\in y_{m+1},
$$

so $y_{m+1}=A_m(y_m)$ by elementarity. Thus $T_r(y_r)$ is independent of $r\ge n$. It has exactly the desired elements. Indeed any $b\in M_C$ has a representative $b=T_r(z)$ with $r\ge n$, and

$$
       b\in T_n(y_n)\iff b\in T_r(y_r)\iff z\in y_r\iff b\in x.
$$

This proves (4). It yields in particular

$$
                 T_n[V]= M_C\cap\bigcap_{m\ge n,\ m\notin C}K_m.
                                                                    \tag{5}
$$

Every element of $M_C$ belongs to some $T_n[V]$, proving necessity in (1) by transitivity. For sufficiency use rank induction. The hypothesis for $x$ passes to all of its elements, so $x\subseteq M_C$. Take $n$ large enough in (4) to get $x=x\cap M_C\in M_C$. This proves (1), and (2) follows since almost inclusion in each of two sets implies almost inclusion in their intersection.

For $x\subseteq N$ the criterion reduces to $D(x)\subseteq^*C$. For general $x$ the hereditary clause is essential. For example $V_{\lambda+1}$ is fixed by every $A_m$, yet it contains the critical sequence, which does not belong to $N$.

## Reindexing a support

Let $A$ be infinite with increasing enumeration $a:\omega\to A$. Then

$$
                              D(J_A x)=a[D(x)].                   \tag{6}
$$

To check this, first note the composition law

$$
                          J_A J_B=J_{a[B]}
$$

for infinite $B$. Indeed the left side is $J_B^{M_A}J_A$ by expanded elementarity, so apply (7) of note 21. A single omission at $m$ gives $J_{\omega\setminus\{m\}}=A_m$. No omitted $m$ is in $D(J_A x)$ by (4). For $m=a(i)$, let $\sigma_m$ enumerate $\omega\setminus\{m\}$ and put

$$
                   B=\sigma_m[A]\cup\{m\}
                    =\sigma_{m+1}[A]\cup\{m+1\}.
$$

Its entries at $i,i+1$ are $m,m+1$, respectively. Composition gives

$$
                  A_m J_A=J_B A_i,\qquad
                  A_{m+1}J_A=J_B A_{i+1}.
$$

Use injectivity of $J_B$ to get (6).

In particular on $N$ the supports $D(x)$ are finite and, for infinite $A$,

$$
                    J_A[N]=\{x\in N:D(x)\subseteq A\}.
$$

Here use (5) at $n=0$ and that the transport of the predicate $N$ by $J_A$ is $N$. This support on $N$ is different from the finite set of indices at which $x$ misses the ranges of the roots $v_i$ in note 21. For example $D(\kappa_r)=\{r\}$, while $\kappa_r\notin v_i[N]$ for every $i\le r$.
