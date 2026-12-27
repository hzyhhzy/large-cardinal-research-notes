# Initial bounds in the bounded game

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

These are incomplete refinements of [the bounded game](02-bounded-tail-game.md). In that argument all upper responses can be clipped at successors, except for the initial uniform cap. This note separates the known reductions from failed attempts.

## 1. Exact remaining cofinality obstruction

Let $D_b$ be the set of first images $\rho=e_0(b)$ attained by nodes $(e_0)\in C$ starting at $b$. Let $D_b^+$ denote those admitting at least one step of continuation. For a least winning $\kappa$ in §5 of the bounded game we have

$$
 \beta_\rho(\kappa)<\kappa^+\quad(\rho\in D_\kappa).
$$

Indeed the first transfer already suffices for this. Whenever $\rho\in D_\kappa^+$ and $\sigma$ is an actual second image over $\rho$, $\beta_\sigma(\kappa)=\beta_\rho(\kappa)$ by transfer through $r^2=Q_1\circ r$ and the critical point of $Q_1$ being $\rho>\kappa^+$. The contradiction in §6 would follow if $\{\beta_\rho(\kappa):\rho\in D_\kappa^+\}$ were bounded in $\kappa^+$. Here second images can be used because the first value needs strict padding only when another play is possible.

Thus by monotonicity

$$
 \operatorname{cf}(\sup D_\kappa^+)=\operatorname{cf}(\sup D_\kappa)=\kappa^+,
$$

and both suprema coincide and are strictly below $\lambda$. Otherwise the monotone image would either have smaller cofinality, or would be bounded, or $D_\kappa$ would contain an endpoint with an upper bound. Also every extended first image $\rho$ is a limit point of $D_\kappa$. Indeed $Q_1$ transports $C\cap V_\rho$ to $C\cap V_\sigma$, fixes $\kappa$, and the latter tree has first image $\rho$ at $\kappa$. If the former first images at $\kappa$ were bounded strictly below $\rho$ the bound would be fixed.

## 2. Local initial functions

One can let the initial cap be $f(\rho)<b^+$ with $\rho$ the first image, using restricted classes of functions. Existence of the original I1 strategy still suffices, regardless of the class of initial caps. Here is a general test for a class of such functions.

At a bounded game with bound $\theta$, require successful functions to have a bound $\beta<b^+$ on some final segment of $(b,\theta)$ and to satisfy any chosen local qualification on earlier cuts. Let $\beta_\theta(b)$ be the least successful final bound, default $b^+$. At the least globally winning $\kappa$ one needs the lower globally successful functions to restrict to qualified functions at $\theta=\kappa$. If so, the first transfer yields qualified functions at $\rho=\kappa_1$. At the next transfer the function at $\rho$ is sent by $Q_1$ to the function at $\kappa_2$. Since the old final segment starts below $\rho$ and $\beta_\rho(\kappa)<\kappa^+<\rho$, both are fixed. The image bound therefore holds at $\rho$ itself. A sufficient upper cap is

$$
 f(\rho)=\beta_\rho(\kappa)+1
$$

at the relevant images. If this function is globally qualified, the contradiction follows.

One route requires a bound on a final segment below each accessible image in $D_b$. When appropriate $e_1$ exists, the transfer through $r$ knows the status of its endpoint, even using a larger initial rank such as $\kappa+\omega\cdot3$. Reading whether $\theta\in D_b$ requires ranks above $\theta$. At a last point of $D_\kappa$ which only has $e_0$, an actual common $e_1$ need not exist, leaving this verification open.

An alternate route allows failures only at cuts at or after $\sup(\lim D_b)$, and requires the initial function to vanish outside $D_b$. If $D_b$ is cofinal at $\kappa$ then transport makes it cofinal at some higher $\kappa_1$ too. Thus every lower function is bounded on a final segment below $\kappa$. For the upper cap at a cut $\theta$ one would like to pick $\theta<\eta<\rho$ with $\eta\in\lim D_\kappa$ and $\rho\in D_\kappa$. The local bound from the strategy at $\rho$ near $\theta$ then bounds the minimum final bounds at all adjacent smaller cuts by restriction. The remaining case occurs when the only larger limit point is a terminal, isolated limit of a final $\omega$-block.

## 3. Iterated labels and their ceiling

If the initial bound depends on a normal measure $U$ on $b$, a first trace fixes its own $U_r$, and $Q_1$ has normal measure $r(U_r)$ which is also determined by $e_0$. This follows by applying $r$ to the definition of $U_r$ from the low fragment of the embedding for the specified parameters. More generally use labels $z_\eta$ derived from $e_0$, where the table at stage $\eta$ records the ordinal value of

$$
 e_0(A)(b)(z\restriction\eta)
$$

when this is defined and less than $b^+$, for each $A\subseteq V_b$. Each table has at most $2^b$ entries. For a prescribed ordinal length $\tau_b$ less than every inaccessible above $b$, the sequence, all of its initial segments and any given function on these segments fit below the next inaccessible. In comparisons one can read all these data from $r(F)$ for $F\subset V_\kappa$ because the entire low table of all games at $b<\kappa$ fits there.

One might attempt to aggregate a sequence $x$ of output terms of length $\tau_b$ into a starting bound $L(x)<b^+$, and to construct an upper code via a strictly causal transformation $G(x)_\eta=g_\eta(x\restriction\eta)$ with $L(G(x))>L(x)$. This cannot work for unrestricted sequences. Transfinite recursion defines an $x$ with $x=G(x)$. For instance, $\liminf$ along a regular $\tau_b>b^+$ always takes a bounded value but cannot be raised on all late indices by reading earlier values. The corresponding $\limsup$ may equal $b^+$.

Using continuous labels with the requirement that each actual answer be determined on some finite prefix avoids the universal diagonal argument, but still requires a separate proof of totality on all admissible labels. The projected labels that occur in every finite approximation may fail to come from one actual trace in $C$. At present no uniform compactness for these projections is proved.
