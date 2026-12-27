# Cofinalities of the first thin cuts

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This strengthens the restriction in [08](08-reflection-trap.md). Work in its ZFC setting and use its abbreviations. Nothing here settles I1.

## A bound at the original minimum

Let $b$ be the original first stationary start and $\delta$ a witnessing marker. For each $\theta\in S(b,\delta)$ one has

$$
 \operatorname{cf}(\theta)\le 2^b .
$$

Fix the total trace, one witness $r_0$ and the club $D'\cap\theta$ constructed in [08](08-reflection-trap.md), writing $D'$ for the section at $(b,\delta)$. For every allowed function $F$ form a further allowed $F^*$ by

$$
 F^*(\xi,\alpha)=\sup\{F(\xi,z)+1:z\in V_\alpha\}
$$

if $\xi$ is inaccessible and $\alpha<\xi$ is an ordinal, and put zero elsewhere. This is allowed by inaccessibility, and the defining bound remains correct at the marker $\delta$ in the image. By totality $r_0(F^*)(\delta,\alpha)<\theta$ whenever $\alpha<\theta$.

If $\operatorname{cf}(\theta)>2^b$, the supremum of these last values over all $F$ is below $\theta$ for each $\alpha$. Here there are only $2^b$ choices since $F$ is encoded by a subset of $V_b$. Start above $b+\omega$, take a strictly larger member of $D'\cap\theta$ above all the bounds from the current argument and repeat countably many times. The supremum $\eta$ lies in $D'\cap\theta$. The same trace restricted to parameters in $V_\eta$ witnesses membership of $\eta$ in $S$. Indeed each input belongs to some earlier rank and its output is strictly below the next chosen height. All the witnesses to $Z_m$ restrict. This contradicts disjointness.

## A stronger totality condition

Say that the total trace is *uniformly bounded* if for every $\alpha<\theta$ the ordinals read as function values on inputs in $V_\alpha$, taken over **all** $F$ at once, are bounded strictly below $\theta$. This is a bounded property of the trace and the local parameters, interpreted with the same tuple convention. Denote the set with the strengthened requirement by $S^u(b,\delta)$. The genuine start still gives a club by simultaneous closure, since $\delta$ is inaccessible and exceeds $b$.

Take the first stationary start again using $S^u$. The proof of [08](08-reflection-trap.md) goes through unchanged since the extra condition on a trace at $\eta<\theta$ can be checked below $\theta$. Now every $\theta\in S^u$ has

$$
                       \operatorname{cf}(\theta)=\omega .
$$

Indeed the preceding countable construction needs no cardinal bound on the number of functions. At the limit $\eta$, the restricted trace is still uniformly bounded since every $\alpha<\eta$ lies below a step of the construction with its bound strictly below a subsequent step.

The last argument also works with $S^u$ restricted throughout to cofinalities at least a fixed infinite regular $\nu$ that is fixed by the maps used, for example $\omega_1$. At that new first start all the selected points have cofinality exactly $\nu$. If one had cofinality above $\nu$, perform the construction for $\nu$ many steps instead. At intermediate limits use the supremum as the next argument, and take a strictly larger point at successors. The final supremum has cofinality $\nu$, is still below the chosen point, and has the required restricted trace.

## Why this is not a contradiction

Stationarity on an inaccessible marker does not forbid concentration on cofinality $\omega$, nor on a single regular cofinality below the marker. Changing the cofinality requirement changes the minimality hypothesis. One cannot apply the first-start conclusion for the unrestricted test at the first start for the restricted test without an additional argument.
