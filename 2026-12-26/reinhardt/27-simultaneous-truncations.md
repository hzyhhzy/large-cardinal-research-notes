# 27. A common height for all finite truncations

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

The one-rank reduction in the main series uses all lower tags rather than a single tag of length $\nu$ in [26](26-low-tag-profiles.md). By using the club filter in that reduction one can get every lower tag at a **single** smaller height, with uncountable cofinality. The gap at the whole tag persists.

## Parameters

Use [25](25-stationary-copies-of-the-endpoint.md), adding one fixed regular uncountable $\rho<\lambda$ and requiring all maps in the tests and fork to have critical point above $\rho$. For example use $\rho=\operatorname{crit}j$, which is regular by the cofinal-map argument for a critical point. Every sufficiently late $A_m$ fixes $\rho$ and has larger critical point. Add this parameter before constructing the colour and require fixation of $\rho$ explicitly. The proof of 25 goes through since critical points above $\rho$ remain above it under all transports.

Choose $\nu=\tau+\omega^2$ for a sufficiently large infinite cardinal $\tau>\mu+\omega$ so that the club filter has the completeness used in 25 on every larger regular cardinal. Put $\nu_n=\tau+\omega\cdot(n+1)$. They are definable from $\nu,n$, since $\tau$ is the largest initial ordinal below $\nu$. Thus each map fixing $\nu$ in this argument also fixes all $\nu_n$.

As in 25 take the minimal fork $d(\kappa)=\kappa<e(\kappa)=L$ with $\gamma=\Gamma(\kappa)$. We have

$$
                           \gamma<d(\gamma)=e(\gamma)<\mu .
$$

Both $\kappa$ and $L$ are regular. Let $f_n=d\restriction V_{\nu_n}$.

## Simultaneous club incidence

For $y=\kappa,L$, let $C_n(y)$ be the set of tags $f$ for which there is a club $D\subseteq y$ such that at every $z\in D$ of cofinality $\rho$ above $\nu$ there is some $h\in\mathcal H_z$ with $h\restriction V_{\nu_n}=f$. Then

$$
                   f_n\in C_n(\kappa)=C_n(L).                     \tag{1}
$$

For membership, use the club of closure points of $d$ on $\kappa$. At a closure point $z$ of cofinality $\rho<\operatorname{crit}d$, continuity gives $d(z)=z$, so restriction of $d$ works. For equality, $C_n(\kappa)\in V_\nu$. Its definition in $V_{G(\kappa)}$ uses the fixed data, $\kappa$ and $\Gamma\restriction\kappa$. Consequently $d(C_n(\kappa))=C_n(\kappa)$ and $e(C_n(\kappa))=C_n(L)$. The left sides are equal.

For each $n$, the set of points $z<L$ where the stated implication holds with $f=f_n$ contains a club. The intersection of these sets contains a club by the completeness above. This step uses closure of the club filter, avoiding a choice of a sequence of witnessing clubs. Take any $z$ of cofinality $\rho$ in such a club with $z>\kappa$. These points are stationary, by forming continuous increasing sequences of length $\rho$ in any given club via least next members. Then

$$
     (\forall n<\omega)(\exists h\in\mathcal H_z)\quad
                            h\restriction V_{\nu_n}= f_n.          \tag{2}
$$

For every such $h$ we have $\kappa<h(\kappa)<z$. Equality at $\kappa$ would force $h(\gamma)=\gamma$, contrary to $h(\gamma)=d(\gamma)$. The strictly larger image satisfies

$$
                            \Gamma(h(\kappa))=d(\gamma).          \tag{3}
$$

Let $b_n(z)$ be the least $h(\kappa)$ in (2). These ordinals are nondecreasing with $n$, all have the same colour in (3), and

$$
             \kappa<\sup_n(b_n(z)+1)<z<L                           \tag{4}
$$

by the choice of cofinality. No selection of maps is involved. The restriction $h\restriction V_{G(\kappa)}$ is elementary into $V_{G(h(\kappa))}$ and carries the named parameters and colour prefix as prescribed. Thus one gets a family of smaller targets with uniform bound below its common height.

## What a terminal lower map must do

For a fixed $n$ define $\mathcal T_n$ to consist of the ordinals $y>\kappa$ such that some elementary map $r:V_{G(\kappa)}\to V_{G(y)}$ fixes the constant parameters, sends $\kappa$ to $y$ and $\Gamma\restriction\kappa$ to $\Gamma\restriction y$, and agrees on $V_{\nu_n}$ with **some** $t\in\mathcal H_\kappa$ moving $\gamma$. These sets of possible targets can be restricted to $y\le L$. By (2) each is nonempty. Let $y$ be least and use witnesses $r,t$.

For every $b\in\mathcal H_\kappa$,

$$
                              (t\cdot b)(\gamma)=\gamma .         \tag{5}
$$

Indeed $q=t\cdot b\in\mathcal H_\kappa$ and $p=r\cdot b\in\mathcal H_y$, by bounded transport. The argument with formula truth sets in 25 applies to the latter map too, since the image of $G(\kappa)$ in the sense of the supremum of images of smaller ranks is $G(y)$. This cofinality follows from the final explicit interval of order type $\omega^2$ and $r(\kappa)=y$. We have $q\restriction V_{\nu_n}=p\restriction V_{\nu_n}$ by the bounded restriction argument. If $q(\gamma)>\gamma$, then $p(\gamma)>\gamma$, and hence $\kappa<p(\kappa)<y$ by preservation of $\Gamma\restriction y$. Restricting $p$ to $V_{G(\kappa)}$ now produces a smaller target for the same $n$ with lower map $q$, a contradiction.

In particular a change of the lower map by application can eliminate its movement of $\gamma$. If one instead minimizes a common bound for all $n$, decreasing each individual image need not decrease that common bound. And (2) does not give a single $h$ for all $n$. Such a map here would contradict the original minimality of $L$.
