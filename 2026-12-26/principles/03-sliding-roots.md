# Simultaneous agreement and square roots

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This note audits the strength and the risks of [normal sampling](01-sampling.md). All positive conclusions are conditional on the stated instance. No consistency result is asserted.

## A single sample map has an exact local root

Fix one instance $U$ of depth at least one. Write $e=e_M$, $\rho=\rho_M$, $M_0=M\cap V_\theta$ and use the self-embedding $j$ from the first note, with critical point $\kappa$. All assertions about the sample below hold almost always.

First, $M\cap\theta\subseteq\rho$. Were there offending ordinals on a positive event, normality would fix one such ordinal $\xi$ on a large event, contradicting $\rho>\xi$ almost always. Thus $M\cap\theta$ is cofinal in $\rho$, by its order type. By elementarity for ranks, $M_0\subseteq V_\rho$.

Second, $e(x)=j(x)$ simultaneously for all $x\in M_0$. An offending argument could again be held constant on a large event. The inclusion from the preceding paragraph ensures that $e(x)$ is defined. For each fixed $x$ the equality holds almost always by the definition of $j$.

The set $M\cap\kappa$ is an ordinal $\beta<\kappa$. Indeed, every one of its members is fixed by $e$ using simultaneous agreement. If the least missing ordinal $\mu$ were below a member of $M\cap\kappa$, the next member $\nu$ above $\mu$ would have $e(\mu)=\nu$ since $e$ increasingly enumerates $M\cap\theta$. This contradicts $e(\nu)=\nu$. The case $M\cap\kappa=\kappa$ violates the gap bound since $\kappa\in M$ by fineness. Consequently

$$
 \operatorname{crit}(e)=\beta,\qquad e(\beta)=\kappa.
$$

In particular the sample induces the ordinary normal measure $U_j$ on $\kappa$ via $M\mapsto\beta$. For each fixed $B\subseteq\kappa$ one has $\beta\in B$ iff $\kappa\in e(B)$, and $e(B)=j(B)$ almost always. Thus $U_j=\{B\subseteq\kappa:\kappa\in j(B)\}$.

By the club argument of the first note and countable completeness, $V_\rho\prec V_\theta$. This uses the explicit sequence of clubs obtained from the formulas. The same proof with $j$ as a predicate gives $j[V_\rho]\subseteq V_\rho$ and elementarity of the expanded structures. Thus

$$
 p=e\restriction V_\rho:V_\rho\longrightarrow V_\rho
$$

is elementary, with range $M_0$. Fineness gives $j\in M_1$ since its graph is a subset of $V_\theta$. Put $q=c_M(j)$, so that $e(q)=j$. The statement that $q$ is a function on $V_\rho$ follows by elementarity. For all $x\in V_\rho$ we have

$$
 p(q(x))=j(p(x))=p(p(x)).
$$

The final equality uses $p(x)\in M_0$. By injectivity $q=p$. This proves

$$
 e(p)=j.
$$

It follows also that

$$
 p\cdot p=\bigcup_{\xi<\rho}p(p\restriction V_\xi)=j\restriction V_\rho.
$$

Indeed the bounded restrictions belong to $V_\rho$ since $p$ maps $V_\xi$ into $V_{p(\xi)}$. Their images are $j\restriction V_{p(\xi)}$ and $p[\rho]$ is cofinal in $\rho$.

More generally, for any fixed $B\subseteq V_\theta$,

$$
 e(B\cap V_\rho)=j^+(B):=\bigcup_{\xi<\theta}j(B\cap V_\xi)
$$

almost always. The left side lies in $M_1$ and so is almost surely constant. For each fixed $\xi<\theta$ its restriction to $V_{j(\xi)}$ is almost surely $j(B\cap V_\xi)$, which determines the constant set. In particular $e(j\restriction V_\rho)=j^+(j)$ and the two relations $e(p)=j$ and $e(j\restriction V_\rho)=j^+(j)$ are compatible.

## Consequences at fixed heights

Let $\eta<\theta$ be a fixed limit height of $j$ above $\kappa$. Almost always $\eta<\rho$ and $p(\eta)=j(\eta)=\eta$. The restriction $p\restriction V_\eta$ is a true elementary square root of $j\restriction V_\eta$, with critical point $\beta$. Every fixed $j$-fixed parameter of rank below $\eta$ is preserved by this root almost always. For every fixed sequence of fewer than $\kappa$ such parameters all are preserved simultaneously. In fact $U$ is $\kappa$-complete. For each $\lambda<\kappa$ the event $\lambda\subseteq M$ is large, and the least failed index in a $\lambda$-list of large events would be made constant by normality.

The same proof gives simultaneous preservation of any fixed sequence of fewer than $\kappa$ fixed heights. For each given list the possible $\beta$ form a member of $U_j$. No single event requiring the preservation of every fixed ordinal has been used.

In particular a single instance is incompatible with its self-embedding being of least possible nonzero critical point among elementary self-embeddings of a prescribed fixed $V_\eta$ as above. There is no reason for a least critical point of a successful sample to be least among all embeddings of such a segment.

## Boundary for reflecting an entire branch

Full $S_1(\theta)$ implies a tree property for trees coded in $V_\theta$ by predicates whose bounded initial levels have bounded rank. Otherwise absence of a cofinal branch would reflect with the predicate to a smaller $\rho$, also chosen closed under all level bounds and their rank coding. A node of level $\rho$ in the original tree supplies the missing branch through the reflected tree, which is coded by a subset of $V_\rho$.

This does not yet prove the existence of $p:V_\theta\to V_\theta$ with $p\cdot p=j$ and $\operatorname{crit}(p)<\kappa$. If one uses the tree of graphs intersected with $V_\xi$ at height $\xi$, a branch may miss some required value by sending it beyond all bounds. Taking the full restrictions to $V_\xi$ instead requires a bound on the ranks of the possible images. Pointwise $p(\xi)\le j(\xi)$ fails already at $\xi=\beta$. Simultaneous agreement only gives control on members of the particular sample, and almost sure agreement at each fixed argument does not give a sample agreeing everywhere.

At finite depth $d$ the witness itself has rank above $V_{\theta+d}$. At depth $\omega$ each finite projection is visible in $V_{\theta+\omega}$ and a root obtained as above inherits those finitely projected instances at its smaller height. This alone gives no infinite sequence of critical points. For an unbounded-depth descent one must explain how the full requirement transfers at each step.
