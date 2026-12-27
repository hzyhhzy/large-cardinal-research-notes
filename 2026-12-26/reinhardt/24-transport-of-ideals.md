# 24. Sparse maps on ideal models

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Continue [21](21-sparse-models.md)–[23](23-ideals.md). For infinite $A$ with increasing enumeration $a:\omega\to A$, use the ideal

$$
          a_*\mathcal I=\{T\subseteq\omega:
                   T\subseteq^*a[S]\text{ for some }S\in\mathcal I\}.
$$

We will prove

$$
                            J_A\cdot M_{\mathcal I}=M_{a_*\mathcal I}.
                                                                    \tag{1}
$$

Thus $J_A:M_{\mathcal I}\to M_{a_*\mathcal I}$ is elementary. When $a_*\mathcal I=\mathcal I$, it induces a selfmap. Amenability needs separate attention.

## Internal supports

Write $D^A$ for the computation of the support in $(M_A,j^A)$. For all $x\in M_A$,

$$
                             D(x)=^* a[D^A(x)].                    \tag{2}
$$

If $x=J_A(y)$, this holds with equality, by elementarity and (6) of note 22. For a general $x\in M_A$ choose $n$ with $x=J_B(y)$ for $B=A\cup n$. Thus $M_A=M_B$. Write $b$ for the increasing enumeration of $B$ and $C=b^{-1}[A]$, with enumeration $c$. It follows from (7) of note 21 that $j^A$ is the transport of $j^B$ by $J_C^{M_B}$. Indeed, transport by a composite is composition of the transports, by cofinality of the images of ranks.

Since $C$ is cofinite, this is a finite succession of single deletions inside $M_B$. On all sufficiently late indices $i$, the $i$-th finite shift of $j^A$ is the $c(i)$-th finite shift of $j^B$, by repeated application of the transport identity for a single deletion. For these indices $c(i+1)=c(i)+1$. Hence $c[D^A(x)]=^*D^B(x)$. Use the exact identity $D(x)=b[D^B(x)]$ and $a=b\circ c$ to obtain (2).

The transport in (1) is given by the hereditary condition with $D^A$ computed in $M_A$, since $J_A$ fixes $\mathcal I$. For $x\in M_A$ and $z\in\operatorname{tc}(\{x\})$, (2) gives

$$
                   D^A(z)\in\mathcal I\iff D(z)\in a_*\mathcal I.
$$

The right side of (1) is already contained in $M_A$. This proves (1).

## Selfmaps and a sharp obstacle to amenability

For example if $\mathcal I$ is invariant under translation by one modulo finite, all the $A_m$ restrict to elementary selfmaps of $M_{\mathcal I}$. This applies to the ideal of asymptotic density zero. More generally every $J_A$ fixing the ideal in the sense $a_*\mathcal I=\mathcal I$ acts elementarily on that model. Several ideals fixed simultaneously can be treated as additional predicates.

If $\mathcal I$ is proper and $A\ne\omega$, even the bounded graph $G=J_A\restriction V_\lambda$ is absent from $M_{\mathcal I}$. In fact

$$
                             D(G)\supseteq\{m:a(m)>m\}.            \tag{3}
$$

For such $m$ we have

$$
  A_m(G)(\kappa_{m+1})
    =\kappa_{a(m)+1}=A_{m+1}(G)(\kappa_m).
$$

If the graphs agreed, their injectivity would give $\kappa_{m+1}=\kappa_m$. The right side of (3) is cofinite. All ideal models have the same $V_\lambda$, since $V_\lambda\subseteq N$ by pointwise stability at each rank below $\lambda$. Thus (3) is an actual failure of amenability of these restricted maps, including in the cases giving elementary selfmaps.

The underlying restriction works more generally. If $f$ is an injection, then

$$
                       D(f(x))\mathbin{\triangle}D(x)\subseteq D(f)
                          \qquad(x\in\operatorname{dom} f).       \tag{4}
$$

Outside $D(f)$, the adjacent maps give the same injective target function. Hence their evaluations agree exactly when their arguments agree. In particular no injection in a proper ideal model can send $\kappa_m$ to an ordinal whose support omits $m$ at all sufficiently large indices $m$.

Formula (3) does not concern the transported witness $j^A$ of note 21, which is amenable on its own model. The sparse initial map $J_A$ and the target predicate $j^A$ are different maps.
