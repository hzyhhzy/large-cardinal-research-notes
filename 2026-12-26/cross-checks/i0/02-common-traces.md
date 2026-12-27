# A common thin set at the first I0 limit

> Working draft · [Series index](../README.md) · [Results and scope](../../README.md)

Use [06](../../main/06-stationary-at-the-limit.md) and its restricted-map coding, based on [Schlutzenberg](https://arxiv.org/pdf/2006.01077), in ambient ZFC. Here $I_n(\kappa_n)=\lambda$ since the critical points in the direct system have exactly the ordinals below $\lambda$ as predecessors. Let

$$
C=\{\xi<\nu:\forall n<\omega\ I_n(\xi)=\xi\}.
$$

This set belongs to $M$ and contains $E\cap S^\nu_\omega(M)$ for the club $E$ of simultaneous limit closure points. We do not assume it is a club.

For every $g:[\nu]^\tau\to\lambda$ in $P$ with $\tau<\lambda$ a cardinal, there is $n$ with $g[([C]^\tau)^M]\subseteq\kappa_n$. Use $g=I_n(f)$ at a sufficiently late stage with $\tau<\kappa_n$. Then $f:[\nu]^\tau\to\kappa_n$ in $M$. Every $x\in([C]^\tau)^M$ satisfies $I_n(x)=x$ by transporting an enumeration. Thus $x\in P$ and $g(x)=f(x)$. One bound works for a sequence in $P$ of length $<\lambda$ of such maps of bounded arities below $\lambda$, by a single late representation.

If $a\subseteq\nu$ in $P$ has $P$-cardinality $<\lambda_*$, write $a=I_n(b)$. Then $b$ has $M$-cardinality $<\lambda$ and $C\cap a=C\cap b$. Every $D\subseteq C$ in $M$ satisfies $D\cap a\in P$ by the enumeration argument at a later stage. Yet $C$ contains no $P$-set of order type $\lambda$, since $\lambda<\lambda_*$ and $\lambda$ remains a cardinal in $M$.

These small tests remain valid over $G=P[j_\omega]$. Indeed $\nu$ is regular as $G\subseteq M$. A bounded set below $\nu$ in $G$ is coded via a $P$-injection of its bound into $\lambda_*$, and sizes at most $\lambda_*$ by relations on $\lambda_*$. These codes agree by rank preservation. Thus every $D\subseteq C$ of size at least $\lambda$ in $M$ is new over $G$, despite passing all ground tests of size $<\lambda_*$. This is sharp. Take an ordinal below $\nu$ bounding the first $\lambda$ elements of $C$. Its trace is new and the ordinal has ground cardinality exactly $\lambda_*$. Countably many small tests cannot be combined at this singular cardinal.

Suppose a forcing in $G$ gives $M$. Fix a condition forcing that a club name for $E$ below $\nu$ has no ground subset of order type $\lambda$ consisting of ground points of cofinality $\omega$. Use the truth lemma with the ground set of candidate subsets. Below each stronger condition there is $\alpha<\nu$ for which the least point of the club above $\alpha$ has unboundedly many possible values in $\nu$. Otherwise the pointwise suprema plus one give a ground function $\nu\to\nu$ whose limit closure points must be in the club. Recursing on those closure points and taking countable suprema yields a ground subset of the forbidden kind. The Boolean values of the possible answers give an indexed antichain of length $\nu$ in the Boolean completion.

This rules out a $\nu$-cc Boolean completion, not the published forcing theorem. It neither contradicts I0 nor supplies a well-ordered antichain in the original poset.
