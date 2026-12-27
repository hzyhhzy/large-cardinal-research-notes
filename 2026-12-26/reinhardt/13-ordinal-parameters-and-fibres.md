# 13. Images of arbitrary parameters and a restriction on the size of each family of roots

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work in ZFR. These are necessary conditions. The use of a stationary partition is related to [Goldberg, *Choiceless cardinals and the continuum problem*, §3](https://arxiv.org/pdf/2201.11557), and the question about domination to [Mohammd, *Reinhardt Cardinals and Eventually Dominating Functions*, Theorems 2.2 and 3.10](https://arxiv.org/pdf/2505.00637). The extra parameters and the assertions about arbitrary partitions of a family are proved here. I make no priority claim.

In particular [Goldberg, *Even ordinals and the Kunen inconsistency*, Theorems 3.27 and 3.29, Corollary 3.30](https://math.berkeley.edu/~goldberg/Papers/EvenOrdinalsAndTheKunenInconsistency.pdf#page=20) gives closely related support restrictions for ultrapowers and nondefinability with parameters in the image. Here we work directly with the class embedding and its successor predicate, and keep track of pointwise bounds on almost every fibre. We do not assume Łoś's theorem for an arbitrary ultrapower of the choiceless universe.

Let $A=j,\ q=A\cdot A,\ \kappa=\operatorname{crit}A$. One may replace $A$ by a true finite self-application shift. Put $a=A\restriction\delta$, where $\delta>\kappa$ is a fixed ordinal of $A$. When using $\mathrm{HOD}_{A,C}$, the set $C$ is allowed as one constant. Its individual members are not separate constants. This is a model of ZFC, using the ordinal codes of definitions with the indicated predicates to supply a well-order on each of its sets.

## A domination obstruction

Take an **arbitrary set** $C$, with $P=A(C)$. Let

$$
       H=\mathrm{HOD}_{A,C},\qquad K=\mathrm{HOD}_{q,P}.
$$

Then $K\subseteq H$, and $A:H\to K$ is elementary. The inclusion uses definability of $q,P$ from $A,C$, and the elementary map follows by the expanded-language successor step as in [note 9](09-registered-roots.md). Assume $\delta$ is regular uncountable in $H$, so also in $K$. Suppose $Z$ is $\mathrm{OD}_{q,P}$ and no $\mathrm{OD}_{q,P}$ partial function from $Z$ into $\delta$ has unbounded range.

**Claim.** For every $z\in Z$, no $\mathrm{OD}_{q,P,z}$ function $\delta\to\delta$ eventually dominates $a$, allowing arbitrary finite tuples of ordinal parameters throughout.

For the proof put $K_z=\mathrm{HOD}_{q,P,z}$. First $\delta$ stays regular in $K_z$. If $f:\alpha\to\delta$ in $K_z$ were cofinal for $\alpha<\delta$, in its definition replace $z$ by a variable $y\in Z$ and keep only outputs that are functions with the indicated domain and codomain. At each $i<\alpha$ the supremum of all their $i$-th values plus one is below $\delta$ by hypothesis. This sequence of bounds belongs to $K$, contradicting regularity there. The same reasoning shows each club in $K_z$ includes a club belonging to $K$. Vary its parameter, and at each $i<\delta$ take the supremum of the first points above $i$, plus one, across all the resulting clubs. The limit closure points of the resulting function in $K$ form a club included in every club used in its definition.

In $H$ partition its $S^\delta_\omega$ into $\delta$ stationary sets $S_\xi$. Let $T=A(S)$. This is the analogous partition in $K$, and $T_\kappa$ remains stationary in $K_z$. A dominating function $f$ as in the claim belongs to $K_z$, since it is a set of ordinal pairs. Take a limit closure point $\alpha$ of $f$ in $T_\kappa$ above the eventual threshold and its $A$-image. Monotonicity gives $A[\alpha]\subseteq\alpha$. The cofinality of $\alpha$ is $\omega$ in $K$, hence also in $H$ and $V$, so $A(\alpha)=\alpha$. Then $\alpha\in S_\xi$ for some $\xi$, giving $\alpha\in T_{A(\xi)}$, a contradiction.

In particular, when $\delta$ is regular in $V$, $C$ has **no size or rank restriction**, and it suffices that $Z$ not admit a partial surjection onto $\delta$ in $V$. This implies the bounding hypothesis by taking the increasing enumeration of any unbounded subset of the regular cardinal $\delta$. Taking $Z=\{0\}$ shows

$$
            A\restriction\delta\notin\mathrm{OD}_{q,A(C)}
                  \qquad\text{for every set }C.
$$

Equivalently, one cannot recover the ordinal action even with an arbitrary finite list of parameters in the range of $A$. A parameter outside this range is a different matter.

## Escaping in a single coordinate

If $\mathcal W$ is any $\mathrm{OD}_{q,P,z}$ set of functions $\delta\to\delta$ containing $a$, the claim gives unboundedly many $\beta<\delta$ with

$$
                      \sup_{g\in\mathcal W}g(\beta)=\delta.
$$

Otherwise the pointwise supremum, set to zero at exceptions, would be an eventual bound. This works on the original cut $\mu$ of [note 3](03-one-step-obstruction.md) with $C=\varnothing,\ Z=V_{\lambda+1}$, even though $\mu$ has external cofinality $\omega$. It also works with each family of roots at an arbitrarily high fixed rank, a prescribed low tag and any finitely many prescribed true ordinal images at once, provided their definition meets the indicated parameter bound.

For example this conclusion holds for the maps in each $W_{m,\eta}$ of [note 11](11-preserved-local-colors.md) on the ordinal interval $\mu$ whenever $A_m(\eta)=\eta$. It applies also on a higher regular cardinal $\delta$ fixed by $A_m$ and named in the definition of the family, if the domain is above $\delta$, we impose fixation of $\delta$, and $V_{\lambda+1}$ does not partially surject onto $\delta$.

## A partition theorem for the derived ultrafilters

Here assume that $\delta>\kappa$ is regular in $V$ and fixed by $A$. The following abstract formulation handles both embeddings and subsets of $\delta$.

Let $M$ be a set, $s\in A(M)$, and $E:M\to{}^\delta\delta$ a function with

$$
                          A(E)(s)=a.
$$

Write $U=\{S\subseteq M:s\in A(S)\}$. Take any $S\in U$ and any map
$\pi:S\to Y\times\theta$ with $\theta$ an ordinal and $Y$ a set that has **no partial surjection onto $\delta$**. For $\pi_*(U\restriction S)$-almost every index $t$, there are unboundedly many $\beta<\delta$ with

$$
                   \sup_{\substack{x\in S\\\pi(x)=t}} E(x)(\beta)=\delta.
$$

Indeed take $C=(M,E,S,\pi,Y,\theta)$ in the claim. In the image family let $A(\pi)(s)=(z,\xi)$, so $z\in A(Y)$, and $\xi$ is an allowed ordinal parameter. There is no partial surjection from $A(Y)$ to $\delta$, by elementarity. The collection of values of $A(E)$ on the fibre at $(z,\xi)$ is definable with the allowed parameters and contains $a$. Apply the preceding assertion and the definition of the derived ultrafilter.

In fact the set of successful $\beta$'s in a fibre is a final segment whenever all the functions $E(x)$ are increasing. In particular **no $S\in U$ is a surjective image of $Y\times\theta$**, even by a partial function. To see the last assertion one need not choose preimages. If $f$ were such a partial surjection, take any $(z,\xi)$ with $A(f)(z,\xi)=s$, and use the domination obstruction with $C$ enlarged to contain $f$. This would define the graph $a=A(E)(A(f)(z,\xi))$ with the forbidden parameters.

Two instances are particularly relevant.

1. Take $M$ to be the elementary self-embeddings of $V_\delta$, $E(g)=g\restriction\delta$, and $s=A\restriction V_\delta$. The set of roots $g\cdot g=A\restriction V_\delta$ belongs to $U$, since the image equation holds at the seed. One can also require $g(x)=A(x)$ for any fixed finite list of parameters $x\in V_\delta$, by $A(A(x))=q(A(x))$.
2. Take $M=\{\sigma\subseteq\delta:\operatorname{otp}(\sigma)=\delta\}$, $s=A[\delta]$, and $E(\sigma)$ the increasing enumeration. This gives the normal fine ultrafilter derived from the direct image, concentrated on $M$. Fineness follows from $A(\xi)\in s$ for every $\xi<\delta$. For a regressive map on a large set, its image evaluated at $s$ belongs to $s$, hence is $A(\xi)$ for some $\xi$, proving normality.

In particular neither ultrafilter has a wellorderable large set, of any cardinality. This last conclusion does not require a global axiom about sizes of other families in $V$. It does not say that all ultrafilters on ordinals are ill-founded, and it does not extend the embedding order on ordinal ultrafilters to the second sample space.
