# First-move bounds in the trace game

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

The [bounded game](../rank-into-rank/02-bounded-tail-game.md) is a useful new test. Here are consequences of the calculation and the remaining obstruction, with no claim of a contradiction.

## The first cutoff

Use $C,\beta_\theta$ and the minimal $\kappa$ of the bounded game. On an accessible node $s_j$ starting at $\kappa$, for $1\le p\le j+1$ we have

$$
 \beta_{\kappa_p}(\kappa)=\beta_{\kappa_1}(\kappa)<\kappa^+.
$$

In fact $Q_i=r^i\cdot r$, $1\le i\le j$, sends the bounded data at $\kappa_i$ to those at $\kappa_{i+1}$ by transport of the two consecutive ordinary powers. It fixes $\kappa$ and all the ordinals below $\kappa^+$. The same argument works for any local cut statistic below $\kappa^+$ computed uniformly from the cut data and $\kappa$.

For the first response it is enough to consider opening images $\rho=\kappa_1$ with a legal continuation at least through $s_2$. Indeed, in the notation of §6 of the bounded game, only when $e_2$ is played is the bound on the first raw reply $\eta_0$ needed. An initial code for which there is no such continuation may simply output $0$. On a legal continuation one has $\eta_0\le\beta_{\kappa_3}(\kappa)=\beta_\rho(\kappa)$.

Let $D$ be the set of these images. If $D$ were empty, or if the values $\beta_\rho(\kappa)$ on $D$ were bounded below $\kappa^+$, the clipping construction of the bounded game would contradict minimality of $\kappa$. Hence the values are cofinal in $\kappa^+$. With $\zeta=\sup D$, it follows that

$$
 \kappa<\zeta<\lambda,\qquad \operatorname{cf}(\zeta)=\kappa^+.
$$

Indeed the $\beta$ values are nondecreasing with the cut, since a winning II-strategy restricts to a smaller cut. There is no last image. A nondecreasing cofinal function on a set cofinal in $\zeta$ into regular $\kappa^+$ forces this cofinality, whereas $\lambda$ has cofinality $\omega$. Every legal finite node from $\kappa$ ends below $\zeta$. Otherwise transport to its final cut gives a successful uniform initial bound there, contradicting the cofinal range on $D$. In particular, all relevant moves and strategies are bounded in rank below $\lambda$. The apparent shortcut using countable cofinality of $\lambda$ without first having cofinally many successful cuts fails precisely here.

This conclusion applies to the least winning point of the game. It does not identify that point with the critical point of an I1 embedding. In fact it shows they differ, since honest critical images are cofinal along that embedding.

## Adaptive bounds

Permit an initial bound $f(\rho)<b^+$ indexed by the first image $\rho$ of a game starting at $b$. If a bounded strategy below $\kappa$ is transported to $\rho$ and then to $\kappa_2$, the bound to control for the first answer lies at the new coordinate $\rho$ of the function after the second transfer. A common bound on a tail or club in $\rho$ for the intermediate function works. Indeed $Q_1$ has critical point $\rho$ and its normal measure contains all clubs, so $Q_1(f)(\rho)$ satisfies the same bound. Equivalently the measure is $r(U_r)$ where $U_r$ is the normal measure derived from $r$ at $b$.

There are two different pressure points:

* If a first image $\rho$ is continued by $e_1$, then the first images of this same starting point below $\rho$ are positive for the normal measure of $Q_1$. This follows because the image of the bounded opening set at $\rho$ contains $\rho$ as witnessed by $e_0$ in the next cut. With $e_2$ available, even those opening images that have a legal second move already below $\rho$ are positive. Apply $Q_2Q_1$ and use $Q_2(\rho)=\rho$.
* A mere first trace $e_0$ need not have any continuation. It still transports the tree restricted to $V_b$ correctly to the tree restricted to $V_\rho$, but the entire endpoint graph $e_0$ has rank at least $\rho+\omega$. Transport of the additional assertion that $\rho$ itself is a permitted first image does not follow from the same argument. This matters if an admission rule for $f$ changes at the very end of a bounded game.

One useful endpoint observation is that any restriction-closed rule allowing at most one regular point of tail-unboundedness, including the endpoint of a bounded cut, forces the lower strategy at the cut $\kappa$ to be tail-bounded there for every smaller start $b$. If not, the transferred function at $\kappa_1$ still fails at $\kappa$, since it agrees on every earlier coordinate and value, and also fails at $\kappa_1$ by transfer. More generally if the order type of all failures up through $\kappa$ is below $\kappa$, it cannot have a last failure at $\kappa$. The remaining issue is to verify the same admissibility rule for the new global upper strategy, which has to add one at potentially many first images.

## A common-measure observation

Call an opening from $b$ to $\rho$ weak if, for every $n$, it has an $E_n$ witness with the same action on $V_{b+1}$. This shorter agreement suffices to transport $C\cap V_b$ correctly, by doing each formula separately and taking the intersection. Suppose $\theta>b$ is inaccessible and a normal measure $U$ on $\theta$ is derived by some $E_n$ map with critical point $\theta$ for each $n$, with the same $U$ for all $n$. If $U$ concentrates on weak opening images from $b$ below $\theta$, then $\theta$ is itself a weak opening from $b$.

To see this, choose the common $V_{b+1}$ actions $u_\rho$ on a measure-one set. For each fixed $n$, a sufficiently elementary $r$ deriving $U$ sends this choice to a family whose value at $\theta$ has an $E_n$ extension. This value is independent of $r$. In the normal ultrapower, the domain at the seed is still $V_{b+1}$, the outputs belong to the ultrapower's $V_{\theta+1}$, and the factor map fixes each of these outputs (it fixes $\theta$ and $V_\theta$ pointwise). Hence the indicated action at $\theta$ is common to every $n$. Equivalently one can check each membership bit of each output directly using $U$.

The same proof does not lift agreement through $V_{b+\omega}$ just from a normal measure. Nor has it proved that the family of all common measures at a cut is transported by a weak trace. A set of such measures has higher rank than the weak action controls.
