# 21. Sparse limits in ZFR

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Continue [20](20-deleting-roots-as-predicates.md). The finite deletion law now gives a system of inner models ordered by $\mathcal P(\omega)/\mathrm{fin}$. This argument was prompted by the I0 calculations in [26](../main/26-independent-roots.md), [27](../main/27-expanded-sparse.md) and [30](../main/30-ordinal-support.md). Here we work in ZFR and the support calculation uses arbitrary elements of $N$.

Throughout, classes are defined in the ambient language with $j$. Elementarity with additional predicate symbols always uses specified transports of those predicates. No elementary selfmap of $(V,j)$ preserving the predicate $j$ is assumed.

## Finite range calculations

Put $R_i=v_i[N]$, and for $S\subseteq\omega$ put $Y_S=\bigcap_{i\in S}R_i$, setting $Y_\varnothing=N$. For finite $F$, let $g_F$ be the ordinary composition of the $v_i$ with $i\in F$ in increasing order from left to right, the smallest index outermost.

We have

$$
              x\in R_i\quad\Longleftrightarrow\quad v_i(x)=p(x)
              \qquad(x\in N).                                      \tag{1}
$$

Indeed, $v_i\cdot v_i=p$ gives the forward implication. For the converse take a bounded graph $b=v_i\restriction V_\theta^N$ with $x\in\operatorname{dom}v_i(b)$. The transported graph has value $v_i(x)$ at $x$. Thus $x$ is in the range of $b$ by elementarity. The same argument works for two maps $u,t$ into the same structure with $t=u\cdot b^*$, using a bounded restriction of $b^*$ in the source. In this case $t(x)=u(x)$ implies $x\in\operatorname{ran}u$, since the graph $u(b)$ is injective and $u(b)(u(z))=u(x)$ for some $z$.

For $i<r$ we have $v_r\cdot v_i=p\cdot v_i$. In fact $v_r$ and $p$ agree on $I_r[V]$ by (1), and cofinally many defining graphs for $v_i$ are in $I_{i+1}[V]\subseteq I_r[V]$. Hence

$$
              v_i(x)\in R_r\quad\Longleftrightarrow\quad x\in R_r.
                                                                    \tag{2}
$$

To see this, compare the values of $v_r$ and $p$ at $v_i(x)$ using the same injective transported map $p\cdot v_i$. Peeling off the least index gives by induction

$$
                            Y_F=g_F[N].                            \tag{3}
$$

Every $x\in N$ is in $I_m[V]$ for some $m$, hence in every $R_r$ for $r\ge m$. In particular each $x$ misses just finitely many of the $R_r$.

## Exact tail ranges

For $n<\omega$,

$$
                 I_n[V]=N\cap\operatorname{Fix}(A_n)=Y_{[n,\omega)}.
                                                                    \tag{4}
$$

