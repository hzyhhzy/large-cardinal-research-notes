# 1. A fixed ordinal along the Reinhardt iteration

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

**Status.** These are necessary consequences of the hypothesis. None is a contradiction. This note is independent of any proposal about Berkeley cardinals.

## Language and sources

Use ZFR, namely ZF in the expanded language with a unary function $j$, including instances of Separation and Collection that mention $j$, together with nontrivial elementarity of $j:V\to V$ in the language of membership. Expanded Replacement with Separation also suffices, by collecting the least ranks of witnesses. There is no assertion that $j$ preserves its own graph. For a language with only bounded amenability, with restricted Replacement, or for an external embedding of a model, the argument below makes no claim.

The background results used here are [Schlutzenberg, *On Reinhardt cardinals*, §§1 and 3, especially Definition 3.2 and Lemmas 3.3–3.6](https://arxiv.org/pdf/2002.01215). The ordinal-definability cut and the stationary-set argument are inspired by [Goldberg, *Choiceless cardinals and the continuum problem*, §3](https://arxiv.org/pdf/2201.11557). For context, the purported general refutation at [arXiv:2601.10231](https://arxiv.org/abs/2601.10231) was withdrawn. I use no result from it.

Write $M_\alpha=(N_\alpha,j_\alpha)$ for the well-founded linear iterates, $i_{\alpha\beta}:M_\alpha\to M_\beta$ for their maps, $\kappa_\alpha=\operatorname{crit}(j_\alpha)$, $\lambda=\kappa_\omega$. The iterates are transitive proper classes with all ordinals. The successor step keeps the underlying universe and applies the current embedding to itself by union of bounded restrictions. The transition maps are elementary for the respective expanded languages.

Fix a limit $\nu\ge\lambda$ with $j(\nu)=\nu$. The choice $\nu=\lambda$ works. Put $\nu_\alpha=i_{0\alpha}(\nu)$, $X_\alpha=V_{\nu_\alpha+1}^{N_\alpha}$, $X=X_0$. Thus $j_\alpha(\nu_\alpha)=\nu_\alpha$. Each $X_\alpha$ uniformly codes finite tuples of its own members and natural numbers. For a definable class predicate $Q$ let

$$
  \Theta_Q(X)=\min\{\eta:\text{no partial surjection }X\rightharpoonup\eta
                           \text{ is }\mathrm{OD}_Q\}.
$$

Here $\mathrm{OD}_Q$ allows finitely many ordinal parameters. One may define it uniformly by codes for definitions over set-sized rank segments with the restricted predicate, using reflection in the expanded language. The cut exists by Hartogs applied to the power set of $X$. Since a definition using $s\in X$ can be evaluated with a variable input for $s$, taking the union of its ranges truncated to the target, permitting one such extra parameter leaves the cut unchanged.

## The fixed ordinal

Let

$$
  \mu=\Theta_j(X),\qquad
  \mu_\alpha=(\Theta_{j_\alpha}(X_\alpha))^{N_\alpha},\qquad P=M_\omega.
$$

Then

$$
  \boxed{\ \mu_\alpha=i_{0\alpha}(\mu)=\mu\quad(\alpha<\mu),\qquad
                \mu=\Theta_P(X).\ }
$$

An auxiliary observation used repeatedly is that any $\mathrm{OD}_Q$ function from $X$ into $\Theta_Q(X)$ has bounded range. Otherwise one can join the canonically first coded surjections onto smaller ordinals along its range, with another $X$ input. Similarly sequences of length $<\Theta_Q(X)$ of ordinals below the cut that are $\mathrm{OD}_Q$ are bounded. In particular the cut is regular in $\mathrm{HOD}_Q$. The proofs also work with an extra parameter in $X$.

### Coding the low direct limits

Set $s=j\restriction V_\nu$, represented by its graph in $X$ using Kuratowski pairs. The sequence of structures $(V_{\nu_\alpha}^{N_\alpha},X_\alpha,s_\alpha)$ with $s_\alpha=j_\alpha\restriction V_{\nu_\alpha}^{N_\alpha}$, together with the transition maps on $X_\alpha$, can be computed in $V$ from $s,\nu$ and the requested length alone. Indeed:

* At a successor the action on $Y\in X_\alpha$ is

$$
    Y\longmapsto\bigcup_{\xi<\nu_\alpha}
                      s_\alpha(Y\cap V_\xi^{N_\alpha}).
$$

  The images of the ranks $\xi<\nu_\alpha$ are cofinal in $\nu_\alpha$, since this ordinal is fixed. The formula applies also to the graph $s_\alpha$, yielding $s_{\alpha+1}$.
* At a limit $\beta$, collapse the set-sized direct limit on the $X_\alpha$. Its image is exactly $X_\beta$, by the direct limit description of $M_\beta$ and elementarity. In particular every member of $X_\beta$ has a representative in an earlier $X_\alpha$. The limit image of the graph is $s_\beta$.

There is a uniform partial surjection $X\times(\beta+1)\rightharpoonup X_\beta$ from these data. More explicitly the elements have form
$i_{\alpha\beta}(x)$ with $x\in X_\alpha$ when the last step is a limit. At a successor $X_{\alpha+1}=X_\alpha$ as a set. Recursing backwards with these two clauses gives a finite increasing list of indices specifying where to use a transition map and where to use the identity. Thus it suffices to use $X\times(\beta+1)^{<\omega}$. For infinite $\beta$ finite lists of ordinals below $\beta+1$ are ordinal-definably coded by $\beta$ using the canonical pairing of ordinals, with $\beta$ as an allowed parameter. For finite $\beta$, $X_\beta=X$. No simultaneous choice of representatives is needed.

### Comparison of the cuts

If $\alpha<\mu$, there is an $\mathrm{OD}_j$ partial surjection from $X$ onto $\alpha$ when $\alpha>0$. Since $s$ and $M_\alpha$ are definable with $j$ and ordinal parameters, the preceding construction gives an $\mathrm{OD}_j$ partial surjection $X\rightharpoonup X_\alpha$. If $\mu_\alpha>\mu$, a partial surjection $X_\alpha\rightharpoonup\mu$ defined in $M_\alpha$ from ordinal parameters in its expanded language would compose with this to violate the definition of $\mu$. Elementarity and the fact that ordinals cannot decrease give the reverse inequality.

For $\alpha=\omega$ the partial surjection onto $X_\omega$ needs only $s$ and ordinal parameters. If $\Theta_P(X)<\mu_\omega$, in $P$ take an ordinal-definable partial surjection from $X_\omega$ onto $\Theta_P(X)$, allowing $j_\omega$ in the definition. This is $\mathrm{OD}_P$ over the ambient $V$. Composing with the low coding and removing $s$ gives a contradiction. Since $P$ is definable using $j$, the two cuts are equal.

The same argument gives $\Theta_{M_\alpha}(X)=\mu$ whenever $\alpha<\Theta_\varnothing(X)$. In this variant the initial surjection onto $\alpha$ requires no predicate. One must not remove the bound on $\alpha$ without checking that such a surjection is still available.

As a consequence, $\kappa_\mu=\mu$. Indeed $\kappa_\alpha<\nu_\alpha<\mu$ for $\alpha<\mu$, the second inequality following by the rank map on $X_\alpha$. The critical sequence is strictly increasing and continuous at limits, as is seen by representing every ordinal below a limit critical point at an earlier stage, where it is below that stage's critical point and hence fixed by all later transition maps. Thus at stage $\mu$ the inequality $\mu_\alpha=\mu$ must fail, since $i_{0\mu}(\nu)>\kappa_\mu=\mu$.

## A sharp obstruction to stationary-set transfer

Let $H=\mathrm{HOD}_P^V$, $H_m=\mathrm{HOD}^{V}_{j_m}$ for $m<\omega$. Then $P$ is definable using any $j_m$, by taking the tail limit, and $j_m:(V,P)\to(V,P)$ is elementary. Therefore $j_m:H\to H$ is elementary. The regular cardinal $\mu$ of $H$ is regular also in $H_m$, because the corresponding cuts agree. Fix a partition in $H$ $\langle S_\xi:\xi<\mu\rangle$ of $S^\mu_\omega$ as computed in $H$, into stationary sets, by taking the least ambient $\mathrm{OD}_P$ code of a partition in $H$ with this property there. All $j_m$ fix this partition as an object.

Every $S_\xi$ stays stationary in $\mathrm{HOD}_{P,x}^V$ for $x\in X$. Indeed, for an alleged club $C$ in that model, vary the parameter $x$ in a fixed definition of $C$ over all of $X$ and retain club outputs $C_y$. For each $a<\mu$, the supremum of $\min(C_y\setminus(a+1))+1$ is below $\mu$ by the boundedness observation. The $\mathrm{OD}_P$ club of closure points in $H$ of this function is included in $C$.

In contrast,

$$
 S_{\kappa_m}\text{ is nonstationary in }H_m .
$$

Indeed $H_m$ contains $j_m\restriction\mu$ as a set of ordinal pairs. Its club of closure points avoids $S_{\kappa_m}$, since on an ordinal of cofinality $\omega$ in $H$, closure gives an actual fixed point by continuity. Such a point cannot have the moved color $\kappa_m$.

Thus equality of the two cuts alone gives no license to transfer the stationarity of the partition from $H$ to $H_m$. Any attempted refutation via such transfer must supply an additional argument.

On the other hand every proper restriction $j_m\restriction a$, $a<\mu$, belongs to $\mathrm{HOD}_{P,s}^V$. Choose the canonical $\mathrm{OD}_P$ partial surjection $F_a:X\rightharpoonup a$, uniformly from $a,\nu$. Then $j_m(F_a)=F_{j_m(a)}$, and the value of $j_m$ at $F_a(x)$ is $F_{j_m(a)}(s_m^+(x))$, using the low tag above. The ordinal $j_m(a)$ is an allowed parameter for each individual restriction. A single simultaneous definition of the graph up to $\mu$ from $P,s$ and ordinal parameters would contradict the stationary-set argument.
