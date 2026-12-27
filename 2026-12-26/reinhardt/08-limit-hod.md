# 8. The two descriptions of the limit HOD

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Throughout $P=(N,p)=(N_\omega,j_\omega)$, $I_m=i_{m,\omega}$, and $s(x)=i_{\omega,\omega+\omega}(x)$ for $x\in N$.

## The identity

We have

$$
                    \mathrm{HOD}^V_P=\mathrm{HOD}^{N}_{p}.
$$

Indeed the right hand side is contained in the left by relativization. For the reverse inclusion let $x\in\mathrm{HOD}_P^V$. By [Schlutzenberg, Theorem 3.7 and Lemma 3.6](https://arxiv.org/pdf/2002.01215), $x\in N$ and $s(x)=I_m(x)$ for sufficiently large $m$. Choose a definition of $x$ over $V$ from $P$ and a finite tuple of ordinals. Since $P$ is computed by iterating from $j_m$ through $\omega$ stages, applying $I_m$ gives a definition of $s(x)$ over $N$ using $M_{\omega+\omega}$ and ordinal parameters. Both this class and the injective function $s$ are definable over $(N,p)$, so $x$ is ordinal-definable over $(N,p)$. This applies also to its transitive closure.

In this notation [note 7](07-eventual-stationarity.md) concerns the nested models

$$
   \mathrm{HOD}^V_{j_0}\supseteq \mathrm{HOD}^V_{j_1}
       \supseteq\cdots\supseteq \mathrm{HOD}^{N}_{p}.
$$

## Simultaneous action of the lifted roots

Recall $A_m$ from [note 2](02-square-root-comparison.md), the class obtained by transporting the original $j$ through $I_m$. Put $J=j\restriction N$, understood as an external map on $N$. Since $j$ preserves $P$, $J$ is elementary for the predicate $p$. For $k<m$ we have the exact identity

$$
               A_m\circ I_k=p\circ J\circ I_k.
$$

To verify it, observe that

$$
 j(i_{k,m}(x))=i_{k+1,m+1}(j(x)),\qquad
 J(I_k(x))=I_{k+1}(j(x)).
$$

These are the shifts of the corresponding iteration definitions. Therefore

$$
 \begin{aligned}
 A_m(I_k(x))
   &=I_m(j(i_{k,m}(x)))\\
   &=I_m(j_m(i_{k+1,m}(j(x))))\\
   &=p(I_{k+1}(j(x))).
 \end{aligned}
$$

Consequently for every $y\in N$, the values $A_m(y)$ eventually equal $p(J(y))$. This holds for sets, not just ordinals. The threshold is uniform on each individual range $I_k[V]$. A uniform threshold on all of $N$ is not asserted.

The corresponding action on class predicates, computed by transporting all bounded restrictions, gives

$$
                     A_m\cdot A_k=p\cdot (A_{k+1}\cdot A_{k+1})
                     \qquad (k<m).
$$

Indeed the same proof applies to $j$ as an extra predicate, whose image under the first shift $j$ is $j_1$. Instead of transferring classes one can check the identity on images of restrictions $j\restriction V_\alpha$, with $\alpha$ unbounded; these give cofinally long initial segments of both sides.

## A tempting comparison that does not yet work

In the model $N$, all the $A_m$ carry the predicate $p$ to $p\cdot p$. In particular these are embeddings with a common target on the corresponding HODs. This alone does not allow one to use [Goldberg, Theorem 3.5](https://arxiv.org/pdf/2103.13961#page=5). For example $A_1$ has a different critical point from $p$, but its ordinal action is not amenable to $\mathrm{HOD}^{N}_{p}$ at the relevant cut, by applying [note 3](03-one-step-obstruction.md) inside $(N,A_1)$. Enlarging the source to a model in which the compared maps are amenable requires checking that the target remains common. For instance composing on the right by $I_k$ for $k<m$ removes precisely the discrepancy one wanted to exploit.
