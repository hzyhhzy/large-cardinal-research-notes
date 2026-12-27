# 10. One outer measure and a compulsory multiplicity theorem

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

*Candidate and restrictions in ZF. This note treats an attempted strengthening of 07. A significant obstruction survives without assuming any choice. There is no consistency result.*

Fix a closed $\Theta$, $p:V_{\Theta+\omega\cdot2}\to V_{L+\omega\cdot2}$ elementary of critical point $\Theta$ with $p(\Theta)=L$, and put $U=\{X\subseteq\Theta:\Theta\in p(X)\}$. Ask for the rule of [07](07-stationary-equations.md) for every input $A$, with the additional demand

$$
                             S_K\in U.
$$

This uses one and the same $p$ before the input is given.

## 1. Immediate extra strength

Each $i\in K$ has $F_i\in U$ since its fixed set contains a tail of $S_K$. In particular [01](01-common-support.md) applies at $\Theta$. Moreover $M$ of [08](08-direct-limit.md) is now fully elementary in $V_{\Theta+1}$. For any formula and fixed parameters $\vec Y\in M$, the set of cuts $b$ giving the correct truth value in $V_{b+1}$ with parameters $\vec Y\cap V_b$ is in $U$, since its image under $p$ contains $\Theta$. Here $p(Y)\cap V_\Theta=Y$. Intersect with $S_K$ past the supports and use $P_j$.

Also $S_K\cap H$ is stationary in $H$ for $U$-many $H\in S_K$, by the same argument applied to stationarity. For $k(\lambda)=H$ at one such cut, all earlier maps restricted to $V_H$ satisfy the same equations and preserve $k(X)$ for each $X\subseteq V_\lambda$. Pull back by $k$ for each such $X$. This proves 07 at $\lambda$. As in 07, the possible $\lambda$'s meet every club by adding it to the input. Thus $V_\Theta$ models ZF with unboundedly many heights satisfying 07.

## 2. No section on a measure-one set

In fact, suppose only that [01](01-common-support.md) holds at $\Theta$ with this $p$, and that **one** instance of the equations in 07 has $S_K\in U$. It is impossible to select a single member of $K$ at each jump in any $U$-large set of jumps. Even a choice of certain ordinal sequences is impossible.

By [09](09-external-coding.md) encode $K$, including the membership relation for its graphs, by one predicate $C\subseteq V_\Theta$. In $V_L$ we can interpret $p(K)$ by the predicate $p(C)$. In particular quantification over all its members can be expressed by quantification over their codes in $V_L$.

Take $g\in p(K)$ with $g(\lambda)=\Theta$. For any later $h\in p(K)$ the elementary selfmap $e=g\cdot h$ on $V_L$ has critical point $\Theta$ and sends it to $d=h(\lambda)>\Theta$. Derive the countable test for $E=e\restriction V_{\Theta+1}$ from [63](../../2026-12-25/main/63-countable-test.zh-CN.md). Write

$$
 D_\beta^e=\{X\subseteq\Theta:\beta\in e(X)\},
 \quad \beta_0=\Theta,\qquad \beta_{n+1}=\rho_\Theta(D_{\beta_n}^e)
$$

using the local relation rank of 63. All values lie below $d$ and the rank is computed correctly in $V_L$. The sequence $\sigma_g=(\beta_n:n<\omega)$ is independent of the choice of $h$. Indeed the maps from $g$ to different later stages agree after truncation to their smaller endpoint, by the exact triangle of 08, comparing via a common strictly higher index. The countable tests therefore agree by induction. All these sequences lie below the first jump after $\Theta$ in $p(K)$.

Let $\mathcal B$ be the set of those sequences as $g$ varies. Any elementary selfmap $r:V_L\to V_L$ of critical point below $\Theta$ fixing $\Theta$ cannot fix **any** $\sigma_g$. If it did, then $r(\rho_\Theta(D_{\beta_n}^e))=\rho_\Theta(D_{\beta_n}^e)$ for every $n$. Section 3 of 63 forces $r(D_{\beta_n}^e)=D_{\beta_n}^e$ for every $n$. This contradicts Section 5 there.

On the other hand a witness $t$ of 01 for the input $C$ yields just such an $r=p(t)$, elementary on $V_L$, fixing $\Theta$ and preserving $p(C)$ as a predicate. If needed, mark $\lambda$ in the input too. Thus $r$ preserves $\mathcal B$ as a set. Every definition here uses only $\Theta,\lambda$ and the predicate $p(C)$, with all operations on codes or bounded sections. Closedness supplies Separation with that predicate. In particular **no member of $\mathcal B$ is uniquely definable from these data**.

If there were a choice of one map at each jump on a $U$-large set, restrict to the selected family before making the code. Its image has a unique $g$ at $\Theta$, which contradicts this conclusion. The same argument works for a choice of the test sequences at the original jumps, using that selection as an additional predicate in 01. Such a sequence at a jump $b$ takes values below the first jump strictly above $b$, so the whole selected relation on the low jumps is indeed encodable by one subset of $V_\Theta$.

## 3. A width lower bound

In $\mathcal B$ take the lexicographically least prefix of any given finite length $m$ that occurs, and let $\mathcal B_m$ be the nonempty family extending it. This definition is invariant under the maps $r$ above. For some $n\ge m$,

$$
                  \operatorname{otp}\{\sigma(n):\sigma\in\mathcal B_m\}
                         \ \ge\ \Theta .
$$

Otherwise the order types for all $n$ have a common bound $\xi<\Theta$, by regularity. Add the marker $\xi$ to $C$ in 01. Cofinal first jumps force the common critical point above $\xi$. Thus $r$ fixes each ordinal in each projection by the order type of the projection. It would fix every $\sigma\in\mathcal B_m$, impossible.

Pulling back by $p$, for each $m$ there is a fixed $n$ giving width at least $b$ at $U$-almost every jump $b$, on the corresponding lexicographically least prefix of length $m$. The finite prefixes can be specified by taking successive ordinal minima. Their countable union does not belong to $\mathcal B$, since otherwise it would be a definable member.

The conclusion explains why treating a stationary family of maps as a single increasing sequence would discard the only cases still open under this strengthening. Whether these very wide fibers can obey both equations has not been decided.
