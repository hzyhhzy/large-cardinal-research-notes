# Fixed ordinals and moving tests in the Reinhardt argument

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

These are constraints, conditional on [11](../reinhardt/11-preserved-local-colors.md), [31](../reinhardt/31-reindexing-the-colour-by-closed-points.md). No contradiction follows here. This note does not use the interleaved recursion in [38](38-colour-projection.md).

## Convention and a local shift observation

Use the notation $G,\mathcal F,\lambda,\mu,\Gamma,\tau$ of Reinhardt 31. Let $H_z$ be the set of elementary selfmaps of $V_{G(z)}$ fixing $\lambda,\mu,\tau,\mathcal F,z,\Gamma|z$, with critical point below $\lambda$ and its orbit cofinal there. There is no choice of a single map on every $z$ in this definition. Late true shifts and their rivals at $z$ are in $H_z$. For $t,h\in H_z$ one has $t\cdot h\in H_z$ by transport of the bounded graphs in $V_{G(z)}$. The orbit condition is computed on a fixed rank below $\tau$. For a fixed formula $\varphi$ and a rank $V_\xi$, transport by $t$ the statement that the set graph $h|V_\xi$ preserves $\varphi$ on every tuple from its domain (truth evaluated in the ambient rank). This proves the same assertion on $V_{t(\xi)}$ for the transported graph. These ranks are cofinal since the maps fix $z,\mu$ and hence each member of the final $\omega^2$ block. They fix all the required objects after application by $(t\cdot h)t=th$.

Write $t_0=t,\ t_{n+1}=t\cdot t_n$ and $h_0=h,\ h_{n+1}=t\cdot h_n$. Then every ordinal $\eta<\mu$ is fixed by $t_n$ for all sufficiently large $n$, even though $t$ need not be global. Indeed the sequence of restrictions $t_n|V_{\mu+\omega}$ is sent by $t$ to its tail, since $\mu+\omega$ is fixed. If any $\eta$ failed to be eventually fixed, the least such would be fixed by $t$, since removing a finite initial part does not change the test. But $t\eta=\eta$ implies $t_n\eta=\eta$ for all $n$. In using this argument for $h_n$ instead of $t_n$ the final implication would be invalid.

For each test, write $D$ for the subset of $\mu$ passing the test for arbitrarily high $z$ and $K=\mu\setminus D$. Write $C(y)$ for the local version of $D$ below $y$, as in 31. Fix a sufficiently high common closed $x$ of uncountable cofinality, beyond the uniform cutoffs for the tests. Thus $D=C(x)$, and no tag in $K$ can pass at any $z\ge x$. We can do this for any fixed set of parameters at once. Put $\gamma=\Gamma(x)$. The class calculation is in the language with $j$.

## The single-map test

Fix $\rho<\lambda$ and test whether there is an $h\in H_z$ with $\operatorname{crit}(h)>\rho$ and $h(\eta)>\eta$. Use subscript $\rho$ on the resulting sets. A late true shift $A$ at $x$ fixing $\rho,\gamma$ and its original rival $B$ at the first disagreement $c\le\gamma$ fix $K_\rho$ as an object by its local definition. They each fix all its members, by the cutoff. Hence

$$
 K_\rho\subseteq c,\qquad \sigma_\rho=\sup K_\rho<c,\qquad
 \operatorname{otp}(K_\rho)<\operatorname{crit}(A)<\lambda.
$$

For the first assertion use disagreement at every ordinal in $[c,\mu)$, for the second the agreement at the locally defined supremum, and for the last apply $A$ to the increasing enumeration. In particular $\gamma\in D_\rho$. Take the least $z>x$ with such a mover $h$ of $\gamma$. Since $h$ preserves the open colour graph, $h(x)>x$. Local computation gives

$$
                     \gamma\in h(K_\rho).
$$

Indeed otherwise $\gamma\in C_{h(\rho)}(h(x))$ and some witness with $x<z'<h(x)$ passes the original test too. Since $h$ fixes every element of $K_\rho$, this implies $K_\rho$ has no last element. Moreover $h(\sigma_\rho)\ge\gamma>\sigma_\rho$ and $h[\sigma_\rho]\subseteq\sigma_\rho$. Thus

$$
                  \rho<\operatorname{crit}(h)\le
       \operatorname{cf}^V\sigma_\rho\le\operatorname{otp}K_\rho<\lambda .
$$

This comparison applies to **each** mover at this first $z$. Every $t\in H_z$ with $t(\gamma)=\gamma$ has $\operatorname{crit}(t)>\operatorname{crit}(h)$: otherwise $t^n\cdot h$ (repeated application on the left) still moves $\gamma$ and has critical points cofinal in $\lambda$, contradicting the common bound. No uniform bound on critical points at all later $z$ was obtained.

## The paired fixed-point test

Test instead for $t,h\in H_z$ with the same low restriction on $V_\lambda$, the same square, and

$$
                        t(\eta)=\eta<h(\eta).
$$

Swapping the maps is permitted. Now $K$ consists of points whose fixed-point status is the same for both members of any such pair at every sufficiently high $z$. It is bounded in $\mu$: if $\eta\in K$ and $\eta\ge\gamma$, take a sufficiently late true shift at $x$ fixing $\eta$. Its original rival disagrees there, contradicting the common cutoff (which is below $x$). Since both maps also fix $K$ as an object by the local definition, $\sigma=\sup K<c\le\gamma$ for a late original split at $x$. In particular $\gamma\in D$.

Let $z>x$ be least with a pair $t,h$ at $\gamma$. For all $n$ the pair $t_n,h_n$ above passes the same test there. Indeed on bounded restrictions the two squares are carried to equal squares, and the images of the restrictions are cofinal in the ambient rank. Consequently

$$
            \gamma\in h_n(K),\qquad
            t_n(\sigma)<\gamma\le h_n(\sigma).
$$

The first inclusion is the same descent as above. For $\eta\in K$, eventually $t_n(\eta)=\eta$ and therefore $h_n(\eta)=\eta$. This proves $K$ has no maximum. Let $\beta$ be the first ordinal of disagreement of $t,h$. The analogous first disagreements of $t_n,h_n$ are $\beta_n=t^n(\beta)$, computed by transport on $\mu$. They are $\le\sigma$. Agreement at any ordinal implies agreement below it by $\mathcal F$, so every $\eta\in K$ is strictly below some $\beta_n$. It follows that

$$
                         \sigma=\sup_{n<\omega} t^n(\beta).
$$

In particular $t(\sigma)=\sigma$. If $\beta_n$ is eventually constant, it is constant from the beginning by strict monotonicity of $t$. Then $\beta=\sigma$ is regular uncountable by the fixed first-split argument of 11 §4. Otherwise $\operatorname{cf}^V\sigma=\omega$. Neither case has been excluded. In particular one cannot apply the single-map bound on the order type of the fixed set to the paired test.
