# 18. The supremum of source heights at smaller critical points

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is a necessary condition. It does not refute ZFR. Allowing different source and target heights is essential in the proof.

For context, [Goldberg, *Measurable cardinals and choiceless axioms*, §2.2](https://arxiv.org/pdf/2106.05916#page=6) uses embeddings with a specified ordinal fixed and a higher ordinal sent past the source height. For a related first possible such ordinal and a calculation of the supremum of the fixed points, see [Marwan Salam Mohammd, *Contributions to the Theory of Large Cardinals Beyond Choice*, Proposition 1.6.5](https://diposit.ub.edu/server/api/core/bitstreams/22b0024a-9b18-4d69-8fda-edca4e80ff5c/content#page=23). His proposition concerns correctness classes for the two heights. The calculation below instead holds the first fixed point above the critical point constant and allows a fixed set parameter. It gives an exact cofinality in these circumstances. No priority claim is intended.

## The maps

Fix $\lambda=\kappa_\omega(j)$, $a<\kappa=\operatorname{crit}j$ and any set $z$ with $j(z)=z$. Put

$$
 b=\max\{\lambda,\operatorname{rank}(z)\}+\omega^2.
$$

Use elementary maps

$$
 C:V_\eta\longrightarrow V_\rho
$$

with limit heights $\rho\ge\eta>b$, fixing $\lambda,z$, with $a<d=\operatorname{crit} C<\lambda$, such that $C(\xi)>\xi$ for all $d\le\xi<\lambda$. Equivalently their critical sequence has supremum $\lambda$. All these conditions are first order on sets with the stated parameters. They are absolute in any limit rank containing both heights with the indicated graphs and sufficient finite rank margin. Satisfaction for a rank of limit height $\rho$ can be coded at rank $\rho+O(1)$ using finite tuples.

Let $c$ be the least critical point for which these maps have arbitrarily high **source** heights. It exists and $c<\kappa$. Indeed $j$ restricted at arbitrarily high fixed limit heights gives the case $\kappa$. At each such height $\theta$, the assertion that there is an eligible selfmap of $V_\theta$ with critical point below $j(\kappa)$ holds. Apply $j$-elementarity with parameters $\theta,\lambda,z,a,\kappa$ to get an eligible map at $\theta$ of critical point below $\kappa$. If every $d<\kappa$ gave only bounded heights, Replacement would give a simultaneous bound. There is no choice of a sequence of maps here.

For $d<c$ define

$$
 h(d)=\sup\bigl(\{b\}\cup
    \{\eta+\omega:\text{some eligible map of critical point }d
                             \text{ has source }V_\eta\}\bigr),
 \qquad \beta=\sup_{d<c} h(d).
$$

Every value is a set ordinal. Recall that $c$ is regular uncountable, as seen from any eligible map of critical point $c$ by the usual short cofinal sequence argument.

## Exact bounds

For every eligible $A:V_\eta\to V_\rho$ of critical point $c$ with $\eta$ sufficiently large,

$$
 \boxed{\quad A(h)(d)=h(d)\ (d<c),\qquad
            \eta\le A(h)(c)<A(\beta),\qquad
            \operatorname{cf}(\beta)=c .\quad}                     \tag{1}
$$

First take a common height $D>\beta+\omega$ above which every limit rank computes all the $h(d)$ correctly at $d<c$. For each pair $(d,\xi)\in c\times(\beta+1)$ admitting a map at source $V_\xi$, take the least possible target ordinal. The supremum of these target ordinals with an extra rank margin suffices. This works without making any choice of embeddings. Both $V_\eta,V_\rho$ compute the old values once $\eta>D$. Since $A(d)=d$ for $d<c$, it follows that $A(h)(d)=A(h(d))=h(d)$. This argument works also for every higher critical point.

For each limit $\theta\in(b,\eta)$, the restriction $A\restriction V_\theta:V_\theta\to V_{A(\theta)}$ is an eligible map of critical point $c$ visible in $V_\rho$. Its elementarity follows by applying $A$ to satisfaction in $V_\theta$. The graph fits below $\rho$ because $A(\theta)<\rho$ and both ordinals are limits. Hence $A(h)(c)$, which in $V_\rho$ bounds all these source heights strictly and is itself a limit ordinal, is at least $\eta$. This remains true when $\eta$ has a final interval of type $\omega$ after a limit ordinal.

At first we have only $A(\beta)\ge A(h)(c)\ge\eta>\beta$. No $h(d)$ can equal $\beta$, since every $h(d)$ is fixed. Therefore $\beta$ is a limit of these smaller values, and $A(h)(c)<A(\beta)$ follows by elementarity. In particular $A[\beta]\subseteq\beta$. If $\operatorname{cf}\beta<c$, continuity at $\beta$ would yield $A(\beta)=\beta$. The range of $h$ gives the reverse cofinality bound $\operatorname{cf}\beta\le c$, proving (1).

The supremum of the fixed ordinals of $A$ is exactly $\beta$, by the fixed values $h(d)$ and the fact that $A(\beta)>\eta$. The same calculation identifies $\beta$ as the least ordinal whose images and source heights can be made simultaneously arbitrarily large among **all** eligible maps. In fact for $\alpha<\beta$ fix $d<c$ with $\alpha<h(d)<\beta$. At all sufficiently high source heights every eligible map has critical point at least $c$ and sends $\alpha$ strictly below this same $h(d)$. If the critical point is greater than $c$, the map fixes $\beta$ by continuity.

In particular there are **no** eligible selfmaps of critical point $c$ at sufficiently high limit heights. This does not contradict the definition of $c$.

## A further closure property

For every $\xi<\beta$ there is no partial surjection from $V_\xi$ onto $\beta$. Otherwise the image of that surjection by a sufficiently high $A$ would give a partial surjection from $V_{A(\xi)}\subseteq V_\beta$ onto $A(\beta)>\eta$, which is impossible for arbitrarily large $\eta$ by Hartogs applied to $\mathcal P(V_\beta)$. This also shows $\beta$ is an initial ordinal. The same argument with prewellorders shows $\Theta(V_\xi)<\beta$. In detail, equality would supply prewellorders of all lengths below $\beta$ on subsets of $V_\xi$. The map taking such a prewellorder to its length would be the forbidden partial surjection from $V_{\xi+\omega}$, and $\xi+\omega<\beta$ follows from (1).

All of $c,h,\beta$ are definable in the pure language from $\lambda,z,a$, hence are fixed by the ambient $j$. Repeating the construction after adjoining $c$ to $z$ strictly raises the minimum critical point, since fixed ordinals below $\lambda$ are below the critical point of every eligible map. Such a repetition through a list of length less than the next critical point leaves open the problem of simultaneously treating moved indices. The maps at the old minimum are different-height maps whose jump past their source is forced by (1).
