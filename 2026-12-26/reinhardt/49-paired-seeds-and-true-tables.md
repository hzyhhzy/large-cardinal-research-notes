# 49. Paired seeds and tests for genuine tables

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use [47](47-filtered-histories-and-multiplicity.md) with a new run of the recursion as specified here. We can test whether a low parameter really codes a restriction of a table. We have not shown that the restriction covers the full range.

## 1. The critical orbit

In [45 §§1–3](45-ambient-row-at-the-escape.md) with weak parameters as in [46](46-weak-forks-and-colours.md), require for every true map $h$

$$
              \sup_{n<\omega}h^n(\operatorname{crit}h)=\lambda .
$$

Genuine late shifts qualify. The condition concerns just the graph below $\lambda$ and passes to restrictions, images of graphs and bounded application by a true map. In the last case the graph below $\lambda$ is the image of the old one. All endpoint arguments are unchanged. Each true map moves every ordinal between its critical point, inclusive, and $\lambda$, exclusive.

Fix a recurrent $y$ of 47. Write $c=m(x)$ and $C=e(c)$ for each sufficiently high upper witness $e$ at $(x,y)$. Use

$$
 t_x(u)=\operatorname{otp}E(u,x),\qquad F_x(u)=\operatorname{Decode}(t_x(u))
                    \qquad(u<x).
$$

Here decoding allows bounded rank structures with the predicate and fixed tuple $p$, as well as ordinal parameters. Denote the class of objects so definable by $D$. This is ordinal definability allowing the predicate and tuple, by reflection.

For any $Q\in D$ and $\gamma<\lambda$ there are arbitrarily high witnesses with

$$
                 e(F_x)(x)=Q,\qquad C>\gamma .                  \tag{1}
$$

Indeed the column index $\beta=e(t_x)(x)$ can be prescribed arbitrarily large. Include $\gamma$ in the unused coordinates of the ordinal code. The map $t=e(d)$, for $d$ restricted to $G(x)$, fixes $x$ by the endpoint calculation. Also $d(t_x)=t_x$, so $t$ fixes $\beta$. Its code is available since $t_x$ takes values below $b(x)$, hence $\beta<e(b(x))$. Thus $t$ fixes $\gamma$. Its critical point is $e(c)=C$, yielding (1) by the orbit requirement.

## 2. Paired measures

Put $Y_v=v\times V_\lambda$, $Y=Y_x$. For a sufficiently high witness and **any** $a\in V_C$, let

$$
                    U_{e,a}=\{Z\subseteq Y:(x,a)\in e(Z)\}.
$$

Use the following convention to obtain $\mathcal W=\mathcal W_x$ as part of a uniform local rule.

* Use any $E(v,z)$ witness for some $z<\mu$, and an $a$ of rank strictly below the upper image of the critical point of this witness, obtaining a measure on $Y_v$.
* Require the measure to contain $M_h=\{(w,r)\in Y_v:h(w)=w,\ h(r)=r\}$ for every true $h$ at $G(v)$ fixing $v$. Use an empty family if this calculation fails.
* If needed, require well-foundedness at the fixed bounded tests of §4.

Every sufficiently high witness at $(x,y)$ supplies all its $U_{e,a}$ to $\mathcal W$. Indeed $e(h)$ fixes $x$ by the endpoint argument, and fixes $a$ since its critical point $e(\operatorname{crit}h)$ is at least $C$. Thus $M_h\in U_{e,a}$.

The family $\mathcal W$ is correctly computed in every sufficiently high upper rank using its earlier witnesses. For each member take the least witnessing height and bound the set of these heights. Extra tests on $G(x)$ and its true maps are absolute at this point. For $u<x$ the earlier families are correctly computed in the lower rank by [47 (1)](47-filtered-histories-and-multiplicity.md) and the margins of the recursion. Hence the sequence of $\mathcal W_u$'s is transported by the upper witness to a sequence taking value $\mathcal W$ at $x$.

Every sufficiently late shift $A_m$ fixes the family and every member. Indeed $A_m(U)\in\mathcal W$ contains $M_{A_m}$. On this set $A_m(Z)$ agrees with $Z$ for every $Z\subseteq Y$. Thus $U\subseteq A_m(U)$, giving equality. This does not require $a$ or the low part of $e$ to be fixed by this shift.

