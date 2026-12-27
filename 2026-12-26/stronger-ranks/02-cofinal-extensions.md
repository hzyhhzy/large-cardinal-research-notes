# 02. A fixed set of lower maps across arbitrarily large domains

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

*Conditional results over ZF, with the notation and closure conventions of [01](01-common-support.md). The proposal is unverified for consistency.*

## A first-order principle

Write $P(\lambda)$ for the following assertion. The height $\lambda$ is closed. There is a set $T$ of elementary self-embeddings of $V_\lambda$ such that

$$
\begin{split}
 &\forall A\subseteq V_\lambda\quad\exists\kappa<\lambda\quad
 \forall \xi<\lambda\quad\exists t\in T\quad
 \operatorname{crit}(t)=\kappa,\quad t(\kappa)>\xi,\quad t^+A=A,\\
 &\forall\gamma>\lambda\quad\exists p:V_\gamma\prec V_\eta\quad
 \operatorname{crit}(p)=\lambda,\quad p(\lambda)>\gamma,\quad
 \forall t\in T\quad p(t)(\lambda)=\lambda .
\end{split}
$$

Here $\eta$ is existentially quantified and $p:V_\gamma\prec V_\eta$ denotes an elementary map. Discard unused members of $T$ if necessary. The outer map is not asked to fix $T$. The same family works for arbitrarily high outer maps, without a choice function for any of the quantifiers.

## A lower bound in the universe, not just in small rank segments

Clearly $\lambda$ is extendible and totally Reinhardt. Much more follows from the interaction.

**Claim.** For each $A\subseteq V_\lambda$ there are stationarily many $\delta<\lambda$, of cofinality $\omega$, that are rank Berkeley in the ambient universe. Moreover for all $\beta>\lambda$, the embeddings on $V_\beta$ witnessing this can be required to fix $\lambda,A$. The height $\lambda$ itself is rank Berkeley with the same parameter allowance on ranks above it. The rank Berkeley condition here is that for each $\alpha<\delta<\beta$, some elementary selfmap of $V_\beta$ has critical point in $(\alpha,\delta)$, as in [Goldberg, Section 2](https://arxiv.org/pdf/2106.05916#page=3).

Given any club $C\subseteq\lambda$, take a cofinal-jump family for the tagged combination of $A$ and $C$. Its common critical point $\kappa$ belongs to $C$, as in 01. Fix any such $t$. Its critical points under iteration have supremum

$$
 \delta_t=\sup_{n<\omega} t^n(\kappa)<\lambda .
$$

All terms lie in $C$, so $\delta_t\in C$. It is a limit cardinal of cofinality $\omega$, since the critical point and its iterates are cardinals. For any prescribed rank $\beta>\delta_t$, choose an outer $p$ above $\beta+\lambda+\omega$. The elementary $q=p(t)$ acts on $V_{p(\lambda)}$, extends $t$ and fixes $\lambda,A$. This last height is closed. On a fixed cut $V_\Gamma$ above $\beta,\lambda$, the maps

$$
 q^n(q\restriction V_\Gamma)
$$

eventually fix $\beta$ and have critical points $t^n(\kappa)$, by 01. Restricting at $\beta$ proves the claim about $\delta_t$. Choosing $C$ in an arbitrarily high tail of $\lambda$ gives the assertion for $\lambda$.

Another consequence is that $V_\lambda$ has stationarily many closed $\alpha$ satisfying both rank Berkeley in $V_\lambda$ and the strengthened totally Reinhardt condition on $V_{\alpha+\omega}$, by the argument of 01.

## Why an indiscriminate choice of outer maps fails

The following comparison applies even without assuming $P$. Assume there is an extendible $\chi>\lambda$, and an elementary map $p:V_{\lambda+1}\to V_{H+1}$ of critical point $\lambda$ for some $H>\chi$. For such maps write $U_p=\{X\subseteq\lambda:\lambda\in p(X)\}$. Let $\mathcal D$ be the set of measures that occur as $U_p$ for arbitrarily high $H$. A single occurrence above $\chi$ suffices: apply an extendibility embedding of critical point $\chi$ on a sufficiently large rank containing that occurrence. The measure has rank below $\chi$, so it is unchanged while the target height can be made arbitrarily large. In particular $\mathcal D\ne\varnothing$.

**No nontrivial elementary $t:V_\lambda\to V_\lambda$ can have $F_t\in D$ for every $D\in\mathcal D$.** Suppose otherwise and choose the least possible critical point $c$. By Replacement the first target heights above $\chi$ for all $D\in\mathcal D$ have a common bound. Take an occurrence $p$ with $H$ well above this bound. In $V_H$ the family $\mathcal D$ is exactly the collection of measures having such an occurrence with target above $\chi$. This is a statement about a lower bound on the target, not about cofinal occurrence inside $V_H$.

Now $q=p(t)$ fixes $\lambda$ and acts on $V_H$. It sends this definition with parameter $\chi$ to the definition with parameter $q(\chi)\ge\chi$. Hence

$$
 q(\mathcal D)\subseteq\mathcal D.
$$

The least critical point $q(c)$ computed from the smaller test family is at most $c$, contradicting $q(c)=t(c)>c$. Neither individual witnesses for all measures nor a well-order of the measures were chosen.

In fact if $T$ witnesses $P$, restrict $\mathcal D$ to those $D$ supporting every $t\in T$. This subfamily $\mathcal D_T$ is nonempty by $P$ and the same height bound. For $t$ of minimum critical point among maps passing all those tests, a sufficiently high lift $q=p(t)$ via a $D\in\mathcal D_T$ must have $q(\mathcal D_T)\not\subseteq\mathcal D_T$. This conclusion follows from the same critical-point argument. A proposed additional symmetry sending the chosen support family into itself would be inconsistent.

## Further necessary conditions

Suppose $V_\lambda$ has at least one nontrivial elementary selfmap. For each $D\in\mathcal D$, its test $F_t\in D$ has a nontrivial solution by the tail argument of 01, with no predicate needed. Denote the least possible critical point by $c_D$. Fix $D$, take a map $t$ attaining $c_D$ and a sufficiently high $p$ realizing $D$. Again $q=p(t)$ fixes $\lambda$ and $q(\mathcal D)\subseteq\mathcal D$. Thus

$$
 q(D)\in\mathcal D,\qquad c_{q(D)}=q(c_D)>c_D .
$$

The local rank comparison in [63](../../2026-12-25/main/63-countable-test.zh-CN.md) gives $\rho(q(D))>\rho(D)$. Neither the critical point spectrum nor this rank spectrum has a greatest member. The corresponding $\delta_t$ above is again a true rank Berkeley cardinal because $D$ occurs arbitrarily high. These facts delimit the proposal. They do not rule out a proper subfamily of $\mathcal D$ moving out of itself under the lower action.
