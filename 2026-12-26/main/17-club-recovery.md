# Recovering an internal I0 witness from a low code and a club predicate

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is a transfer lemma. Its proof uses neither the canonical-model manuscript nor any assumption that the ambient surjection ordinal of the I0 base is regular. We work in an outer ZFC universe $V$ and may also read $V$ as an inaccessible-height ZFC rank. All inner models in this note have its full ordinal height.

## Hypotheses and conclusion

Let $X=V_{\lambda+1}$ where $\lambda$ is a limit of inaccessibles of cofinality $\omega$. Assume an I0 embedding

$$
 J:M=L(X)\longrightarrow M,\qquad
 J(\lambda)=\lambda,\qquad \kappa=\operatorname{crit}(J)<\lambda.
$$

As usual $\lambda=\sup_n J^n(\kappa)$. We use the standard class convention in which the restrictions to sets are available externally. Let $W$ be an inner model of ZF satisfying the following conditions.

1. $W$ is closed under external countable sequences of its elements.
2. For some inaccessible $\delta<\kappa$, $W$ has $\delta$-cover and $\delta$-approximation in $V$. A small set on the inside is one surjected onto by some $V_\xi^W$ with $\xi<\delta$, with the empty set also counted as small. On the outside this means size less than $\delta$.
3. For each ordinal $\rho$, the restriction to $W$ of the external club filter on $[\rho]^{\le\omega}$ belongs to $W$. In fact we will use it for just one ordinal, and no ultrafilter property is needed.

Then $W$ has an **internal I0 witness at $\lambda$**, with critical point $\kappa$. This means a definable elementary map of its $L(V_{\lambda+1}^W)$ with a set parameter.

## 1. Why the low universe is preserved

Here is the uniqueness argument in the form we need. For an inaccessible $\tau>\delta$ let $R_0,R_1$ be transitive ZF models of height $\tau$ in $V_\tau$, meaning subclasses of that rank, and suppose both have the two properties there. Suppose their intersections with the external $H(\delta^+)$ agree. Then they are equal.

Induct on rank. Suppose $Z=(R_0)_\alpha=(R_1)_\alpha$ and $A\subseteq Z$ belongs to $R_0$. Test it against an arbitrary internally small sample of $R_1$, intersected with $Z$. Its external size is less than $\delta$. In $V_\tau$ enlarge it to a subset $C$ of $Z$ of size at most $\delta$, elementary in $(Z,\in)$ and belonging to both models. For this, build an increasing chain of length $\delta$, alternately covering by an internally small set in each model, intersecting with $Z$, and closing under a fixed list of Skolem witnesses for $(Z,\in)$ between cover steps. At limits of length less than $\delta$ take unions before continuing. Regularity and external choice suffice. Skip the empty $Z$ case. The union is elementary. For either model its intersection with any internally small set has stabilized already at some cover step on that model's side, because the test set has external size less than $\delta$. Thus $C$ belongs to each model by approximation.

The restriction of membership to $C$ is extensional by elementarity. Its transitive collapse is the same in both models. The image of $A\cap C$ under this collapse lies in $R_0\cap H(\delta^+)$ and hence in $R_1$. Pulling back by the collapse as computed in $R_1$ gives $A\cap C\in R_1$. This answers the original test. Approximation now gives $A\in R_1$. Interchanging the models completes the induction.

For any such $\tau$, the rank $W_\tau=V_\tau^W$ has these two properties in $V_\tau$. A cover can be trimmed to the rank of the material covered, restricting its witnessing surjection. Likewise a small test against a set of bounded rank may always be trimmed to a fixed sufficiently large rank below $\tau$. The trimmed test and its smallness witness belong to $W_\tau$. Replacement in $W_\tau$ follows by external inaccessibility and Replacement in $W$ applied to the satisfaction relation of the rank.

Use this for $\tau=\kappa_n=J^n(\kappa)$. The assertions on $W_\tau$ are checked in $V_\lambda$, with the low parameter $p=W\cap H(\delta^+)$. Here $p\in V_\kappa$ and $J(p)=p$. Elementarity on $V_\lambda$ and the uniqueness just proved give

$$
                  J(W_{\kappa_n})=W_{\kappa_{n+1}}.
$$

The union formula for the action on $X$ gives $J(W_\lambda)=W_\lambda$. Put

$$
 B=V_{\lambda+1}^W
   =\{b\subseteq W_\lambda:\ (\forall \xi<\lambda)\ b\cap V_\xi\in W_\lambda\}.
$$

The equality uses countable closure and an external sequence cofinal in $\lambda$. The right side is computed in $M$, which contains every subset of $V_\lambda$, and is fixed by $J$. Thus $B\in M$ and $J(B)=B$.

The graph $i=J|W_\lambda$ is in $W$. To see this, apply approximation. For a small test project the test onto the first coordinates in $W_\lambda$ and choose in $W$ a partial surjection from some $W_\xi$, $\xi<\delta$, onto that projection. Its range has bounded rank in $\lambda$ if the test is so bounded, but not necessarily otherwise. We therefore first argue on $W_\gamma$ for each $\gamma<\lambda$.

Trim the projection to $W_\gamma$ and denote the resulting partial surjection by $f$. It belongs to $W_\lambda$, so $J(f)\in W_\lambda$, and its domain is fixed pointwise and as a set. Therefore

$$
       \{(f(u),J(f)(u)):u\in\operatorname{dom}f\}
$$

