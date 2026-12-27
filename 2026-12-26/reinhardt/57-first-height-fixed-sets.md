# 57. The least second height has countable cofinality

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Continue [56](56-every-later-marker.md) §4. Write $z=(c,A)$, use $i$ for the first repeated minimum, and let $\rho<\sigma$ realize the cell at the common marker $R$, with the accuracy condition $C_{i+1}$. The height $\sigma$ is least possible for the second occurrence with the given lower bound on markers. Let $e$ be a realizing map at $\sigma$, and $C=e(c)$. This is a necessary-condition calculation. It does not establish a contradiction.

## 1. Simultaneous closure

Put $H=\{\tau<\sigma:J_\tau\ne\varnothing\}$ using 56 §4. Every $\tau\in H$ satisfies the entire accuracy condition for indices through $i$ even starting at the original $R$:

$$
    W_j^\tau(T)=D_j\qquad(j\le i,\ R\le T<\tau).
    \tag{1}
$$

Indeed choose $S\in J_\tau$. For $T\ge S$ this is the condition at $\tau$. For $R\le T<S$ use
$D_j=W_j^\tau(S)\le W_j^\tau(T)\le W_j^\sigma(T)=D_j$
componentwise. The same conclusion holds at every limit point $\tau<\sigma$ of $H$, since any $T<\tau$ is below a member of $H$ below $\tau$.

If such a height is fixed by $e$, then $e|V_\tau$ is elementary and gives a realization with cell $z$ passing $C_{i+1}$ **at $R$**. Thus no height of $H$ or its derived set strictly between $\rho$ and $\sigma$ is fixed by $e$.

In particular $\operatorname{cf}\sigma=\omega$. Starting at $\rho$, take successively the least element of $H$ strictly above $e$ of the preceding ordinal. The set $H$ is cofinal by 56. A supremum strictly below $\sigma$ is a limit of $H$ fixed by $e$, by countable continuity in $V_\sigma$. The sequence is definable by ordinary recursion and uses no choice. This also proves directly that this particular sequence has supremum $\sigma$.

## 2. A higher critical point fixes the first height

For each limit $\theta\in[\rho,\sigma]$ the history $L^\theta(R)$ agrees with $D$ through $i$. Indeed at the single marker $R$ all counts through $i$ are sandwiched between the counts at $\rho$ and $\sigma$, and induction computes the internal history. One need not assume accuracy for markers in $[\rho,\theta)$.

When $\rho<\theta\le\sigma$, any elementary selfmap of $V_\theta$ fixing the common constants, $R,c,A$, also fixes $\rho$. In that rank recover $i$ as the first index at which the minimum pair equals $(c,\operatorname{ht}A)$. Recover the earlier history through $i$ from $L^\theta(R)$. With this history there is just one lower height realizing $z$ and passing $C_{i+1}$ at $R$, by minimality of $\sigma$.

Consequently $q=e\cdot e$ fixes $\rho$. Bounded application gives elementarity and fixes the common constants and $R$. Its critical point is $C$, so $c,A$ are fixed too. The argument uses $A\in V_C$. It also gives $q(H)=H$ in the sense of preservation of the defining predicate over $V_\sigma$ with the fixed parameters. Since $H$ is cofinal it need not be an element of that rank.

## 3. If the earlier height is moved

Suppose $e(\rho)>\rho$. Let $F$ be the nonempty set of all maps at $\rho$ realizing this cell and passing $C_{i+1}$ there at $R$. The set and its auxiliary witnesses fit inside $V_\sigma$. Every member of $e(F)$ is an elementary selfmap of $V_{e(\rho)}$ fixing the common constants and $R$, with critical point $C$. By §2 **every** such member fixes $\rho$. This applies also to members outside the pointwise image of $F$.

Set

$$
                    b=\min\{\alpha:e(\alpha)\ge\rho\}.
$$

Then $R<b\le\rho$ and $e(b)>\rho$, since if $e(b)=\rho$, application would give

$$
                  \rho=q(\rho)=q(e(b))=e(e(b))=e(\rho)>\rho .
$$

For $\alpha<b$, $q(e(\alpha))<\rho$, whence $e(\alpha)<b$. Similarly for $f\in F$, $e(f)(e(\alpha))<\rho$, giving $f(\alpha)<b$. Thus all these maps send $b$ pointwise into $b$, without a claim about their values at $b$.

There is a uniform, $c$-complete ultrafilter on $b$ given by

$$
             U=\{B\subseteq b:\rho\in e(B)\}.
$$

Here uniform means that all final segments belong to it, and completeness is for supplied sequences indexed by ordinals less than $c$. The verification uses $e(\alpha)<\rho<e(b)$ for $\alpha<b$ and that the indexing ordinal is fixed. In particular $\operatorname{cf} b\ge c>\omega$. The set

$$
            Z=\{\alpha<b:\forall f\in F\ f(\alpha)=\alpha\}
$$

belongs to $U$, since all of $e(F)$ fixes $\rho$. It is cofinal and closed under suprema of increasing $\omega$-sequences below $b$. Alternating least larger members of $Z$ with $e$-images as in §1 gives cofinally many common fixed points of $e$ and **all** of $F$ below $b$.

At each sufficiently large such limit point $\delta$ the restrictions of the maps to $V_\delta$ give local realizations of the same cell with marker $R$. The unresolved condition is (1) through $i$ at this smaller height. No inference from the fixation of $\rho$ by the higher-critical-point maps gives that condition directly: $e(i)$ can lie beyond the range of the available accurate history. Also $b=\rho$ has not been excluded.
