# The bounded tail-call game

> Working draft · [Series index](README.md) · [Results and scope](../README.md)
>
> **Incomplete argument.** The first bound is missing. See [the remaining obstruction](03-variable-labels.md) and [the audit](../main/05-game-obstruction.md).

**Candidate contradiction under independent audit.** This draft supersedes the first game. All arguments are in ZFC.

## 1. Traces

Fix $\lambda$ a singular strong limit of cofinality $\omega$ that is the supremum of the critical sequence of an I1 embedding $j:V_{\lambda+1}\to V_{\lambda+1}$. Put $B=V_{\lambda+1}$. The code for a map on $B$ is its restriction $r$ to $V_\lambda$. Its action on $x\in B$ is

$$
 r^+(x)=\bigcup_{\eta<\lambda}r(x\cap V_\eta).
$$

Fix a list of all first-order formulas of set theory, with their arities. For each standard $n$, $E_n(r)$ means that $r:V_\lambda\to V_\lambda$ is an elementary embedding with critical point below $\lambda$ and critical sequence cofinal in $\lambda$, and $r^+$ fixes $\lambda,V_\lambda$ and preserves the first $n$ formulas on all parameters in $B$. This is given by a single formula over $B$ for each fixed $n$. In particular the satisfaction relation for $V_\lambda$ is coded by a subset of $V_\lambda$, and the last condition is a finite conjunction. No uniform definition of truth over $B$ is needed.

For any such $r$ write $\kappa_0=\operatorname{crit}(r)$ and $\kappa_{i+1}=r(\kappa_i)$. These are inaccessible in $V$ as for any I3 embedding. A node $s_m=(e_0,\ldots,e_m)$ belongs to $C_n$ if some $E_n$ witness $r$ gives

$$
 e_i=r|V_{\kappa_i+\omega}\qquad(0\le i\le m).
$$

The nodes are in $V_\lambda$ and $C_n\subset V_\lambda$ is definable over $B$ for each $n$. Set $C=\bigcap_{n<\omega}C_n$. The sets $C_n$ and $C$ are trees, with the empty node omitted. Membership in $C$ requires only separate witnesses agreeing on the prescribed trace. Write $C_\theta^*=C\cap V_\theta$ for inaccessible $\theta<\lambda$. For a node of $C$, membership in $C_\theta^*$ is equivalent to $\kappa_{m+1}<\theta$.

**Transport.** For $s_j\in C$ starting at $\kappa$ let $r$ be any witness to its membership in $C_0$. For $1\le p\le j+1$ put $t_p=r^p$ using ordinary composition. Then

$$
 t_p(C_\kappa^*)=C_{\kappa_p}^*.
$$

Indeed, for each fixed $n$ one can use a witness $r'$ for $s_j$ sufficiently high in the list that $(r')^+$ preserves the assertion $z=C_n\cap V_\theta$ for all $z,\theta$ in question. The chosen $r'$ and $r$ have the same $p$th power on $V_{\kappa+\omega}$ because the input at the last application belongs to $V_{\kappa_{p-1}+\omega}$. Thus

$$
 t_p(C_n\cap V_\kappa)=C_n\cap V_{\kappa_p}.
$$

The countable sequence of these sets belongs to $V_\lambda$, and $t_p$ is elementary on $V_\lambda$ and fixes each natural number. Intersecting gives the claim.

## 2. Comparisons

The application $a\cdot b$ is the natural lift $a^+(b)$ on embedding codes. For a single $r$ use $Q_i=r^i\cdot r$. We use

$$
 Q_i\circ r^i=r^{i+1},\qquad \operatorname{crit}(Q_i)=\kappa_i,\qquad Q_i(\kappa_i)=\kappa_{i+1}.
$$

Indeed evaluation is transported by applying $r^i$ to sufficiently large fragments of $r$. The restriction to $\kappa_i^+$ is precisely $r^i(r|\kappa_0^+)$. This depends only on $e_{i+1}$, since $r|\kappa_0^+$ has rank less than $\kappa_2$ and all inputs in the $i$ applications have rank less than $\kappa_{i+1}$, with the zero-application case read from $e_1$ directly.

For the actual I1 witness these are the usual iteration maps. The direct limit of the sequence

