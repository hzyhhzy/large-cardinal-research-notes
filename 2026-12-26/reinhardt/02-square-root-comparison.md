# 2. Roots in the first limit model and one-sided comparison

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This note continues [the iteration calculation](01-iterated-cut.md). All claims are conditional on ZFR. In particular, there is still a gap between the comparison below and uniqueness of the ordinal action.

## The roots

Put $N=N_\omega$, $p=j_\omega$, $I_m=i_{m,\omega}$, and $s=j\restriction V_\nu$. The ordinal $\nu^\ast=I_m(\nu)$ is independent of $m$, since every finite transition fixes $\nu$. For any natural number $m$, let $A_m$ be the union of the images under $I_m$ of all bounded restrictions of $j$. It is a global embedding of $N$ into itself. These graphs are available externally in ZFR. Every individual restriction to a rank of $N$ is a set in $N$.

Here is a justification of the language issue. For $m$ fixed one may carry the extra class $j$ through the tail starting at $(V,j_m)$, in addition to the predicate $j_m$. At a successor every additional predicate is transported by the current elementary map, by union of bounded restrictions. The expanded maps are elementary by the same finite reflection argument as in [Schlutzenberg, Lemma 3.3](https://arxiv.org/pdf/2002.01215). At a limit, adjoining predicates does not change the direct limit of the underlying membership structures. In particular $(N,A_m)$ satisfies the full expanded theory of $(V,j)$, so it satisfies ZFR. Applying the same argument to each of its finite successor iterations gives the identities below.

Write $D(a)=a\cdot a$ for self-application in the sense of bounded restrictions, distinct from composition. In $N$ the transported identities give

$$
 D^m(A_m)=p,\qquad A_m(\nu^\ast)=\nu^\ast,\quad A_m(\mu)=\mu,\quad
 A_m\restriction V_{\nu^\ast}^N=I_m(s).
$$

The last graph is recovered from $s,\nu,m$ by the computation in note 1. If $Q=(N_{\omega+\omega},j_{\omega+\omega})$ then $A_m$ preserves the predicate $Q$, since the $\omega$-th iterate of $(N,A_m)$ has the same tail limit as that of $(N,p)$.

For an ordinal $\alpha$, put $\alpha^\ast=i_{\omega,\omega+\omega}(\alpha)$. This is a uniform function of $\alpha$ using $P=M_\omega$. By [Schlutzenberg, Lemmas 3.4–3.6](https://arxiv.org/pdf/2002.01215), $I_m(\alpha)=\alpha^\ast$ for all sufficiently large $m$. Hence for every $\alpha<\mu$ the following holds for all sufficiently large $m$:

$$
 A_m(\alpha^\ast)=j(\alpha)^\ast.
$$

All arguments of these maps remain below $\mu$ by note 1. Therefore a uniform definition of the sequence of graphs $A_m\restriction\mu$ from $P,s$ and ordinal parameters would define $j\restriction\mu$ from the same data, contradicting the last section of note 1.

## A single square-root comparison

Work in $N$ with an external true root $A$ as above and write $q=A\cdot A$. It suffices here that $A$ acts elementarily in the pure membership language, preserves $Q$, fixes $\rho=\nu^\ast$ and $\mu$, and that $(N,A)$ satisfies ZFR. Let $u=A\restriction V_\rho^N$. All transitions in the expanded class language have the usual meaning. In particular $A$ sends the predicate $q$ to $D(q)$.

A candidate $g:\mu\to\mu$ belongs to $W=W(q,u,\rho,\mu)$ if it has witnesses at arbitrarily large limit heights $\sigma$ of $N$. A witness is a set elementary self-embedding $B$ of $V_\sigma^N$ with the following properties.

* $B$ fixes $\rho,\mu$ and extends $u$ and $g$.
* It preserves the bounded predicate $Q$ and carries $q$ to $D(q)$ in the expanded language on this segment.
* It satisfies $B(g)=q\restriction\mu$.

If desired also require $B\cdot B=q\restriction V_\sigma^N$. The genuine $a=A\restriction\mu$ belongs to $W$, by taking arbitrarily high fixed points of $A$ that are limits of fixed points. The elementary restrictions in the expanded language are obtained by simultaneous finite-rank reflection or by using the set satisfaction relation for a smaller fixed rank and the transported predicates. At any fixed height $\sigma$, for example, the transported structure $A((V_\sigma^N,q\restriction V_\sigma^N))$ is $(V_\sigma^N,D(q)\restriction V_\sigma^N)$.

In this notation the relevant target is $W'=A(W)$. The parameters defining it are $D(q)$, $A(u)=q\restriction V_\rho^N$, $\rho,\mu$ and $Q$. For any $g\in W$ and a sufficiently high witness $B$ for that $g$,

$$
 B(W)\subseteq W'.
$$

Indeed all nonmembers of $W'$ have a common bound on their witness heights, by Replacement over the set of possible graphs. Fix $\delta$ above this bound. Every member of $W$ has a witness above $\delta$, and one bound suffices for the least such heights, again without selecting witnesses. Take $\sigma$ well above the latter bound. Then $V_\sigma^N$ verifies the existence of witnesses above $\delta$ for every member of $W$. Elementarity carries this to the existence of target witnesses above $B(\delta)\ge\delta$ for every member of $B(W)$. These are actual set witnesses, so the inclusion follows. Restricting attention to heights with enough rank margin for the satisfaction relations causes no change.

The transfer argument also works if $W$ is filtered using a finite list of parameters $r$ whose images are prescribed to equal $A(r)$, provided this image prescription is itself carried to the same target data by $B$ and by $A$.

## Computing the first rival endpoint

Any two members of $W$ agreeing at some $b<\mu$ agree at all ordinals below $b$. In fact note 1 in $N$, or its image under $i_{0,\omega}$, gives canonical partial surjections $F_b:X_\omega\rightharpoonup b$ uniformly $\mathrm{OD}_Q$ in $b,\rho$. Their sequence is carried to itself by the high witnesses. For bounded witnesses one can include an explicit requirement to fix this entire sequence as a set, which holds of the genuine $A$ and is expressible with a fixed set parameter. We adopt that requirement below. The common tag $u$ determines the action on $X_\omega$. Consequently the values of the surjections give the asserted agreement. The identical statement holds of the target family.

Assume $W$ has more than one member. Let $\gamma$ be the least disagreement input and $M$ the least larger output of a disagreement, so

$$
 \gamma=\min\{\xi:\exists f,g\in W,\ f(\xi)<g(\xi)\},\qquad
 M=\min\{g(\xi): f,g\in W,\ f(\xi)<g(\xi)\}.
$$

For each $g\in W$, use a high witness as above. Since each minimum can only increase upon passing to a subfamily, the inclusion yields

$$
 A(\gamma)\le g(\gamma),\qquad A(M)\le g(M).
$$

For a square root, $A(\beta)\ge q(\beta)$ for $\beta<\mu$. One short proof is by least counterexample. If $A(\beta)<q(\beta)$ then $q(\beta)$ is the least value of $q\restriction\mu$ strictly above $A(\beta)$, since $q(\xi)\le A(\xi)<A(\beta)$ for $\xi<\beta$. Now $q\restriction\mu=A(a)$, so $q(\beta)$ and then its unique preimage $\beta$ under $q\restriction\mu$ are in $\operatorname{ran}A$. At any argument $A(\xi)$ one has $A(A(\xi))=q(A(\xi))$, a contradiction. This is the argument of [Cramer, *Inverse Limit Reflection and the Structure of $L(V_{\lambda+1})$*, Lemma 2.6.9](https://escholarship.org/content/qt7p98w0hq/qt7p98w0hq_noSplash_44a66ae5491912598d3586a8f53ea0a7.pdf?t=mtfr1a#page=56), stated here for a given square root rather than using a uniqueness theorem for a lifted embedding.

Choose $g\in W$ with $M=g(\xi)$ the larger output of a disagreement. Since $B(g)=q\restriction\mu$, one gets

$$
  q(M)\le A(M)\le g(M)=q(M).
$$

Thus $A(M)=q(M)$, and $a$ agrees with this $g$ through $M$. The entire true action up to $M$ is recovered by the canonical surjections. The same argument works above any checkpoint $b$ where $A(b)$ is known by restricting to $g(b)=A(b)$. The parameter $A(b)$ then goes to $q(A(b))$ for every such witness.

## The unresolved step

The transfer is in one direction. A graph with arbitrarily high witnesses in the target need not have a witness in the range of a particular bounded $B$. At a limit of known checkpoints the candidate embeddings may agree on the whole open initial segment and still move its endpoint differently. Recursively carrying the bounded values does not, on its own, settle such a discontinuity. In particular the argument has not shown $W$ is a singleton.
