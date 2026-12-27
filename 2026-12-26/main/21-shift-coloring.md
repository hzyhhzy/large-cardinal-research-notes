# A closed subadditive coloring that detects the missing shift

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use either setting of [20](20-single-nonreflection.md). Let $D$ be the set of ordinals below $\theta$ of countable cofinality as computed in $M$ in the I0 setting, and in the ambient universe in the rank Berkeley setting. This is a set in $H$. In particular $D$ includes $A$ and all points of countable cofinality in $R$. Write $F$, $f_\alpha$, $c_n$, $e_n$ for the tables, critical sequence and shifts from 20.

**Theorem.** There is a single coloring $h:[\theta]^2\to\omega$ in $R$ with the following properties in each model $T$ of 20.

* For $\alpha<\beta<\gamma$ it satisfies both

$$
 h(\alpha,\gamma)\le\max\{h(\alpha,\beta),h(\beta,\gamma)\},\qquad
 h(\alpha,\beta)\le\max\{h(\alpha,\gamma),h(\beta,\gamma)\}.
$$

* For each $\beta<\theta$ the sets $L_{\beta,n}=\{\alpha<\beta:h(\alpha,\beta)\le n\}$ are closed in $\beta$. For $\delta\in A$, $\delta\le\beta<\theta$ and $n<\omega$, $L_{\beta,n}\cap\delta$ is bounded in $\delta$.
* Colors on every unbounded subset of $\theta$ are unbounded in $\omega$.

In the I0 setting there is a further equivalence for the **same** coloring. Work between $M=L(X)$ and $N=L(X)[J]$ as in [01](01-escape-and-stationarity.md). For every ZF inner model $Q$ with $M\subseteq Q\subseteq N$ and each $n$,

$$
 \exists U\in Q\ (U\text{ unbounded in }\Theta\ \land\ h[[U]^2]\subseteq n+1)
       \quad\Longleftrightarrow\quad e_n|\Theta\in Q .
$$

## 1. Local maps

For $\gamma<\theta$ and $n<\omega$, let $g_{\gamma,n}$ be the increasing enumeration of $\pi_\gamma[a_n^+[X]]$ if this set, using only defined values, has order type $\gamma$. Here $a_n$ is the low code for $e_n$. This partial array belongs to $R$ since it is ordinal data definable from $a$ and ordinals. The low codes themselves need not belong to $R$. If $e_n(\gamma)=\gamma$, then $g_{\gamma,n}=e_n|\gamma$ by the bounded reconstruction in [18](18-no-common-reflection.md) and [19](19-i0-nonreflection.md). We impose no converse.

Call the entry at $(\gamma,n)$ admissible if it exists and $g=g_{\gamma,n}$ satisfies these tests for every $\delta<\gamma$.

1. At $\delta\in D$, $g(\delta)=\sup g[\delta]$.
2. If $g(\delta)=\delta$, then $g_{\delta,n}$ exists and equals $g|\delta$.
3. If $g(\delta)=\delta\in A$, then $g(f_\delta(c_{n+k}))=f_\delta(c_{n+k+1})$ for every $k<\omega$.

These are tests on sets of ordinals in $R$. Every entry with $e_n(\gamma)=\gamma$ passes, by continuity at actual countable cofinalities and the fixed table of 20.

For $\beta<\theta$ permit $p_{\beta,n}=g_{\gamma,n}|\beta$ whenever $\gamma>\beta$ is admissible at $n$ and $g_{\gamma,n}[\beta]\subseteq\beta$. If there is no such $\gamma$ leave $p_{\beta,n}$ undefined.

**Uniqueness.** The definition is unambiguous. At $0$ this is trivial. At a successor $\xi+1$ both increasing candidates must fix $\xi$, and hence agree below $\xi$ by test 2. At $\beta$ of countable cofinality in $R$ both fix $\beta$ by test 1, so test 2 again gives agreement. At $\beta$ of uncountable cofinality in $R$, given two candidates, close simultaneously under both increasing maps for $\omega$ steps starting arbitrarily high in $\beta$, taking an extra successor at each step. The resulting suprema have countable cofinality in $R$, hence lie in $D$, and are common fixed points by test 1. Test 2 gives agreement below each of them.

