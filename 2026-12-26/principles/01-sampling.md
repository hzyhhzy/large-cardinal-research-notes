# A normal sampling principle

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is a proposed axiom in ZF. The model consequences below are conditional. The existence of the proposed object remains open in these notes. We use no selection of a family of witnesses.

## The combinatorial rule

Take a limit height $\theta$ which is uncountable and closed, meaning that no $V_\alpha$, $\alpha<\theta$, maps cofinally to $\theta$. Hence $\theta$ is regular and $V_\theta$ satisfies ZF. Start with $X_0=V_\theta$ and form $X_{i+1}=\mathcal P(X_i)$. Use finitely many steps $d\ge1$, with $Y=X_d$, or use every finite step with $Y=\bigcup_{i<\omega}X_i$ and denote this case by $d=\omega$.

Sample subsets $M\subseteq Y$ by an ultrafilter $U$ on $\mathcal P(Y)$. Say that a condition holds almost always when its event belongs to $U$. The sampling must satisfy the following rules.

1. Every fixed $y\in Y$ is in the sample almost always. If almost every $M$ contains some $y$ satisfying a given relation $R(M,y)$, then there is a **single** $y$ with $y\in M$ and $R(M,y)$ almost always. This concerns arbitrary relations and is stronger in formulation than asking only about regressive functions.
2. Write $M_i=M\cap X_i$ and $\rho_M=\operatorname{otp}(M\cap\theta)$. Almost always $V_\omega\subseteq M$ and $M_0$ has bounded rank in $V_\theta$. For each $\alpha<\theta$, $\rho_M>\alpha$ almost always.
3. Almost always every subset of $M_0\cap V_\xi$ for $\xi\in M\cap\theta$ equals $M_0\cap z$ for some $z\in M_0$. At every available higher level, every subset of $M_i$ equals $M_i\cap z$ for some $z\in M_{i+1}$.
4. Given a colouring $A\subseteq X_0$, require that almost always $x\in A$ iff $c_M(x)\in A$ for each $x\in M_0$, where the purely recursive label is

$$
 c_M(x)=\{c_M(y):y\in M\cap x\}.
$$

Given $\kappa<\alpha<\theta$, require $\operatorname{otp}(M\cap(\alpha+1))\le\kappa$ almost always. For **each** $\xi<\kappa$ separately require $\xi\subseteq M$ almost always. There is no single event asserting $\kappa\subseteq M$. The latter would contradict fineness at $\kappa$ and the gap bound.

The full principle $S_d(\theta)$ requires that for every $A$ some $\kappa<\theta$ works for every $\alpha$ strictly between $\kappa$ and $\theta$, using a possibly different $U$ on each occasion. It suffices to take $\kappa$ an infinite cardinal and $\kappa+1<\theta$. The single-instance version asks only for one successful sample and may take $A=\varnothing$.

The rank bound in rule 3 is relative to the sample. Requiring every subset of all of $M_0$ to be $M_0\cap z$ for a $z\in M_0$ would immediately fail by diagonalization. The corresponding demand at a higher level allows $z$ from the next level.

## Why the rule yields an actual self-map

The second part of rule 1 handles arbitrary witness relations. If a formula with an existential witness fails to find one inside $M$ on a positive event, use the relation selecting an offending tuple there. To avoid assuming closure of $M$ under tuple coding, use the multivalued rule successively on the finitely many coordinates. Each coordinate can be made constant on a large event. A true witness for that fixed tuple is then in $M$ almost always by fineness, a contradiction. Thus for any fixed finite list of relations in the language on $Y$, almost every $M$ is elementary in the corresponding structure. The same argument applies to $M_0$ in $X_0$. For simultaneous satisfaction of countably many formulas one uses countable completeness of $U$. This follows from $V_\omega\subseteq M$ almost always by applying rule 1 to the least failed index. Every use of countably many formulas here has an explicitly given sequence of events.

For such an $M$, $c_M$ is the transitive collapse. Its restriction to $M_0$ has transitive range $N\models\mathrm{ZF}$ of ordinal height $\rho_M$. If $\beta<\rho_M$, all external subsets of $V_\beta^N$ belong to $N$ by rule 3 applied to $\xi=c_M^{-1}(\beta)$. Induction gives $N=V_{\rho_M}$. Repeating the higher-level clause shows that each $M_i$ collapses onto $V_{\rho_M+i}$. Write $e_M$ for the inverse collapse. In particular

$$
 e_M:(V_{\rho_M},\in,A\cap V_{\rho_M})\longrightarrow(V_\theta,\in,A)
$$

is elementary.