## 3. Label reading and the table test

For $Z\subseteq Y$, put $L_Z=\{U\in\mathcal W:Z\in U\}$. List the distinct labels $L_Z$ for $Z\in D\cap\mathcal P(Y)$ by least definition codes of representatives, taking $P_\xi$ as representative of label $\xi<\eta$. Every label is fixed by the late shift of §2, and the whole list is fixed. As in [48](48-small-ordinal-traces.md),

$$
                           \eta<\kappa_m<\lambda .
$$

Let $Q$ include the inverse enumeration on these labels, and $\eta$ as an ordinal. Use (1) to choose a sufficiently high witness with $C>\eta+\omega$ and $e(F_x)(x)=Q$. Further $D$-objects can be included by taking projections of the decoded tuple.

For each $\xi<\eta$, define

$$
   h_\xi(v)=\{U\in\mathcal W_v:P_\xi\cap Y_v\in U\},
          \qquad g_\xi(v)=F_x(v)_0(h_\xi(v))
$$

with a default in case of failure. These are in $D$. We have

$$
                  e(h_\xi)(x)=L_{P_\xi},\qquad e(g_\xi)(x)=\xi .
                       \tag{2}
$$

Indeed the label at the seed tests $e(P_\xi)\cap Y$, which agrees with $P_\xi$ on $M_d$ since $d,e$ agree on every ordinal below $x$ and on $V_\lambda$. Every member of $\mathcal W$ contains $M_d$.

Now set

$$
                H_e(a)=\{\xi<\eta:(x,a)\in e(P_\xi)\}\qquad(a\in V_C).
$$

Equality $H_e(a)=H_e(a')$ implies agreement of $U_{e,a},U_{e,a'}$ on **every** $D$-test by the representative choice. In particular for each $\xi<\eta$ use the test $Z_\xi\subseteq Y$ given by

$$
 (v,t)\in Z_\xi\quad\Longleftrightarrow\quad
 \begin{cases}
 t\text{ is a function with domain some }V_\rho
                  \text{ whose values are sets of ordinals},\\
 \forall b\in\operatorname{dom} t\
       [\ g_\xi(v)\in t(b)\ \longleftrightarrow\ (v,b)\in P_\xi\ ].
 \end{cases}
$$

The two lines are simultaneous requirements. A supplementary test requires all values of $t$ to be subsets of $F_x(v)_1$, read as $\eta$ in (1). These are $D$-tests.

Consequently

$$
 \boxed{\quad a=H_e|V_\rho,\ H_e(a')=H_e(a)
       \quad\Longrightarrow\quad
             a'=H_e|V_{\rho'}\text{ for some }\rho'<C .\quad}       \tag{3}
$$

Here $a,a'\in V_C$. Each comparison uses (2) for its own $\xi$, and the universal quantifier over the domain of the table is an ordinary set quantifier. We take the conjunction over $\xi<\eta$ externally. There is no inference that $e$ takes the entire sequence of low functions to one having the required values at the original indices.

## 4. Bounds and the remaining gap

For optional use in §2 one can preselect the height constant above the rank of a uniform test for well-foundedness of filters on all $Y_v$, $v<\mu$. As in [rank 37 §1](../rank-forks/37-local-wellfoundedness-test.md), take the least failing ordinal power for each ill-founded filter and bound the set of such failures, then include generous rank margins and the bound in $p$. This uses only $\lambda,\mu$ in the specification of the base sets. All sufficiently high $U_{e,a}$ pass since $f\mapsto e(f)(x,a)$ preserves strict comparisons in every indicated ordinal power.

The entire range of $H_e$ is obtained at some bounded stage $V_\rho$, $\rho<C$. For each value take the first rank realizing it. A cofinal partial map $\mathcal P(\eta)\to C$ is impossible. The set $V_{\eta+2}$ is fixed pointwise by $t=e(d)$, so the range of the image of such a map is still contained in $C<t(C)$, contradicting cofinality. The map and its image fit below $G^\tau(y)$. It follows that a short true table has the same $H_e$-value as a table through a stage covering every value. Formula (3) makes the shorter table genuine. It does not yet prove that the shorter table covers every value. The parameter $\operatorname{ran}H_e$ depends on the chosen map and has not been made available by (1).