The first class is contained in both others by [Schlutzenberg, Lemma 3.4](https://arxiv.org/pdf/2002.01215#page=7) and $I_r=v_r\circ I_{r+1}$.

Suppose $x=I_m(y)$ with $m\ge n$ and $A_n(x)=x$. By transport of tail definitions,

$$
          I_{m+1}(A_n(y))=A_n(I_m(y))=I_m(y)=I_{m+1}(A_m(y)).
$$

If $m>n$, $A_m=A_n\cdot A_{m-1}$, so the bounded graph argument of (1) applied to $A_n(y)=A_m(y)$ gives $y=A_n(z)$. Then $A_n(z)=A_{m-1}(z)$. Inductively $y\in A_n^{m-n}[V]=i_{n,m}[V]$, where the exponent denotes composition. This last identity follows from $A_n\circ A_i=A_{i+1}\circ A_n$ for $i\ge n$. Thus $x\in I_n[V]$.

Now take $x\in Y_{[n,\omega)}$ and choose $m\ge n$ with $x\in I_m[V]$. By (3), $x=g_{[n,m)}(z)$. The map $A_m$ preserves each earlier $v_i$ by [20](20-deleting-roots-as-predicates.md) and fixes $x$, hence fixes $z$. We just proved that $z=I_m(t)$ for some $t$. Consequently $x=I_n(t)$.

## Direct limits

Write $A\subseteq\omega$ for the indices to **retain**. Form the limit of stages $V$ at $n<\omega$ with transition

$$
           t_n^A=\begin{cases}
              \mathrm{id} & n\in A,\\
              A_n         & n\notin A .
           \end{cases}
$$

The maps $k_n=g_{A\cap n}\circ I_n:V\to N$ satisfy $k_{n+1}\circ t_n^A=k_n$ by the two factorizations of $I_n$ in note 20. By (2)–(4),

$$
            k_n[V]=Y_{(A\cap n)\cup[n,\omega)},\qquad
            \bigcup_{n<\omega} k_n[V]=Y_A .
$$

The second identity uses finite omission for every element of $N$. The ranges are increasing elementary substructures of $N$, so their union is elementary. Membership on $Y_A$ is set-like, wellfounded and extensional. Its collapse $M_A$ is a transitive proper class, with all ordinals since its pre-collapse ordinals include the unbounded range of $I_0$. The collapse can be formed on each downward closure inside a transitive set, using Separation and Replacement with $j$.

Write $k_A:M_A\to N$ for the inverse collapse and $J_{A,n}:V\to M_A$ for the stage maps. Then

$$
            k_A\circ J_{A,n}=k_n,\qquad
            J_A=J_{A,0},\qquad k_A\circ J_A=I_0.                  \tag{5}
$$

In particular $M_A\subseteq V$ is an inner model of ZF. If $A$ is finite then $M_A=N$ by (3). If $A$ is cofinite then $M_A=V$ by eventual identity.

There is also a transported predicate $j^A$ with

$$
                    J_A:(V,j)\longrightarrow(M_A,j^A)
$$

elementary in the expanded language. At each finite stage transport the current class predicate by bounded restrictions under $t_n^A$. Every predicate used at a finite stage is definable from the ambient $j$ and set parameters. Thus the finite reflection argument in [note 2](02-square-root-comparison.md) applies, whether or not the transition is definable from the current transported predicate. The direct limit predicate is defined by agreement on representatives under these elementary maps. The first-order direct limit argument works one formula at a time. In particular $(M_A,j^A)$ satisfies ZFR. The same construction applies to an additional finite list of predicates such as $P=(N,p)$ and the joint predicate $\vec v$.

## Infinite retained sets

If $A$ is infinite with increasing enumeration $(a_i:i<\omega)$, the predicates transported by $J_A$ satisfy

$$
             P^A=P,\qquad v_i^A=v_{a_i},\qquad
             J_A(\kappa_i)=\kappa_{a_i},\qquad J_A(\lambda)=\lambda .
                                                                    \tag{6}
$$

In particular $N\subseteq M_A$. To check the collapse in (6), consider the subsystem with domain $N$, preserved by all transitions. For an element $I_m(y)$ at stage $n$, take $m\ge n$. At a deletion before $m$, transport changes this representation to $I_{m+1}(A_n(y))$. At a retention the representation is unchanged. Thus the difference between the representation index and stage number falls by one at each retention until it is zero. From that point onward all transitions fix the element, by (4). Every element of $N$ occurs as a stable eventual value by starting late enough. Consequently eventual value gives the membership isomorphism of this subsystem onto $N$. The subsystem is transitive in the full limit because $N$ is transitive at every stage. Its collapse is therefore the actual $N$. The predicate $p$ is preserved as well, by evaluating it on a stable element and then going late enough to stabilize its image.

At finite stage $n$ the transported joint predicate of roots is the subsequence with index set $(A\cap n)\cup[n,\omega)$, by the deletion formula of note 20. Each fixed coordinate $i$ is eventually $v_{a_i}$. Evaluating on eventual representatives proves the second assertion of (6). Since $P,\vec v$ were defined from $j$, these are the predicates computed internally from $j^A$. Taking the critical points of the transported roots gives the last assertions of (6). All members of $I_0[V]$ are fixed by $J_A$ as they lie in this subsystem and are fixed at all stages.

Write $I_0^A$ for the ordinary first limit map calculated inside $(M_A,j^A)$. By applying (4) there,

$$
          I_0^A[M_A]=\bigcap_i v_i^A[N]=Y_A.
$$

Since the inverse collapse is unique, $I_0^A=k_A$. In particular $I_0^A J_A=I_0$.

## Inclusion and composition

If $A\subseteq B$ are infinite, enumerate $B$ by $b_i$ and put $C=\{i:b_i\in A\}$. This real is available in $M_B$, since the stage maps have critical points above $\omega+1$ whenever nontrivial. Inside $(M_B,j^B)$ perform the same construction retaining $C$. By (6) its pre-collapse class is $\bigcap_{i\in C}v_{b_i}[N]=Y_A$. Both calculations have the same transitive collapse, so

$$
           M_C^{M_B}=M_A\subseteq M_B,\qquad
           J_C^{M_B}\circ J_B=J_A .                               \tag{7}
$$

For the last assertion compose on the left with $k_A$ and use (5) and $I_0^B=k_B$. If $B\setminus A$ is finite, the internal transitions are eventually identities, giving equality of the models. Finite changes thus have no effect, including when both index sets are finite.

The exact order is

$$
                   M_A\subseteq M_B
                    \quad\Longleftrightarrow\quad A\subseteq^* B.
                                                                    \tag{8}
$$

Sufficiency follows from (7) and $M_F=N$ for finite $F$. To prove necessity, suppose $A\setminus B$ is infinite. The increasing critical sequence $\langle\kappa_i:i\in A\rangle$ belongs to $M_A$ by (6). If it belonged to $M_B$, it would be represented at some stage $n$, so all its terms would belong to $J_{B,n}[V]$ because $\omega$ is fixed. Take $d\in A\setminus B$ with $d\ge n$. The map $J_{B,d+1}$ fixes $\kappa_d$ by pointwise stability of $V_{\kappa_d+1}$ at every later transition. But $\kappa_d$ is omitted by $t_d^B=A_d$, hence is not in $J_{B,n}[V]$, a contradiction.

This yields an order embedding of $\mathcal P(\omega)/\mathrm{fin}$ by inner models, each carrying a transported Reinhardt predicate. Formula (8) alone gives no conclusion that pairwise intersections of these models are again among them.
