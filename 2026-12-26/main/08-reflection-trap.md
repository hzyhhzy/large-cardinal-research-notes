# First stationary witnesses cannot reflect to themselves

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is a necessary consequence of I1. Work as in [07](07-locked-truncations.md), including the finite witness classes $E_m$.

For inaccessible cardinals $b<\delta<\lambda$, let $\theta$ range over limit ordinals strictly between $b+\omega$ and $\delta$. For a witness $r\in E_m$ with critical point $b$ and $r(b)>\delta$ record

$$
 t_{r,\theta}=\{(Y,z):Y\subseteq V_b,\ z\in V_\theta,\ (\delta,z)\in r(Y)\}.
$$

Use ordinary pairing with finite rank overhead. The external marker $\delta$ is part of the sampling rule and is not contained in the small data $t_{r,\theta}$. For fixed $m$ the predicate $Z_m(b,\delta,\theta,t)$ saying such a witness exists with $t_{r,\theta}=t$ is definable over $B$. Code tuples with the marker in the first position and all other data in the second.

Call $t$ total below $\theta$ if for every function $F$ on the pairs $(\xi,y)$ with $0<\xi<b$ and $y\in V_\xi$, with values $F(\xi,y)<\xi$, and every $y\in V_\theta$, there is an $\alpha<\theta$ for which

$$
  (\widehat F,(y,\alpha))\in t .
$$

Here $\widehat F\subseteq V_b$ codes the triples as $(\xi,(y,F(\xi,y)))$. This is equivalent for an actual witness to $r(F)(\delta,y)<\theta$ for all the indicated arguments.

Let $S(b,\delta)$ consist of those $\theta$ for which there is a total $t$ with $Z_m(b,\delta,\theta,t)$ for all $m$. All these sets are external ZFC objects. For a true I1 embedding $r$ of critical point $b$, and any inaccessible $\delta$ strictly between $b+\omega$ and $r(b)$, $S(b,\delta)$ contains a club in $\delta$. Close under the ordinal bounds given by the $r(F)$ at the indicated marker. There are fewer than $\delta$ functions and $|V_\alpha|<\delta$ for each $\alpha<\delta$, so closure iterations are bounded. Such $\delta$ exist since critical points have normal measures and their first images are measurable as well.

## First occurrence

Take $b$ least such that some $S(b,\delta)$ is stationary in $\delta$. Fix such a $\delta$ and put $S=S(b,\delta)$. Then

$$
   \theta\in S \quad\Longrightarrow\quad
   \text{some closed unbounded subset of }\theta\text{ misses }S\cap\theta .
$$

Select for all pairs of inaccessibles $a<\xi<b$ clubs $D(a,\xi)\subseteq\xi$ disjoint from $S(a,\xi)$. The table of triples $(\xi,(a,z))$ with $z\in D(a,\xi)$ is a subset of $V_b$. Likewise the table for $S$ below $b$, and the separate tables for $Z_m$ with markers $<b$, are subsets of $V_b$.

Fix $\theta\in S$ with common total data $t$, and choose a witness $r_0$ for $Z_0$ with these data. Let $D'$ and $S'$ be the images of the club and stationarity tables under $r_0$. By elementarity on $V_\lambda$, $D'(b,\delta)$ is club in $\delta$ disjoint from $S'(b,\delta)$. Totality shows $D'(b,\delta)\cap\theta$ is club in $\theta$. Use the function sending $(\xi,(a,\alpha))$ to the next member of $D(a,\xi)$ strictly above $\alpha$ where appropriate, and zero on other arguments.

For each $m$, the image of the $Z_m$ table at marker $\delta$ agrees with the actual predicate on all remaining arguments in $V_\theta$. For each individual $m$ choose a witness for $t$ of sufficiently high complexity to transport the definition of the table. The recorded bits give the same answers for $r_0$. It follows that $S'(b,\delta)\cap\theta=S\cap\theta$. Indeed for a test at $\theta'<\theta$ all candidate $t'$ have rank below $\theta$ because $\theta$ is limit. Totality at $\theta'$ is absolute and the image of the countable list is computed term by term. The required club is therefore $D'(b,\delta)\cap\theta$.

## Limitations

An inaccessible or even weakly compact $\delta$ does not by itself fill the gap. Reflection of $S$ to some ordinal below $\delta$ need not be reflection to a point of $S$. The argument does show that $S$ cannot belong to a normal measure on $\delta$. If $U$ were such a measure, its ultrapower would see $S$ stationary at $\delta$ since every club there in the ultrapower is a club in the universe. By normality this would give a member of $S$ reflecting $S$.

In contrast the genuine witness gives a club. At any genuine start with such an interval of inaccessibles and a measurable $\delta$ in that interval, the first stationary starting point must already be strictly smaller. This does not show that the first stationary point is itself genuine.