$$
 V_\lambda\xrightarrow{Q_0}V_\lambda\xrightarrow{Q_1}V_\lambda\xrightarrow{Q_2}\cdots
$$

is well-founded. See [Andretta and Dimonte, §3](https://arxiv.org/pdf/1712.03877). Equivalently one can use that the I1 witness induces an I2 embedding and this finite iteration is its restriction.

## 3. A bounded interpreter

For a parameter $e$ and code $g$ in $V_\lambda$, interpret a terminal tag $(0,\xi)$ as the constant ordinal $\xi$. A forwarding tag $(1,L,\Sigma,s_m)$ with ordinal cap $L$ has the single instruction

$$
 \operatorname{Eval}(g,e)=\min\bigl(\operatorname{Eval}(h,e)+1,\ L\bigr),
 \qquad h=e^{m+2}(\Sigma)(s_m).
$$

The expression first applies the partial function $e$ to the set $\Sigma$ successively $m+2$ times, and then evaluates the resulting function at $s_m$. The notation $s_m$ is a nonempty finite tuple of length $m+1$. Malformed cases including an undefined next code are terminal with value 0. Sums here and below are ordinal sums.

For completeness, take the set of codes reached from $g$ by following these instructions, including $g$. Each next code is a value of a set function obtained from $e$, so all codes reached lie in a common bounded rank. Assign the terminal bound $\xi$ to a terminal tag and the cap $L$ to a forwarding tag. On the product of the closed ordinal intervals from 0 to the respective bounds, the simultaneous right sides give a monotone map. Take the greatest fixed point. It exists because the coordinatewise supremum of all assignments below their own image is below its image, and that image is itself such an assignment. Define $\operatorname{Eval}$ by its initial coordinate. Restricting to the orbit starting with $h$ gives the greatest fixed point of that orbit. The orbits either coincide or the omitted first coordinate can be filled uniquely from the remaining coordinates. Thus the displayed identity holds with this canonical evaluation even on a loop.

For any inaccessible $\theta<\lambda$, evaluation on $g,e\in V_\theta$ is absolute between $V_\theta$, $V_\lambda$ and $V$. All required collection and power sets are bounded there. In particular evaluation uses no external strategy or truth oracle.

## 4. Games

Let $\theta$ be either inaccessible below $\lambda$ or $\lambda$. For an inaccessible $b<\theta$ and an ordinal $\alpha<b^+$ play $G_\theta(b,\alpha)$.

* I plays successively longer nodes $s_0,s_1,\ldots$ of $C\cap V_\theta$, starting at $\kappa_0=b$ and appending exactly one trace each turn.
* After $s_m$, II plays an arbitrary code $g_m\in V_{\kappa_{m+1}+\omega\cdot 2}$. This rank bound also contains $s_m$.
* As soon as I plays the next trace $e_{m+1}$ legally, check the preceding answer $\xi_m=\operatorname{Eval}(g_m,e_{m+1})$. It must be less than $\kappa_m^+$, with $\xi_0\le\alpha$ and for $m>0$

$$
 \xi_m<Q_{m-1}(\xi_{m-1}).
$$

The $Q_{m-1}$ needed here is determined by $e_m$.

The first player who violates a rule loses. An inability to make a legal I move loses for I. If all rules are met forever, II wins. This is an open game for I, hence determined by open-game determinacy. Equivalently, iterate from the positions where I has already won, adding I positions with some winning successor and II positions with all successors winning. The complement of the eventual fixed point supports a strategy for II.

Each II winning strategy can be recorded as a function on the legal nonempty I nodes of its game. Following the strategy against any such I node produces all earlier replies legally and the next code, since I's legal moves are independent of those replies. For bounded $\theta$ this function is a subset of $V_\theta$. Being winning in this representation is exactly the local condition that on every legal I node the function supplies a code of the required rank and that all earlier replies check correctly at their next traces. In particular this property, with the tree supplied as a parameter, is computed correctly in $V_\lambda$.

For the actual I1 embedding, I at its critical point wins $G_\lambda(\kappa_0,\alpha)$ for every initial $\alpha$ by playing its traces. Infinite legal play would give an infinite descending sequence in the well-founded direct limit from §2.

## 5. A common initial bound

Choose the least inaccessible $\kappa<\lambda$ such that I wins $G_\lambda(\kappa,\alpha)$ for all $\alpha<\kappa^+$. For inaccessible $b<\theta$, let $\beta_\theta(b)$ be the least $\alpha<b^+$ for which II wins $G_\theta(b,\alpha)$, or $b^+$ if there is none. Increasing $\theta$ can only increase this value. Any II strategy for the larger tree restricts to one for the smaller tree. In particular $\beta_\kappa(b)<b^+$ for each inaccessible $b<\kappa$ by minimality and determinacy.

For each inaccessible $b<\kappa$ take a II winning strategy in $G_\kappa(b,\beta_\kappa(b))$ and combine them in a single function $\Sigma$ on $C_\kappa^*$. The starting point is recovered from a node. As above $\Sigma\subset V_\kappa$ and $\beta_\kappa$ is a set in $V_{\kappa+\omega}$. The property that these are the least successful bounds and that $\Sigma$ supplies all the corresponding replies is first-order in $V_\lambda$ with parameters $\kappa,C_\kappa^*,\Sigma,\beta_\kappa$.

Given any legal $s_j$ starting at $\kappa$, the transport of §1 and elementarity of $t_p$ on $V_\lambda$ therefore give

$$
 t_p(\beta_\kappa)=\beta_{\kappa_p},\qquad
 t_p(\Sigma)\text{ supplies II winning replies at all bounded starting points below }\kappa_p.
$$

In particular $\beta_{\kappa_p}(\kappa)<\kappa^+$, for every such $p$.

All values $\beta_\theta(\kappa)$ strictly below $\kappa^+$, for inaccessible $\kappa<\theta<\lambda$, need a common strict upper bound below $\kappa^+$. For this it suffices that the successful $\theta$ are cofinal in $\lambda$. **If they are not cofinal in $\lambda$, the simple cofinality argument does not apply.** For cofinal successful $\theta$, select countably many cofinal in $\lambda$ and use monotonicity and regularity of $\kappa^+$. The potential gap in the other case requires attention.

## 6. The final response, given the common bound

Assume $\alpha<\kappa^+$ is strictly above all relevant bounds $\beta_{\kappa_p}(\kappa)$. Play against a winning strategy of I in $G_\lambda(\kappa,\alpha)$. After $s_m$ let II play $g_m=(1,L_m,\Sigma,s_m)$, where $L_0=\alpha$ and, for $m>0$, $L_m=Q_{m-1}(\zeta)$ when the previous actual answer was $\zeta+1$. In any other case set $L_m=0$. The cap is below $\kappa_m^+$, so the code is in the allowed rank.

Whenever $e_{m+1}$ is played legally, put $h_m=e_{m+1}^{m+2}(\Sigma)(s_m)$ and $\eta_m=\operatorname{Eval}(h_m,e_{m+1})$. By transport with $p=m+2$, $h_m$ exists and is a code in $V_{\kappa_{m+1}+\omega\cdot 2}$, since $s_m$ is below $\kappa_{m+2}$. At any later stage $j\ge m+1$,

$$
 t_{j+1}(\Sigma)(s_m)=h_m .
$$

Indeed the equality holds for $t_{m+2}$ by trace extension. Each subsequent postcomposition by $Q_i$ fixes $s_m$ and $h_m$ by its critical point.

Hence whenever I plays $e_{m+1}$ legally, all the raw replies $\eta_i$ for $i<m$ are jointly legal, with initial bound $\beta_{\kappa_{m+2}}(\kappa)$. This uses only $s_m$ as an input to the transported strategy for evaluating the preceding replies. The newest raw $\eta_m$ need not be legal. The interpreter gives

$$
 \xi_i=\min(\eta_i+1,L_i).
$$

By induction $\xi_i=\eta_i+1$ for each $i<m$. At the start the strict common bound suffices. Subsequently $\eta_i<Q_{i-1}(\eta_{i-1})=L_i$ suffices. Thus for $m>0$ the previous reply was a successor and

$$
 \xi_m\le L_m=Q_{m-1}(\eta_{m-1})
   < Q_{m-1}(\eta_{m-1}+1)=Q_{m-1}(\xi_{m-1}).
$$

For $m=0$ the initial cap alone suffices. This verifies every response when it comes due, even on a node with no further extension. An infinite play is a win for II. Thus a common bound would contradict the definition of $\kappa$.
