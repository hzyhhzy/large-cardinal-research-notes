# 15. A common structure at all iterates and a Coding Lemma there

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work in ZFR with the notation of [note 14](14-all-iterates-and-inaccessibility.md). Write $X=V_{\nu+1}$, where $\nu\ge\kappa_\omega(j)$ is a fixed limit of $j$, and $\mu=\Theta_j(X)$.

The Coding Lemma and the double application argument below are due to [Goldberg, *Even ordinals and the Kunen inconsistency*, Definition 4.6, Theorem 4.9 and Lemma 4.11, pp. 26–29](https://math.berkeley.edu/~goldberg/Papers/EvenOrdinalsAndTheKunenInconsistency.pdf#page=26). Theorem 4.9 assumes local Collection and dependent choice. The method of collecting an entire family to dispense with both assumptions already appears in [Goldberg, Theorem 4.18, pp. 30–31](https://math.berkeley.edu/~goldberg/Papers/EvenOrdinalsAndTheKunenInconsistency.pdf#page=30). Here we apply that method in the indicated predicate models, using a single least ordinal definition code with all its parameters and explicit inverse-image operations. No claim about Coding in the full ambient $V$ or about priority is intended.

## The models and their common sets

Let

$$
   L_\alpha=\operatorname{HOD}^{V}_{P_\alpha}(X)
$$

denote the class of sets hereditarily ordinal-definable using $P_\alpha=(N_\alpha,j_\alpha)$ and arbitrary elements of $X$ as extra parameters. This notation differs from $\operatorname{HOD}_{P_\alpha,x}$ for a single fixed $x\in X$. Each is a transitive ZF inner model containing $X$ and all its members. This follows by the usual relativization and definability arguments, combining finitely many $X$ parameters into one. We use the ambient expanded Collection and Separation. The models decrease because later predicates are definable over earlier ones. Their intersection $L_*$ is also such a ZF inner model. Indeed the intersection can be defined from any one predicate by using its tail, as in note 14.

For each $\alpha$,

$$
          \mathcal P(X)^{L_0}=\mathcal P(X)^{L_\alpha}
                               =\mathcal P(X)^{L_*}.\tag{1}
$$

If $B\subseteq X$ is defined with $j,x$ and ordinal parameters, $I_\alpha(B)$ has a definition over $N_\alpha$ using $j_\alpha,I_\alpha(x)$ and ordinal parameters. Both $I_\alpha(x)$ and the full map $I_\alpha\restriction X$ are computable from $s=j\restriction V_\nu\in X$, $x,\nu,\alpha$ by [note 1](01-iterated-cut.md). Consequently

$$
                   B=(I_\alpha\restriction X)^{-1}[I_\alpha(B)]
$$

is ordinal-definable from $P_\alpha,s,x$. All members of $B$ and their iterated elements already belong to $X$. This proves (1).

Call a set small in a model if it is a partial surjective image of $X$ there. Call it hereditarily small if its transitive closure, including the set itself, is small. All the models have the same hereditarily small sets. To see this, represent the membership relation on a transitive closure by a relation on a subset of $X$ via a partial surjection. Include the kernel equivalence relation and mark a representative of the desired point. All these data can be coded by elements of $\mathcal P(X)$, since $X$ codes finite tuples of its members. Taking the quotient and collapsing the resulting well-founded extensional relation recovers the same object in every model. The collapse also supplies the required partial surjection.

In particular $\mu$ is the first ordinal that is not small in any of these models. In $L_0$, ordinal definitions from $j$ with one additional $X$ parameter cannot surject onto $\mu$, by varying that parameter. All the smaller ordinals have partial surjections in $L_0$. Also $\mu$ is regular in $L_0$, hence in every $L_\alpha$ and in $L_*$, by the boundedness argument of note 1 with the same extra parameter.

## The Coding Lemma

For a surjection $\varphi:X\to\eta$ and $R\subseteq X^2$, a subrelation $T\subseteq R$ is total for these data if

$$
                   \varphi[\operatorname{dom}T]=\varphi[\operatorname{dom}R].
$$

For the weak version, when $\varphi[\operatorname{dom}R]$ is unbounded in $\eta$, demand only that $\varphi[\operatorname{dom}T]$ be unbounded there. When it is bounded, the empty subrelation works. Here unbounded means meeting or exceeding every element of $\eta$, including the last element in the successor case.

**Claim.** For every $\eta<\mu$ there is a small family $\Gamma$ of relations on $X$ which contains a total subrelation for every such $(R,\varphi)$ in $L_0$. The same statement holds in all the $L_\alpha$ and in $L_*$, with the same witnesses and instances.

A small family of binary relations together with a partial surjection witnessing smallness is hereditarily small. So are all the individual relations and all the surjections to $\eta<\mu$. This proves absoluteness of both the weak and the full assertion between the models. In particular, since $j:L_0\to L_1$ is elementary by transport of the defining predicates, the least failure of either assertion, if one exists, is fixed by $j$.

### A definable selection of families

If $W$ is a nonempty $\mathrm{OD}_j$ family of objects in $L_0$, there is a nonempty $\mathrm{OD}_j$ subfamily equipped with an $\mathrm{OD}_j$ partial surjection from $X$. Take the least ordinal definition code with a free $X$ parameter that yields a member of $W$ for some parameter. Use all parameters yielding members of $W$ by this code. As usual a code specifies a rank, a formula and the finite ordinal parameters, using satisfaction for a set structure with the restricted predicate. The definition is uniform for $\mathrm{OD}_j$ data. The subfamily and partial surjection then belong to $L_0$. This selection does not choose an individual parameter in $X$.

### Weak coding

Suppose $\eta$ is the least failure of weak coding. Thus $0<\eta<\mu$ and $j(\eta)=\eta$. For a tag $t\in X$ coding a function on $V_\nu$, write $\ell_t$ for the map on $X$ obtained by the union formula in note 1. We can restrict to tags for which the formula gives a map $X\to X$. In particular it gives the correct maps for $s=j\restriction V_\nu$ and $v=q\restriction V_\nu$, where $q=j\cdot j$. For a relation $R$ on $X$, let

$$
  D(R,t,u)=(\ell_t\times\ell_t)
                       [\,(\ell_u\times\ell_u)^{-1}[R]\,].
$$

This operation uses the fixed $\nu$ and has no predicate parameters.

Construct an $\mathrm{OD}_j$ sequence $\vec W=\langle W_\beta:\beta<\kappa\rangle$, where $\kappa=\operatorname{crit}(j)$, of nonempty small families of pairs $(R,\varphi)$. Keep the partial surjections witnessing smallness as part of the recursion. At step $\beta$ form

$$
 \Gamma_\beta=\{\varnothing\}\cup
       \{D(R,t,u):(\exists\alpha<\beta)(\exists\varphi)\
              (R,\varphi)\in W_\alpha,\ t,u\text{ valid tags}\}.
$$

This is small in $L_0$. Indeed the earlier witnesses, a partial surjection from $X$ to $\beta$ when $\beta>0$, and tuple coding give the required map. By failure of weak coding the family of pairs in $L_0$ with **no** weak subrelation in $\Gamma_\beta$ is nonempty. It is $\mathrm{OD}_j$, so use the preceding selection to get $W_\beta$ consisting of such pairs. In particular all these pairs have unbounded projected domain. This defines the recursion in the ambient expanded language, and the whole sequence belongs to $L_0$.

Put $\vec W^1=j(\vec W)$, $\vec W^2=j(\vec W^1)$ and $\kappa_1=j(\kappa)$. The two equalities

$$
                    j(W^1_\kappa)=W^2_{\kappa_1},
           \qquad   q(W^1_\kappa)=W^2_\kappa
$$

use $q(\kappa)=\kappa$ and $q\circ j=j\circ j$. Take just one $(R,\varphi)\in W^1_\kappa$. Then $(j(R),j(\varphi))\in W^2_{\kappa_1}$, whereas $(q(R),q(\varphi))\in W^2_\kappa$. It follows that

$$
      (j\restriction X\times j\restriction X)[R]
           =D(q(R),s,v)\in\Gamma^2_{\kappa_1}.
$$

Here the left hand side means the coordinatewise direct image. It is a subrelation of $j(R)$ with unbounded projected domain under $j(\varphi)$, since $j[\eta]$ is cofinal in $\eta$ and $\varphi[\operatorname{dom}R]$ is unbounded there. This contradicts the avoidance property of $W^2_{\kappa_1}$, which is a pure statement about sets preserved by $j$ twice. The selection procedure itself need not be preserved.

### Full coding

For each $0<\alpha<\mu$ for which coding holds, choose uniformly an $\mathrm{OD}_j$ small family $\Lambda_\alpha$ witnessing it, together with an $\mathrm{OD}_j$ partial surjection onto the family. Indeed apply the selection of families to all pairs of witnesses and their witnessing maps, then take the union of the selected families. A second $X$ input suffices for the partial surjection. Include the empty relation throughout.

Suppose $\eta<\mu$ is the first failure. The cases $0,1$ are immediate, using singletons and the empty relation. A successor $\eta=\beta+1$, $\beta>0$, follows by restricting $R$ to labels below $\beta$, sending the last label to 0 in the modified surjection onto $\beta$, and adjoining at most one pair to cover the last label. The enlarged family is still small.

For limit $\eta$, put $\Lambda=\bigcup_{0<\alpha<\eta}\Lambda_\alpha\cup\{\varnothing\}$. Using uniformity and smallness of $\eta$, fix a surjection $\pi:X\to\Lambda$ in $L_0$. Take a weak code family $\Sigma$ for $\eta$ and a surjection $\psi:X\to\eta$. The family

$$
                 \left\{\bigcup_{u\in\operatorname{ran}T}\pi(u):T\in\Sigma\right\}
$$

is small. Given $R,\varphi$, form $S\subseteq X^2$ by requiring that $S(a,u)$ hold precisely when $\pi(u)$ is a total subrelation for $R$ restricted to labels below $\psi(a)$, using $\varphi$ for the labels. Its domain is all of $X$, by the preceding witnesses and the restriction trick for positive labels. Choose $T\subseteq S$ in $\Sigma$ with $\psi[\operatorname{dom}T]$ unbounded. The indicated union is contained in $R$ and covers all its labels, a contradiction.

This proves the claim. In particular, as in Goldberg's Proposition 4.7, every $\mathcal P(\eta)^{L_0}$ for $\eta<\mu$ is small. With a fixed surjection onto $\eta>0$, map a relation in the code family to the projected domain. Every subset of $\eta$ arises by first considering a relation whose domain is its inverse image.

## Additional transported parameters

One can use any fixed set $T$ throughout, replacing $L_\alpha$ by
$\mathrm{HOD}^V_{P_\alpha,I_\alpha(T)}(X)$ and $\mu$ by $\Theta_{j,T}(X)$. The class at a later stage is definable over an earlier predicate with the transported parameter present. In the inverse-image argument, $I_\alpha(T)$ is an allowed parameter. The first-step cut is fixed because its image under $j$ is $\Theta_{q,j(T)}(X)$, bounded above by $\Theta_{j,T}(X)$ by definability. All selections now use $\mathrm{OD}_{j,T}$, and avoidance by the selected families is still a pure assertion. In particular, a set parameter need not be fixed. The intersection in this version need not be invariant under $j$.

## Limits of this argument

The models agree on $\mathcal P(X)$, but they need not agree on arbitrary families of subsets of $X$. In fact $j\restriction\mu\in L_0\setminus L_1$ by [note 3](03-one-step-obstruction.md). The common coding witnesses thus give no automatic procedure to recover a full graph of length $\mu$ in the tail model. The proof has not established dependent choice in $L_0$, or Coding for arbitrary relations on $X$ in $V$.
