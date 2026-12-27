# 48. Small traces on ordinal-definable tests

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use [47](47-filtered-histories-and-multiplicity.md) and [rank 34 §5](../rank-forks/34-uniform-seed-prediction.md). Here $D$ denotes ordinal definability allowing the predicate $\Gamma$ and fixed tuple $p$, using bounded rank codes. This is a necessary condition on the witnesses.

## The trace bound

Fix a recurrent upper value $y$, and collect in $\mathcal W$ the ultrafilters

$$
                     W_e=\{A\subseteq x:x\in e(A)\}
$$

of witnesses from $E(x,y)$ above a fixed cutoff larger than $G(L)+\omega^2$. Since $e$ fixes $\omega$ these ultrafilters are countably complete. By the endpoint calculation they all contain $\operatorname{Fix}_x(h)$ for each true $h$ at $G(x)$ fixing $x$. In particular for every sufficiently late shift $A_m$,

$$
               A_m(\mathcal W)=\mathcal W,\qquad
                  \forall W\in\mathcal W\quad A_m(W)=W .
$$

The first assertion follows by expanded elementarity and eventual fixation of the parameters. For the second, $A_m(W)$ contains $\operatorname{Fix}_x(A_m)$, and for $B\in W$ the intersection of $A_m(B)$ with this set is contained in $B$.

Enumerate $D\cap\mathcal P(x)$ as $\langle P_i:i<\zeta\rangle$ by least definition codes. For any $B\subseteq x$, put $C_B=\{W\in\mathcal W:B\in W\}$. Define

$$
 J=\{i<\zeta:C_{P_i}\ne C_{P_k}\text{ for all }k<i\},\qquad
 \eta=\operatorname{otp}J .
$$

All sufficiently late $A_m$ fix the enumeration as an object. They fix every subset of $\mathcal W$ since they fix $\mathcal W$ as a set and exhaust it pointwise. Thus $A_m(J)=J$ and every $i\in J$ is fixed by the minimality of $i$ for its trace set. Consequently

$$
                             \eta<\kappa_m<\lambda .
$$

Indeed the enumeration of $J$ is fixed and so are all its entries, giving $\eta\le\kappa_m$. Equality is excluded because $\eta$ is fixed. Equivalently, the map

$$
             W\longmapsto T_W=\{\xi<\eta:P_{J(\xi)}\in W\}
$$

distinguishes any two filters which differ on a $D$-test. Here $J(\xi)$ means the $\xi$-th member of $J$. The same estimate applies to the set of first differences of pairs of such traces, whether or not the traces themselves are in $D$.

## A constraint on predictions by a single trace

Let $F_x(u)$ decode the ordinal $\operatorname{otp}E(u,x)$ as in §2 of 47. For each $\xi<\lambda$ there is a test $B_\xi\in D$ selecting the $u$ where $F_x(u)$ is a set of ordinals containing $\xi$. If $e(F_x)(x)=Q$ is such a set of ordinals, then

$$
                        B_\xi\in W_e\quad\Longleftrightarrow\quad
                                    e(\xi)\in Q.
$$

At $\xi<c=m(x)$ the right-hand side is just $\xi\in Q$. Hence the trace family projects onto every subset of $c$ in $D$ via these tests. In particular $\eta\ge c$, since the $\xi<c$ tests are pairwise separated by singleton targets and $c$ is a cardinal.

The table $u\mapsto\{\xi<\eta:u\in P_{J(\xi)}\}$ gives at the seed a subset of $e(\eta)$ whose inverse image under $e|\eta$ is $T_{W_e}$. The inverse depends on the witness. Having all the $T_W$'s in a fixed $V_\alpha$ for $\alpha<\lambda$ does not supply that inverse.

## A related low coding convention

In a fresh run one can add a low constant to $p$ as follows. Write $P=M_\omega$ as in [14](14-all-iterates-and-inaccessibility.md) and $X=V_{\lambda+1}$. For $s\in X$ with $\mu$ strongly inaccessible in $\mathrm{HOD}_{P,s}$, enumerate $V_\alpha^{\mathrm{HOD}_{P,s}}$ for each $\alpha<\mu$ by least external definition codes. This ordering belongs to that model, so its order type $\theta_{s,\alpha}$ is $<\mu$. Use $F_{\theta_{s,\alpha}}$ on $X$ to index the entries. Package these operations as a single table with arguments $\alpha,s,t$, for $s,t\in X$. Leave nonqualifying arguments undefined.

The table is $\mathrm{OD}_P$, fixed by every genuine shift, and available with any tail predicate for the root calculation. Its rank is low enough to put below $H$. For $s=j|V_\lambda$, [14 (4)](14-all-iterates-and-inaccessibility.md) supplies the whole initial hierarchy $V_\mu^{\mathrm{HOD}_j}$. No assertion of inaccessibility for arbitrary low parameters is needed. Thus any two true maps with the same action on $V_\lambda$ and on $\alpha<\mu$ have the same action on $V_\alpha^{\mathrm{HOD}_j}$, meaning equality of images.

In particular for a weak fork at $x$,

$$
       B\in\mathrm{HOD}_j,\ B\subseteq x
                    \quad\Longrightarrow\quad e(B)\cap x=d(B).
$$

For each $\xi<x$, take equal images of $B\cap\xi$ and use the cofinality of the common pointwise image of $x$ in $x$. The same works for any fixed finite power of $x$. This applies, for example, to tables on $x$ of first-order tests on the earlier $E(u,x)$ columns. When such a table $B$ is fixed by $d$, its transferred version at $y$ has the same restriction to $x$. This calculation makes no assertion for arbitrary subsets of $x$ in the ambient universe.