For every $x\in V_\theta$ the value $e_M(x)$ exists almost always and lies in $M$. Rule 1 gives a unique almost sure value $j(x)$. This defines a set function on $V_\theta$ by Replacement. For each ordinal $\xi<\theta$ one has $j(\xi)\ge \xi$ because the inverse collapses are increasing on ordinals. Rule 4 gives $j(\xi)=\xi$ for $\xi<\kappa$ and $j(\kappa)>\alpha$.

The following club argument checks the passage from varying $\rho_M$ to the full domain. Given a club $C\subseteq\theta$, the value $e_M(C\cap\rho_M)$ exists in $M_1$. Rule 1 again gives an almost sure value $B$. Each $\xi\in C$ satisfies $j(\xi)\in B$, so $B$ is unbounded in $\theta$. On a single large event $e_M(C\cap\rho_M)=B$, and the higher-level elementarity of $e_M$ then implies $C\cap\rho_M$ is unbounded in $\rho_M$. Hence $\rho_M\in C$ almost always.

For each formula in the language of membership and $A$, the heights where the formula and its subformulas reflect form a set containing a club in $\theta$. This follows by taking the least possible witness-rank bounds for each tuple. Closure of $\theta$ bounds their supremum over tuples in any fixed $V_\gamma$. A club of closure points for this ordinal function suffices. For fixed parameters, intersect the corresponding large event with the finitely many events fixing their images. This proves

$$
 j:(V_\theta,\in,A)\longrightarrow(V_\theta,\in,A)
$$

is elementary. Since $\theta$ is closed, arbitrary predicates on $V_\theta$ satisfy the expanded Separation and Replacement schemes there. In particular one successful sample gives a transitive set model of $\mathrm{ZF}(j)$ with a Reinhardt embedding. Full $S_d$ gives the predicate-preserving super Reinhardt condition for every predicate on $V_\theta$, in the standard second-order sense of total Reinhardtness.

## Additional reflection

For $d=\omega$, a single inverse collapse is elementary between $V_{\rho_M+\omega}$ and $V_{\theta+\omega}$ and sends $\rho_M$ to $\theta$. This requires intersecting just countably many of the displayed level requirements, and is evaluated with the endpoints named. Each assertion $S_n(\theta)$ at fixed finite $n\ge1$ is correctly computed in $V_{\theta+\omega}$. The ultrafilters, their axioms, the relations quantified over and the collapse functions have bounded finite excess rank for each fixed $n$. The corresponding assertion at $\rho_M$ is absolute for the same reason. The finite version $S_n(\theta)$ follows by projection of the sample to $X_n$, including rule 1 by pulling back each regressive relation. Thus if $S_\omega(\theta)$ holds, there are cofinally many $\rho<\theta$ satisfying $S_n(\rho)$ simultaneously for all finite $n$. Indeed these $\rho$ meet each club of $\theta$ by the preceding club argument.

A transitive set model of ZF with a proper class of totally Reinhardt heights follows, using $V_\theta$ itself. This is stronger information than one witness to the consistency of the single-embedding theory. The assertion $S_\omega$ itself quantifies over subsets and ultrafilters at rank above $V_{\theta+\omega}$, so this argument does not assert that the same axiom reflects to a smaller instance.

## A conditional source

Let $J$ map a sufficiently high rank over $\theta$ elementarily into one over $\Theta>\theta$, with $J(\theta)=\Theta$, $\operatorname{crit}(J)=\kappa$, $J(\kappa)>\alpha$, and $J[\theta]\subseteq\theta$. Assume $J(A)\cap V_\theta=A$. For safety take the two ranks to be $\theta+\omega+\omega$ and $\Theta+\omega+\omega$. The seed $M=J[Y]$ in the target yields

$$
 U=\{D\subseteq\mathcal P(Y):M\in J(D)\}.
$$

Both clauses of rule 1 follow from the fact that every member of $M$ has a true preimage. The seed has order type $\theta$ on $\Theta$, bounded there since $J[\theta]\subseteq\theta$. Each subset of an image level is the trace on that level of the image of its pullback. The corresponding statement at level zero uses bounded ranks below a point of $J[\theta]$. The colour and gap requirements now follow directly. This proves a sufficient condition. The existence of these discontinuous embeddings is an additional assumption, and no consistency result from an accepted axiom is claimed here.

For comparison, in the notation of Jeon and Matthews [*Very large set axioms over constructive set theories*, Definitions 4.11 and 4.15](https://arxiv.org/pdf/2204.05831), the lower condition on self-maps has the quantifier order of total Reinhardtness. The model calculation here is classical and does not use their constructive translation.
