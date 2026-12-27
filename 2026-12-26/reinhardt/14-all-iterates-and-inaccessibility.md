# 14. The same surjection cut at every external iterate and agreement up to the cut

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work in ZFR and use [note 1](01-iterated-cut.md). This extends the assertion about the externally computed cuts there. It gives necessary conditions only. The argument about the first power set of size at least the cut is adapted from [Goldberg, *Even ordinals and the Kunen inconsistency*, proof of Theorem 3.27](https://math.berkeley.edu/~goldberg/Papers/EvenOrdinalsAndTheKunenInconsistency.pdf#page=21).

Write $P_\alpha=(N_\alpha,j_\alpha)$, $I_\alpha=i_{0\alpha}$, and take any fixed limit $\nu\ge\kappa_\omega(j)$ of $j$, with $X=V_{\nu+1},\ s=j\restriction V_\nu\in X$. Put

$$
   H=\mathrm{HOD}_j,\qquad \mu=\Theta_j(X),\qquad
   D_\alpha=\mathrm{HOD}^{V}_{P_\alpha},\qquad
   E_\alpha=\mathrm{HOD}^{V}_{P_\alpha,s}.
$$

The external models $D_\alpha$ need not be identified with the internal $\mathrm{HOD}^{N_\alpha}_{j_\alpha}$. The latter is included in $D_\alpha$ by relativization. We have $D_\alpha\subseteq E_\alpha\subseteq H$.

## Operating just on direct images

For **every ordinal** $\alpha$,

$$
                    \boxed{\Theta_{P_\alpha}^{V}(X)=\mu.}\tag{1}
$$

In particular this holds even if $I_\alpha(\mu)>\mu$. The internal cut at the moved base in $N_\alpha$ is $I_\alpha(\mu)$, which is a different calculation.

Indeed $\Theta_{P_\alpha}^{V}(X)\le\mu$ by definability from $j$. For the reverse inequality take $\theta<\mu$ and an $\mathrm{OD}_j$ partial surjection $F:X\rightharpoonup\theta$. The function $I_\alpha(F)$ is $\mathrm{OD}_{P_\alpha}$ in $V$, since it has the transported ordinal definition in $P_\alpha$. The values of $I_\alpha$ on $X$, as a set function in $V$, can be computed from $s,\nu,\alpha$ by the low direct-limit recursion of note 1. Restrict the argument of $I_\alpha(F)$ to this direct image. Its range becomes exactly

$$
              \{I_\alpha(F)(I_\alpha(x)):x\in\operatorname{dom}F\}
                      = I_\alpha[\theta].
$$

Taking the order types of proper initial segments of that range gives a partial surjection from $X$ to $\theta$ definable from $P_\alpha,s$ and ordinal parameters. Allow the low parameter to vary over $X$ and combine the two inputs in $X$, retaining only ordinal outputs below $\theta$, to remove $s$. This proves (1). There is no need to map $X$ onto all of $I_\alpha(X)$.

The set $I_\alpha[\theta]$ and its increasing enumeration belong to $E_\alpha$. In particular

$$
                   I_\alpha\restriction\theta\in E_\alpha
                                 \qquad(\theta<\mu).\tag{2}
$$

The ordinal parameters in (2) may depend on $\theta$. For any $B\in H$ with $B\subseteq\theta$, the set $I_\alpha(B)$ belongs to $D_\alpha$, and $B$ is its inverse image under (2). Hence

$$
       \mathcal P(\theta)\cap E_\alpha=\mathcal P(\theta)\cap H
                            \qquad(\theta<\mu).\tag{3}
$$

This also applies to well-founded extensional relations coded on any bounded ordinal, so all sets of hereditary $H$-size less than $\mu$ belong to $E_\alpha$. For a direct coding take the membership relation on an $H$-enumeration of the transitive closure with a distinguished point. The coding needs an ordinal below $\mu$ by the cardinal arithmetic of well-ordered sets in $H$.

## The cut is strongly inaccessible in $H$

We know already that $\mu$ is regular uncountable in $H$. Put $A=j,\ q=j\cdot j,\ K=D_1=\mathrm{HOD}_q,\ M=E_1=\mathrm{HOD}_{q,s}$, so $K\subseteq M\subseteq H$ and $A:H\to K$ is elementary with $A(\mu)=\mu$. By [note 3](03-one-step-obstruction.md), or [note 13](13-ordinal-parameters-and-fibres.md) at this cut, $A\restriction\mu\notin M$.

Suppose $\xi<\mu$ is least with $H\models 2^\xi\ge\mu$. Then $\xi$ is an infinite cardinal, hence a limit ordinal. Let $\sigma=\sup A[\xi]\le A(\xi)$. All bounded subsets of $\xi$ in $H$ admit a single enumeration $e\in H$ of length $\zeta<\mu$, by minimality and regularity in $H$. This enumeration has hereditary size below $\mu$, hence belongs to $M$ by (3). The entire function on bounded subsets

$$
                 e(i)\longmapsto A(e)(A(i))\quad(i<\zeta)
$$

belongs to $M$ by (2) and $A(e)\in K$. It is simply $B\mapsto A(B)$ on these bounded subsets.

Using (3) again, $M$ therefore has the injection with domain $\mathcal P^H(\xi)=\mathcal P^M(\xi)$ given by

$$
         B\longmapsto\bigcup_{\gamma<\xi} A(B\cap\gamma)
                           = A(B)\cap\sigma.
$$

It is injective since membership of $i<\xi$ is recovered at $A(i)<\sigma$. Each output belongs to $\mathcal P^K(\sigma)$, since $A(B)\in K$. If $K$ had $2^\sigma<\mu$, a well-order witnessing that bound in $K$ would contradict the size of the domain in $H$. Thus $K\models 2^\sigma\ge\mu$. By elementarity, $A(\xi)$ is least with this property there, so $\sigma=A(\xi)$.

The entire action $B\mapsto A(B)$ on $\mathcal P^H(\xi)$ now belongs to $M$. In $M$ take an injection $g:\mu\to\mathcal P^M(\xi)$, which exists by (3) and the fact that a smaller upper bound in $M$ would still be an upper bound in $H$. Since $g\in H$, $A(g)\in K$. For every $i<\mu$ the unique argument of $A(g)$ with value $A(g(i))$ is $A(i)$. This recovers $A\restriction\mu$ in $M$, a contradiction.

It follows that $\mu$ is strongly inaccessible in $H$, and hence in each $D_\alpha,E_\alpha$, by downward absoluteness to these ZFC inner models. In particular (3) implies

$$
                         V_\mu^{E_\alpha}=V_\mu^H.\tag{4}
$$

Neither inaccessibility nor regularity of $\mu$ in the ambient $V$ is claimed. Its ambient cofinality is $\omega$, as in note 12.

## The intersection through all ordinal stages

Define

$$
                  D=\bigcap_{\alpha\in\mathrm{Ord}}D_\alpha,\qquad
                  E=\bigcap_{\alpha\in\mathrm{Ord}}E_\alpha.
$$

Both chains decrease by computing later iterates inside each earlier $P_\alpha$. These are uniformly definable intersections in ZFR. In fact $D$ is a definable class with the predicate $P_\alpha$ for each $\alpha$, by using just the remaining tail. Similarly $E$ is definable from $P_\alpha,s$. These definitions are made over the external universe throughout.

Both intersections are transitive ZFC inner models. For instance a subset of a member of $D$ specified by a formula over $D$ with parameters in $D$ is ordinal-definable from each $P_\alpha$, and hereditarily so since its elements are already in $D$. The same argument gives Replacement and the power set relative to $D$, using the bounding and separation axioms of the ambient expanded theory. For Choice, the possible well-orders of any fixed $x\in D$ that belong to $D_\alpha$ form a decreasing family of nonempty subsets of one set. Such a family eventually stabilizes, by taking the bound of the first exclusion stages of the elements ever excluded. Thus some well-order belongs to $D$. The proof for $E$ is identical. Equation (4) gives $V_\mu^E=V_\mu^H$.

There exist common systems of partial surjections $X\rightharpoonup\theta$ for $\theta<\mu$ whose entire table is $\mathrm{OD}_{P_\alpha}$ for every $\alpha$. Indeed for each $\alpha$ take the system of least definition codes for that predicate, using (1). The family of possible such tables that are ordinal-definable from $P_\alpha$, without requiring leastness, decreases and stabilizes. This does not show that the table is hereditarily ordinal-definable, or that a choice of table is definable from $D$ alone.

## A uniform covering property

Suppose $f:\gamma\to\mathrm{Ord}$ belongs to $E$, and let $\rho$ bound its range. There exists in $D$ a sequence $\langle Z_i:i<\gamma\rangle$ of subsets of $\rho$, each of $D$-size below $\mu$, with $f(i)\in Z_i$.

For each $\alpha$, take a definition of $f$ from $P_\alpha,s$ and ordinal parameters. Vary $s$ over $X$, retaining function outputs with the same domain and the codomain $\rho$. For each $i$ take the set of possible $i$-th outputs. Its order type is less than $\mu$ by (1), since otherwise ranking the values in increasing order and truncating would give an $\mathrm{OD}_{P_\alpha}$ partial surjection onto $\mu$. The sequence of these sets belongs to $D_\alpha$. The possible covering sequences with these order-type bounds form a decreasing family of nonempty subsets of one set as $\alpha$ varies. Stabilization gives a sequence in $D$.

In particular all stationary subsets of $\mu$ in $D$ remain stationary in $E$. Apply the covering property to the function of first points of any proposed club above its arguments, and take limit closure points in $D$ of the successive suprema of the covers plus one. The uniform covering property is also the hypothesis used in the Bukovský argument in [Goldberg, Theorem 3.28](https://math.berkeley.edu/~goldberg/Papers/EvenOrdinalsAndTheKunenInconsistency.pdf#page=20). The club conclusion here is direct.

The agreement in (4) does not extend to $V_{\mu+1}$. Already $E\subseteq E_1$ misses the graph $j\restriction\mu$ that belongs to $H$. Although the graph has all proper restrictions in $E$, the full sequence of these restrictions cannot be in $E$.
