# 07. A stationary family governed by two equations

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

*New candidate in ZF, with conditional lower bounds. The argument below does not establish consistency.*

Take a closed height $\Theta$. Given $A\subseteq V_\Theta$, let $E_A$ denote the elementary selfmaps of $(V_\Theta,\in,A)$. Write $i\cdot k=\bigcup_{\alpha<\Theta}i(k\restriction V_\alpha)$. In a family of common critical point $\lambda$, write $i<j$ for $i(\lambda)<j(\lambda)$, allowing different maps at the same jump.

## Rule

For each $A\subseteq V_\Theta$, require $\lambda<\Theta$ and $K\subseteq E_A$ with common critical point $\lambda$ such that $S=\{i(\lambda):i\in K\}$ meets every club of $\Theta$, and

$$
\begin{aligned}
 i<j &\ \Longrightarrow\ (i\circ j)\restriction V_{\lambda+1}=j\restriction V_{\lambda+1},\\
 i<j<k &\ \Longrightarrow\ (j\cdot k)\cdot i=i .
\end{aligned}
\tag{*}
$$

The first identity concerns one level of parameters only. The second uses application, not ordinary composition. It says that the map taking the middle jump to the last one preserves the entire first map as a predicate. No sequence choosing representatives is required.

## The same two equations propagate

Fix any $j\in K$ with $b=j(\lambda)$. Replace $K$ by

$$
 K^j=\{j\cdot k:k\in K,\ j<k\}.
$$

Every member of this new family has critical point $b$. For $c=k(\lambda)>b$ its first jump is $j(c)=c$. Thus its jump set is the whole stationary tail $S\setminus(b+1)$. These maps still preserve $A$, and now they preserve **each** $i<j$ from the original family as a predicate.

They satisfy the same equations at $b$. To check the first, apply $j$ to the original equation on a large enough bounded piece, obtaining the identity on all of $V_{b+1}$. For the second use left distributivity twice:

$$
 ((j\cdot k)\cdot(j\cdot l))\cdot(j\cdot i)
 =j\cdot((k\cdot l)\cdot i)=j\cdot i\qquad(j<i<k<l).
$$

The elementary facts about application here can be checked on arbitrarily large common fixed cuts. For example to test the bounded identity, choose a limit rank fixed by all finitely many maps above the graphs and arguments in use. For full elementarity intersect with reflecting cuts for the finite formulas in use, as in [03](03-joint-lifts.md). Any previously retained predicate remains retained at the next step, by applying the bounded-section identities. This permits successive changes of critical point while accumulating earlier graphs as parameters. There is no claim of an infinite sequence of choices in bare ZF.

The increasing tuples from $S$ are also order indiscernibles for $(V_\Theta,\in,A)$, even with parameters in $V_\lambda$. A map in $K^j$ can send $b$ to a chosen $c>b$ in $S$, fixing all smaller ordinals and all points of $S$ above $c$. Move a finite tuple outward starting with its last coordinate. Two tuples can always be compared to a common higher tuple. As before there is no quantifier over a fixed enumeration of $S$.

## The single seed condition follows

For $j\in K$ put $U_j=\{X\subseteq\lambda:\lambda\in j(X)\}$. The first identity in (*) makes all these measures one $U$, by [05](05-coherent-family.md). Given $i<j$ take any $k>j$. The map $d=j\cdot k$ has critical point $b=j(\lambda)$, and its derived measure at $b$ is $j(U)$, by transport of the bounded definition of $U_k$. It preserves $i$, and $i(b)=b$. Hence $b\in d(F_i\cap b)$, which is exactly

$$
 F_i\cap b\in j(U).
$$

This proves (C) in 05. In particular no separate measure clause appears in (*).

## A model lower bound over 05

For arbitrarily large $H\in S$, the set $S\cap H$ has unboundedly many self-accumulation points in $H$. Indeed $S\cap\operatorname{Lim}(S)$ is stationary, so intersect $S$ with the club of limit points of that set. For such $H=k(\lambda)$ fix $X\subseteq V_\lambda$. Restrict every $i<k$ to $V_H$. These restrictions preserve the predicate $k(X)$, have common critical point $\lambda$, and satisfy (C) for that height. All of this, including the existential assertion about the family, is true inside $V_\Theta$. Pulling it back along $k$ proves 05 at $\lambda$ for the predicate $X$. This holds for every $X\subseteq V_\lambda$.

Consequently $V_\Theta$ models ZF with unboundedly many heights satisfying 05. This is an actual transitive-model implication. The candidate critical points meet every club of $\Theta$, since the input $A$ can include any given club and the cofinal first jumps then force $\lambda$ into it.

There is a simultaneous improvement. Put $S_0=S$, $S_{\alpha+1}=S\cap\operatorname{Lim}(S_\alpha)$ and take intersections at limits. Each $S_\alpha$ for $\alpha<\Theta$ is stationary, since each is the intersection of $S$ with a specified family of fewer than $\Theta$ clubs. One may take the diagonal intersection of this specified club sequence, without any choice of clubs from stationary-set witnesses. At each $H\in S$ in that diagonal intersection, all $S_\alpha\cap H$ for $\alpha<H$ are unbounded in $H$. Pulling back as above gives a **single** family for each $X$ at $\lambda$ with that derivative property simultaneously at every $\alpha<\lambda$, and with the equations (*) themselves. This argument has not shown that the reflected jump sets are stationary in $\lambda$.

## Boundaries

1. Interchanging the two arguments of the second equation is impossible. For $d=j\cdot k$ we have $d\cdot i=i$. If also $i\cdot d=d$, then $i$ fixes the graph of $d$ on $V_{b+1}$, contradicting [the countable obstruction](../../2026-12-25/main/63-countable-test.zh-CN.md) at $b$.
2. Even weakening that extra requirement to the commutation of $i\cdot d$ with $i$ fails by cancellation as in 03. Nevertheless $d$ and $i\cdot d$ have the same critical point and first jump. Uniqueness from just these ordinal data would therefore be fatal.
3. The shared family must not be replaced by the whole monoid generated under composition, by the first-jump argument of 05. The action produces new families with new critical points.
4. The local obstruction [06](06-factorization.md) applies at every appropriate accumulation point. Stationarity in $\Theta$ alone does not make the family of jumps below each such point large for a prescribed normal measure there.