**Coherence.** Whenever $p_{\beta,n}$ exists and $p_{\beta,n}[\alpha]\subseteq\alpha$ for $\alpha<\beta$, $p_{\alpha,n}=p_{\beta,n}|\alpha$ by using the same witness. For fixed $\alpha<\beta$ this happens for every sufficiently large $n$, by taking $\gamma=\beta+1$ and using eventual fixation of all three ordinals.

## 2. Coloring

Set

$$
 h(\alpha,\beta)=\min\{n:\forall m\ge n\quad
 p_{\beta,m}\text{ exists and }p_{\beta,m}[\alpha]\subseteq\alpha\}.
$$

Existence was just proved. Closedness follows by taking unions of initial segments, and both inequalities follow by coherence. If $\delta\in A$ and $L_{\beta,n}\cap\delta$ were unbounded in $\delta\le\beta$, any witness $g_{\gamma,n}$ for $p_{\beta,n}$ would send $\delta$ into itself and therefore fix it by test 1. But test 3 rules out every closure point strictly between $f_\delta(c_n)$ and $\delta$. This is exactly the orbit argument of 20.

If $U$ is unbounded with colors at most $n$, then $\operatorname{acc}U$ avoids $A$, by taking $\beta\in U$ above any proposed common point. Since $A$ is stationary in each $T$, this is impossible there.

In particular, in $R$ we have a closed subadditive witness to $U(\theta,2,\omega,2)$, hence the indexed partial square of [Lambie-Hanson and Rinot, Definition 4.1 and Theorem 4.3](https://arxiv.org/pdf/2106.10730#page=27). We make this appeal to ZFC combinatorics only in $R$.

## 3. Recovery for I0

In $N$ the ordinal $\Theta$ is regular and $D$ is exactly the set of points below $\Theta$ of countable cofinality, since bounded countable sequences of ordinals below $\Theta$ belong to $M$. See [01](01-escape-and-stationarity.md). All the finite shifts restricted to $\Theta$ are in $N$ by finite iteration, or by the reconstruction below.

Given $U$ as above in $Q$, discard its first point and take in $Q$ the union $v$ of the $p_{\beta,n}$ for the remaining $\beta\in U$. By coherence this is a map $\Theta\to\Theta$. In $N$ close simultaneously under $v$ and $e_n|\Theta$ as in the uniqueness proof. We get unboundedly many $\delta\in D$ closed under both. The true map fixes $\delta$. For $\beta\in U$ above $\delta$ and the witnessing $\gamma>\beta$, $g_{\gamma,n}$ fixes $\delta$ by test 1 and thus has restriction $g_{\delta,n}=e_n|\delta$. This gives $v=e_n|\Theta$.

Conversely suppose $e_n|\Theta\in Q$. Its fixed points are cofinal by countable closure in $N$ and continuity, as $\Theta$ is regular in $N$ and $D$ contains its countable-cofinality points below $\Theta$. The fixed-point set itself belongs to $Q$. By the finite iteration identity

$$
                    e_{m+1}(e_m(\xi))=e_m(e_m(\xi)),
$$

every fixed point at $n$ remains fixed at all $m\ge n$. The identity follows immediately from the union over the fixed hulls in [Schlutzenberg, proof of Theorem 4.2, p. 17](https://arxiv.org/pdf/2006.01077#page=17). It also shows inductively that all later ordinal graphs are in $N$, since the cofinally many corresponding fixed entries $g_{\gamma,m}$ reconstruct each of them there. For two fixed points $\alpha<\beta$ at $n$, take a further fixed point $\gamma>\beta$ at $n$. Its entry for every $m\ge n$ is admissible and witnesses the requirement at $(\alpha,\beta)$. Thus the fixed-point set has colors at most $n$.

The proof uses agreement on bounded countable sequences between $M$ and $N$ and the regularity of $\Theta$ in $N$. It does not assert the same uniqueness in all outer models.
