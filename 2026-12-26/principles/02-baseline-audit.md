# What the first level supplies

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Reference for the hierarchy of names: [Bagaria, Koellner and Woodin, *Large cardinals beyond choice*](https://par.nsf.gov/servlets/purl/10149501). These consequences concern [normal sampling](01-sampling.md). They do not establish its consistency.

## A stationary set of rank Berkeley cardinals

Assume $S_1(\theta)$. Let $C\subseteq\theta$ be club. Apply the colouring condition with $A=C$. Let $\kappa$ be the common critical point, and for this paragraph let $j$ be any one of the resulting self-embeddings preserving $C$. For each $\xi<\kappa$, the least $C$-member strictly above $\xi$ is fixed by every such $j$. Its value must be below $\kappa$, since otherwise another allowed $j$ can move $\kappa$ above that value. Thus $\kappa\in C$. The ordinal

$$
 \delta=\sup_{n<\omega}j^n(\kappa)
$$

is also in $C$ by continuity and closure. It is a cardinal because $\kappa$ is an initial ordinal and so are its iterates. The usual proof for $\kappa$ uses a surjection from some smaller ordinal onto $\kappa$ if it is not initial, which could not be carried by $j$ to a surjection onto $j(\kappa)$.

In $V_\theta$ this $\delta$ is rank Berkeley. Let $\alpha<\delta\le\beta<\theta$ be arbitrary. Choose a fixed $\gamma<\theta$ high enough above $\beta$ with padding for restrictions, by taking the supremum of a sequence obtained by repeatedly applying $j$ and increasing by $\omega$. Define $q=j\restriction V_\gamma$ and $q_n=j^n(q)$. Every $q_n$ is an elementary self-map of $V_\gamma$ with critical point $j^n(\kappa)$. Every ordinal below $\gamma$ is eventually fixed by $q_n$. Otherwise the least ordinal moved infinitely often is fixed by $j$ because $j$ sends the sequence to its tail. It is thus fixed by $q$, and then by every $q_n$, a contradiction. For a sufficiently large $n$, $q_n$ fixes $\beta$ and has critical point above $\alpha$. Restrict to $V_\beta$. In case $\beta=\delta$, the critical point is still strictly below $\beta$.

We have proved

$$
 \{\delta<\theta : V_\theta\models\text{“$\delta$ is rank Berkeley”}\}
 \quad\text{is stationary in }\theta.
$$

Also for each $A\subseteq V_\theta$ we have the separate class expansion by $A$ and the maps in the first note. There is no common selected sequence of maps indexed by all requested upper bounds. Such a sequence would require an additional choice principle.

## A stronger reflection than the one-step self-map

Let $A\subseteq V_\theta$ and use its own sample. For almost every $M$, the endpoint $\rho=\rho_M$ and the map $e_M$ give

$$
 (V_{\rho+1},\in,\rho,A\cap V_\rho)
 \prec_{e_M}
 (V_{\theta+1},\in,\theta,A).
$$

The last two symbols are named elements. Indeed $A\in M_1$ by fineness, and its collapse is $A\cap V_\rho$ by the colouring rule. The truth comparison holds at all finite types together for $S_\omega$.

The ordinals $\rho$ in this assertion meet every club in $\theta$. In particular the existence of $S_1(\theta)$ implies reflection of the complete second-order theory with any one predicate on $V_\theta$ to stationarily many smaller rank segments. Total Reinhardtness itself can be expressed over $V_{\theta+1}$ with endpoint named. A putative class function is coded by pairs in $V_\theta$. First-order truth for $V_\theta$ with a predicate is coded by a subset of $V_\theta$, and closure is expressible by the absence of particular cofinal functions. Consequently $S_1(\theta)$ already yields stationarily many smaller totally Reinhardt heights.

## Checks against immediate obstructions

* Asking $\kappa\subseteq M$ on a single large event in the gap rule makes the rule contradictory. Fineness at $\kappa$ would give order type at least $\kappa+1$ in the prescribed short interval. The displayed rule asks for each strictly shorter initial segment separately.
* A single common gap parameter for every colouring is impossible. Choose the singleton colouring $\{\kappa\}$ or any ordinal prescribing a larger fixed point. The critical point must be allowed to depend on the colouring.
* Allowing arbitrary relations in the normality rule does not make their collapse equal to themselves. The colouring property is separately requested for one colour parameter. A single ultrafilter preserving all colourings would fix each singleton and yield the identity.
* The ordinary Berkeley requirement quantifies over all transitive sets with one fixed lower ceiling for critical points. Here one obtains all rank segments by the shift argument. It does not fix arbitrary subsets of any one such segment.