is the graph on the trimmed projection and belongs to $W$. Intersecting with the test answers the approximation question for $J|W_\gamma$. Now use countable closure to take the union along a cofinal sequence of $\gamma$. This proves $i\in W$, and flat pairing puts its code in $B$. Consequently $J|B$ belongs to $W$ by the union formula.

## 2. Recovering the high part of the graph

Let $P=L(B)$ and $\rho=\Theta_{B^{<\omega}}^P$. Write $\Theta=\Theta_X^M$. Since $B\subseteq X$ and finite tuples can be coded in $X$, $\rho\le\Theta$. Both $P$ and its bounded levels are the same when built in $W$ and in $M$. We have the **external** elementary embedding $j=J|P:P\to P$ by relativization inside $M$ using $J(B)=B$. In particular $J(\rho)=\rho$.

A good $\gamma<\rho$ has $L_\gamma(B)$ generated by definitions using $B$ and finitely many of its elements. By [Schlutzenberg, Proposition 3.1](https://arxiv.org/pdf/2006.01077#page=8) there are cofinally many such $\gamma$, and $\mathcal P^P(B)\subseteq L_\rho(B)$. Given a good $\gamma$ and another ordinal $\gamma'$, there is at most one elementary map

$$
                L_\gamma(B)\longrightarrow L_{\gamma'}(B)
$$

preserving the named base and acting on its members by $i^+$. For $\gamma'=J(\gamma)$ this map belongs to $W$: use satisfaction for the two set structures and evaluate the same definitions at the transported tuples.

Put $H=L_\rho(B)$. If $\operatorname{cf}^{V}\rho=\omega$, choose externally a cofinal sequence of good $\gamma_n$ in $\rho$. By countable closure the sequence of pairs $(\gamma_n,J(\gamma_n))$ belongs to $W$. Taking the union of the maps just described gives $j|H\in W$. More generally, any bounded restriction to one of the good levels belongs to $P$ itself. Thus if $\operatorname{cf}^{V}\rho\ge\delta$, every internally small test of the graph is answered in $W$ by one such restriction. Approximation already suffices in this case.

Here is the argument using the club predicate. It applies whenever $\operatorname{cf}^{V}\rho>\omega$, including the remaining case. Take externally club-many countable $s\subseteq\rho$ with no maximum, closed under the ordinal function $J|\rho$. Put $\zeta=\sup s<\rho$. Then $J(\zeta)=\zeta$. Indeed an increasing cofinal $\omega$-sequence in $\zeta$ drawn from $s$ belongs to $M$: in $M$ there is a surjection $X\to\zeta$, and an external countable choice of preimages is coded by a single member of $X$. Thus $J$ is continuous at $\zeta$, and $J[s]\subseteq s$ suffices. We do not need $s\in P$. The least good $\gamma>\zeta$ is also fixed, by its definition in $P$.

For any countable $s$ in $W$, form a tentative function $q_s$ as follows. If $\sup s<\rho$, calculate $\gamma$ by that same definition and try the satisfaction construction with target height $\gamma$ itself. Use the empty function if undefined or inconsistent. If $\sup s=\rho$, again use the empty function. For every $u\in H$, club-many external $s$ have $u$ in the domain and $q_s(u)=j(u)$ by the preceding paragraph. It follows that

$$
 j|H=\{(u,v)\in H^2:\{s\in[\rho]^{\le\omega}:q_s(u)=v\}
                      \text{ contains an external club}\}.
$$

In this expression the inner test includes $u\in\operatorname{dom}(q_s)$. Countable closure identifies the sample spaces, and the assumed club trace decides the displayed tests in $W$. Two disjoint sets cannot both contain a club. This proves $j|H\in W$ in the remaining case too.

## 3. From a bounded graph to a class embedding

Write $T=V_{\lambda+2}^P=\mathcal P(B)\cap P$. Here $T\subseteq H$ and $k=j|T$ belongs to $W$. The graph $i$ is an element of $B$ (ordinary ordered pairs have rank below $\lambda$), so $(P,\lambda,j)$ is a relevant triple in the sense of [Schlutzenberg, Definition 2.5](https://arxiv.org/pdf/2006.01077#page=7). The derived measure

$$
              \mu=\{A\in T: i\in k(A)\}
$$

belongs to $W$.

By [Schlutzenberg, Proposition 3.5](https://arxiv.org/pdf/2006.01077#page=10), externally the ultrapower of $P$ by $\mu$, using only functions in $P$, is extensional, well founded, and collapses to $P$. Its ultrapower map agrees with $j$ through $H$. These facts transfer to $W$ without requiring a choice principle in $W$. The functions of $P$, equality and membership modulo $\mu$, and the equivalence classes coded by representatives of least rank are the same. Predecessors of a class represented by $f$ can be represented using values in the transitive closure of $\operatorname{ran}f\cup\{\varnothing\}$ by replacing off a measure-one set. Hence the collapse is computed by the same set-sized well-founded recursions in $W$. The collapsed target is the same $P$, and elementarity holds formula by formula since both the map and $P$ agree. This is the required definable I0 witness.

This does **not** assert a self-embedding of $V_{\lambda+2}^W$. Only $V_{\lambda+2}^P$ has been mapped. The club predicate enters only if $\omega<\operatorname{cf}^{V}\rho<\delta$. In Section 2 the club argument is independent of approximation given the named base and its action. Any internal proper filter on this sample space containing the traces of the relevant external clubs would also suffice.
