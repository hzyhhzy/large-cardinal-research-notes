# 20. Deleting roots as class predicates in ZFR

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is the ZFR counterpart of the deletion calculation for I0 in [26](../main/26-independent-roots.md). In ZFR we can use the roots on all of the first limit model. The deletion obstruction for their full ordinal actions permits **arbitrary set parameters**.

Use [Schlutzenberg, *On Reinhardt cardinals*, §§3.2–3.7](https://arxiv.org/pdf/2002.01215#page=6), with the notation of [note 1](01-iterated-cut.md). Thus $A_i=j_i$, $P=(N,p)=(N_\omega,j_\omega)$ and $I_i=i_{i,\omega}$. We use these as class predicates over $V$. A class obtained by transporting a further predicate through the iteration is formed by taking the union of the images of its bounded restrictions. For the expanded-language justification see [note 2](02-square-root-comparison.md), first section. Besides elementary transport, the two facts we use repeatedly are

$$
 I_i=I_{i+1}\circ A_i,\qquad
 \forall x\in N\quad I_i(x)=s^*(x)\ \text{for all sufficiently large }i,
 \qquad s^*=i_{\omega,\omega+\omega}.
$$

The star map on $N$ is definable from $P$.

## The sequence

For each $i<\omega$ let $v_i$ be the transport of $A_i$ to $N$ by $I_{i+1}$, so

$$
 v_i=\bigcup_{\theta\in\mathrm{Ord}}
                  I_{i+1}(A_i\restriction V_\theta).
$$

Each is an elementary selfmap of $N$, with every bounded restriction belonging to $N$. We have

$$
 v_i\cdot v_i=p,\qquad v_i\circ I_{i+1}=I_i,\qquad
 \operatorname{crit}v_i=\kappa_i,\qquad v_i(\kappa_i)=\lambda=\kappa_\omega(j).
 \tag{1}
$$

Here the dot denotes application by bounded graphs. The first assertion transports $A_i\cdot A_i=A_{i+1}$. For the critical points use that $I_{i+1}$ fixes $\kappa_i$ and sends $\kappa_{i+1}$ to $\lambda$.

Let $\sigma_m$ enumerate $\omega\setminus\{m\}$ increasingly. The ambient $A_m$ preserves $P$ and sends the sequence of predicates to the one omitting its $m$-th entry:

$$
                        A_m\cdot v_i=v_{\sigma_m(i)} .             \tag{2}
$$

For $i\ge m$ this is the transport of definitions from the tail starting with $A_m$. For $i<m$, cofinally many bounded graphs defining $v_i$ are in $I_{i+1}[V]\subseteq I_m[V]$. Every member of the latter range is fixed by $A_m$, by [Schlutzenberg, Lemma 3.4](https://arxiv.org/pdf/2002.01215#page=7). Thus the whole predicate is preserved. These assertions apply to the joint predicate coding all the graphs, since every index $i<\omega$ is fixed. For example each fixed bounded restriction of the joint image has the asserted graph at every index, by evaluating the single transported predicate on that index.

## Recovery from a tail

For each ordinal $\xi$,

$$
 I_n(\xi)=(v_n\circ v_{n+1}\circ\cdots\circ v_{k-1})(s^*(\xi))
 \quad\text{for all sufficiently large }k.
$$

This follows from (1). The ordinal actions of a tail of roots beginning at $n$, together with $P$, therefore recover $A_n$ on **all ordinals** by the equation $I_{n+1}(A_n(\xi))=I_n(\xi)$.

Let $\nu\ge\lambda$ be a fixed limit of $j$, $X=V_{\nu+1}$, and $\mu=\Theta_j(X)$. Write $w_i=v_i\restriction\mu$ for the ordinal graph. Since $I_i(\mu)=\mu$, we have $w_i=I_{i+1}(A_i\restriction\mu)$, and the same recovery argument works on $\mu$ with the $w_i$ alone as extra predicates.

## The obstruction

Fix $m$. Let $C$ code the finite list of earlier class predicates $v_i$ with $i<m$. The map $A_m$ is elementary between the structures with predicates

$$
                    (V,A_m,C)\longrightarrow(V,A_{m+1},C)
$$

by (2) and finite reflection as in [note 9](09-registered-roots.md). In particular it carries

$$
             H=\operatorname{HOD}_{A_m,C}
               \quad\text{to}\quad K=\operatorname{HOD}_{A_{m+1},C}
                                \subseteq H.
$$

The proof of [note 13](13-ordinal-parameters-and-fibres.md) applies unchanged to these two models. It needs only this elementary transport and inclusion, regularity of the fixed cut in $H$, and boundedness of the possible outputs from a small additional parameter in the target predicate language. In that proof one can partition the countable-cofinality points in $H$ and transport the partition without a choice of canonical codes across the two models.

All the predicates above are definable from $j$. Thus at $\mu$ the needed regularity follows from $H\subseteq\operatorname{HOD}_j$, and the output bound for $Z=X$ follows from the definition of $\mu$. Consequently $A_m\restriction\mu$ is not $\mathrm{OD}_{A_{m+1},C,x}$ for any $x\in X$. In fact there is no eventually dominating map in this definability class.

Every later $v_i$, as well as their whole tail and $P$, is definable from $A_{m+1}$. By recovery we conclude

$$
 w_m\notin\operatorname{OD}_{P,\,\langle v_i:i\ne m\rangle,x}
                                     \qquad(x\in X).              \tag{3}
$$

The other roots here can be supplied as full class predicates.

For an arbitrary set parameter $x$, take $Z=V_{\operatorname{rank}(x)+1}$. Choose an arbitrarily high regular $\delta$ in $V$ fixed by $A_m$ beyond $\Theta(Z)$. For existence use [Goldberg, *Measurable cardinals and choiceless axioms*, Theorem 2.20 and the Reinhardt consequence](https://arxiv.org/pdf/2106.05916#page=10) and take the first regular above a sufficiently high fixed ordinal. Then the same argument at $\delta$ applies, since no partial function from $Z$ into $\delta$ can have unbounded range. Thus the **full ordinal action** of $v_m$ is not definable from $P$, all the other root predicates and $x$. If it were, one could first reconstruct the full ordinal action of $A_m$, then restrict to $\delta$ with an ordinal parameter. This argument does not claim (3) at one fixed $\mu$ with unrestricted set parameters.

## A family of transitive classes

For $A\subseteq\omega$, write

$$
              E_A=\operatorname{HOD}^V_{P,\,\langle w_i:i\in A\rangle}(X),
$$

allowing finitely many arbitrary elements of $X$ as extra parameters. These are ZF inner models, by the same coding as in [note 15](15-common-small-sets-and-coding.md). By (3),

$$
                  w_i\in E_A\ \Longleftrightarrow\ i\in A,\qquad
                  E_A\subseteq E_B\ \Longleftrightarrow\ A\subseteq B .
$$

For the forward membership construction the $w_i$ are sets of ordinal pairs. To extract a subsequence use the real coding its indices, available in $X$. Each $E_A$ lies between $\operatorname{HOD}_P(X)$ and $\operatorname{HOD}_j(X)$, so they have the same hereditarily small sets in the sense of note 15.

The full-class obstruction and these inclusions are different statements. In particular a model generated by bounded ordinal graphs is not asserted to contain every restriction of the corresponding class maps. See [21](21-sparse-models.md) for a second family where inclusion is controlled by almost inclusion.
