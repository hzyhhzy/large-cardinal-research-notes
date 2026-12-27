# A critical point calculation with virtual self-embeddings and measures

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Working notes. This is a necessary condition, not a contradiction.

## Source of the virtual property

Continue with the notation of [01](01-escape-and-stationarity.md). Use the proper iteration of $M$ to $\omega$, denoting the iterate by $M_\omega$ and the images of $\kappa,\lambda$ by $\lambda,\lambda_\omega$ respectively. Write $J_n$ for the finite transition embeddings of $M$ into itself. We use the eventual stability theorem and its hereditary version in [Schlutzenberg](https://arxiv.org/pdf/2006.01077), especially the claims in the proof of Theorem 4.2 and Lemma 6.4.

Every object of $M_\omega$ is fixed by all sufficiently late $J_n$. The bound on $n$ depends on the object. In particular, when a ground set structure and its named parameters belong to $M_\omega$, for sufficiently large $n$ we may take the restriction of $J_n$ to the structure. This yields an external elementary self-map. Its critical point, if the structure contains the ordinals through $\lambda$, is $\kappa_n<\lambda$. It fixes $\lambda$ and has no fixed ordinal in $[\kappa_n,\lambda)$. The last assertion follows since $\sup_m J_n^m(\kappa_n)=\lambda$.

We work below the next inaccessible in $M_\omega$ above the sets considered, inside the choice region below $\lambda_\omega$. In particular there is room to compute forcing and ultrapowers for the structures in question. A fixed set structure in this region admitting an external elementary self-map of a given critical point with the stated fixed-point constraints also admits one virtually. Indeed, collapse the structure to be countable and form the tree of finite elementary partial maps covering the successive elements in a fixed enumeration, requiring the fixed-point constraints for each assigned argument. Existence of a branch is absolute between transitive models containing the same tree, by well-founded ranks. This argument also proves absoluteness of the virtual property between two transitive ZFC models containing the identical structure, including its predicates. One may compare via a common outer collapse. Equivalently use the back-and-forth deletion rank of those finite partial maps that cannot be extended to some one requested argument.

## The abstract ZFC lemma

Work here in a ZFC universe $W$. Let $\lambda$ be regular uncountable and $K>\lambda$ measurable. Set $B=H_{K^+}$. Suppose for every normal measure $U$ on $K$ there is a virtual elementary self-embedding

$$
 t:(B,\in,U,K,\lambda)\to(B,\in,U,K,\lambda)
$$

with critical point $c<\lambda$ and no fixed ordinal in $[c,\lambda)$. Here $U$ is a unary predicate on $B$. Write $m(U)$ for the least such $c$.

Order normal measures on $K$ by the Mitchell order, and write $r(U)$ for the rank of $U$. Let $\delta=\sup_U(r(U)+1)$. For $\alpha<\delta$ put

$$
 f(\alpha)=\min\{m(U):r(U)\ge\alpha\}.
$$

The function $f$ is nondecreasing. Suppose $\operatorname{cf}(\delta)>\lambda$. Then $f$ has a constant final segment, say with value $c_*$ beginning at $\alpha_*$. In fact this also holds when $\delta$ has successor order type. The argument below only uses that such a constant tail exists.

**Conditional restriction.** For every $U$ with $r(U)>\alpha_*$ and $m(U)=c_*$ one has

$$
 \operatorname{cf}^W(r(U))=\lambda.
$$

To see this, choose a virtual $t$ attaining $c_*$. Take the ordinary ground ultrapower $h:W\to Q=\operatorname{Ult}(W,U)$. Work externally in the collapse extension. There is an elementary self-map

$$
 p:h(B)\to h(B),\qquad p([g]_U)=[t(g)]_U .
$$

Here $g:K\to B$ belongs to the ground and is itself in $B$. For each fixed formula, its truth set on tuples of coordinate functions is formed by Separation in $B$, and the image truth set is the one obtained from their $t$-images. Preservation of the predicate $U$ and Łoś give elementarity and well-definedness. Normality gives $p(K)=K$ from $K=[\operatorname{id}]_U$. Below $K$, $p$ agrees with $t$ by constant functions. In particular $p$ fixes $\lambda$ and has no fixed point in $[c_*,\lambda)$.

The models $W,Q$ agree on $B$ and on all $K$-sequences of members of $B$, by closure of the normal ultrapower. Normal measures on $K$ in $Q$ are exactly the predecessors of $U$, and their ranks are absolute. For the latter assertion, a normal measure $D$ below $W_0$ can be presented by a sequence of measures $D_\xi$ on $\xi<K$ at $W_0$-almost every coordinate. Its membership test is

$$
 A\in D\quad\Longleftrightarrow\quad
 \{\xi<K:A\cap\xi\in D_\xi\}\in W_0 .
$$

The sequence belongs to $B$ after normalization, and this test is absolute, so the predecessor computation agrees. Thus $\delta^Q=r(U)$. The value $m(D)$ for every such $D$ is absolute by the tree argument.

All these definitions in $Q$ are computed correctly already in $h(B)=H_{h(K)^+}^Q$, because $h(K)$ is inaccessible in $Q$ and the relevant sets, ranks, and trees have hereditary size below it. The function $f^Q$ on $r(U)$ satisfies $f^Q(\alpha)\ge f(\alpha)$. Consequently $p$ fixes the ordinal $\sup\operatorname{ran}(f^Q)$ which lies in $[c_*,\lambda]$. It must equal $\lambda$. A nondecreasing map into regular $\lambda$ with cofinal range has domain of cofinality $\lambda$, in $W$ as well. This proves the restriction.

## Limits

The restriction does not yield a contradiction. The minimizing measures can occur at unboundedly many ranks of cofinality $\lambda$. Restricting the allowed ranks to a set $S$ of ranks of a different cofinality does not fix the problem: the analogous argument uses the cofinality of the order type of $S\cap r(U)$, which can still be $\lambda$. A second obstacle is that the witnesses are external. If $B_0\in M_\omega$ is a set of ordinals of order type at least $\lambda$, no $J_n$ can fix $B_0$ pointwise. Indeed pointwise fixation persists at all later shifts and the set itself is eventually fixed, forcing pointwise fixation of its order type. In particular, a uniform ground measure on such a domain does not provide a ground large subset of the pointwise fixed set of such a shift.
