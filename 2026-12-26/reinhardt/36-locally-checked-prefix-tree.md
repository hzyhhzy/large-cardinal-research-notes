# 36. A locally checked tree in which the first lower choice dies

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

All assertions below are conditional on ZFR. Use [33](33-registering-positive-theories.md) and the common small-set coding calculation [15](15-common-small-sets-and-coding.md). We obtain a tree in $\mathrm{HOD}_{q,s}$ containing the true branch. Above each marked true prefix, the first disagreement of this tree is exactly binary, and the lower value has no extension through the upper value as an input. The conclusion concerns the first disagreement after a marker. It does not yet cover an arbitrary limit of earlier disagreements.

## Uniform codes for images of bounded pieces

Write $A=j,\ q=A\cdot A,\ q'=q\cdot q,\ \lambda=\kappa_\omega(j),\ X=V_{\lambda+1},\ s=A\restriction V_\lambda,\ \mu=\Theta_A(X),\ a=A\restriction\mu$. Write $M=\mathrm{HOD}_{q,s},\ H=\mathrm{HOD}_A,\ L_0=\mathrm{HOD}_{A}(X),\ L_1=\mathrm{HOD}_{q}(X)$, where the last two allow arbitrary parameters from $X$. For a sequence of binary ordinal relations $P=\langle P_n:n<\omega\rangle$ on $\mu$, let

$$
       P|\rho=\{(n,\xi,y):(\xi,y)\in P_n,\quad \xi,y<\rho\}.
$$

We identify such sequences with their ternary relations.

By 15 there is a uniform $\mathrm{OD}_A$ sequence $F$ of partial surjections for $\rho<\mu$

$$
       F_\rho:X\rightharpoonup
             \mathcal P(\omega\times\rho\times\rho)^{L_0}.
$$

Indeed use the coding families and surjections onto them in 15, project domains, and code tuples by bounded ordinals. The witness selection there was uniform and used a family of all parameters for a least definition code, so the entire sequence can be made $\mathrm{OD}_A$. The zero case is harmless.

Put $D=A(F)$. This is $\mathrm{OD}_q$ and its coordinate maps cover all the same families of subsets, since these small sets agree in $L_0,L_1$. Use the global family $W$ of 33 with empty register, adding

$$
                               B(D)=q(D)                             \tag{1}
$$

to the high-witness condition. The family still contains $a$, since $A(D)=q(D)$. It is $\mathrm{OD}_{q,s}$. For its witnesses $B$ one also has

$$
        B(q(D))=B(B(D))=q(B(D))=q(q(D))=A(q(D)).
$$

We use the common partial surjections $\mathcal F_b:X\rightharpoonup b$ of 33 to reconstruct ordinal prefixes. They are distinct from $F_\rho$. Every witness has the same pointwise action $\ell_s$ on $X$.

In particular, whenever $P\in H$ is as above and $B(\rho)=\rho<\mu$, the set $B(P)|\rho$ is calculable from $P|\rho,D,q(D),s,\rho$. Take all $x$ with $D_\rho(x)=P|\rho$. There is at least one, and all give the same value

$$
                       q(D)_\rho(\ell_s(x))=B(P|\rho).            \tag{2}
$$

The formula for checking that this common value is a specified set uses the two displayed tables as constants, not the class predicate $q$. More generally $B(\rho)$ need not be fixed if it is known and used as the target index. Thus $B\restriction\mu$ determines the action on any such $P$, by union of the bounded images.

## The local test

Let $T=\{(\xi,g(\xi)):g\in W,\ \xi<\mu\}$. A value at one input uniquely determines the prefix through that input. The relation belongs to $M$. Define $P_n=A^n(T)$ by ordinary iteration. This sequence $P$ belongs to $H$, and $A(P)$ is its tail. It is also $\mathrm{OD}_{q,s,A(T)}$, since after the first step the iteration can use $q$ alone. The extra parameter $A(T)$ is $\mathrm{OD}_q$ because $T$ is $\mathrm{OD}_A$, so $P\in M$.

Write $q$ in the following ordinal formula for $q\restriction\mu$, and set

$$
                     r(y)=\sup_{n<\omega}q^n(y+1).
$$

This is below $\mu$ by regularity in $\mathrm{HOD}_q$, and $q(r(y))=r(y)$. If $g(\xi)=y$ then $g(y)=q(y)$, and the same holds at every successive iterate, by the common square. Hence $g(r(y))=r(y)$. We have $q(y)<r(y)$, including when $q(y)=y$.

Define $U\subseteq T$ by retaining $(\xi,y)$ just when

$$
                          B(P)|r(y)=A(P)|r(y).                    \tag{3}
$$

Here $B$ is any sufficiently high witness for any $g$ giving the pair. The definition is independent of this choice by (2), which is how the test is implemented. The right hand side is $\operatorname{tail}(P)|r(y)$. Thus $U\in M$. It is a tree in the prefix interpretation, since (3) for a longer prefix implies it for every shorter one by monotonicity of $r$. Every true pair survives.

The gain is local equality for the **new tree**. For each retained pair $(\xi,y)$ and witness $B$ as above,

$$
                       B(U)|r(y)=A(U)|r(y),                       \tag{4}
$$

where for a binary relation the restriction bounds both coordinates. Indeed the set parameters in the definition of $U$ are $P,s,D,q(D),q\restriction\mu,\mu,\lambda$. All except $P$ have identical images, the image of $q\restriction\mu$ being $q'\restriction\mu$ by left distributivity. On any target pair with endpoint $z<r(y)$ the compared formulas need only the images of $P$ restricted to $r(y)$, by

$$
             \sup_n(q')^n(z+1)\le r(y).
$$

This uses $q'\le q$, by the square-root inequality applied to $q$, and $q(r(y))=r(y)$. Now (3) gives (4).

For any fixed $b<\mu$, keep just the nodes at input at least $b$ whose prefix agrees with $a$ through $b$, and call this $U_b$. This restriction is decidable from $\mathcal F,s,b,A(b)$ and the pair, using the common ordinal reconstruction. For a retained pair the extra parameters have identical images under its witness and $A$. Therefore (4) also holds for $U_b$ at each of its nodes. The tail of $a$ belongs to this tree, and $U_b$ has disagreements. Indeed otherwise $a$ would be recoverable in $M$, in violation of [03](03-one-step-obstruction.md). Here $b,A(b)$ can be used as ordinal parameters.

## The first split above a given marker

Fix $b$ and write $U_b=R$. Let $m$ be the least larger output at any argument of $R$, attained at $\delta$ by $g(\delta)=m$. A witnessing $B$ sends the disagreement to one with larger output $g(m)=q(m)<r(m)$. Consequently (4) gives

$$
                      A(m)\le g(m)=q(m)\le A(m).
$$

So $A$ and $g$ agree through $m$, and $m=A(\delta)$. At every input from $b$ up to but excluding $\delta$ the true value is minimal, since any lower competitor would have given a smaller larger output.

In fact **no earlier disagreement is possible**, and there is no higher alternative at $\delta$. Otherwise take a first disagreement of a prefix from $R$ with $a$, at an input $\xi\le\delta$ with larger alternative $y=g(\xi)>A(\xi)$. This use of a first disagreement is legitimate even if the prefix has no unbounded continuation in $R$. We have $y\ge m$. Equality would imply agreement of $g$ and $a$ through $m$, since $g(m)=q(m)=A(m)$. So $y>m$. Also $y>q(m)$. If $y\le q(m)$, then $q^\omega(y)=q^\omega(m)<\mu$ is a common fixed point of $g,A$ above the disagreement, which is impossible. Here $q^\omega(t)=\sup_n q^n(t)$.

Take a witness $B$ for this alternative. Since $g$ agrees with $a$ below $\xi$, we have $B(a)|y=B(g)|y=q|y$. Minimality of $a$ at every argument in $[b,\xi)$ implies minimality of $q$ in $B(R)$ on $[A(b),y)$. Yet $A(R)$ has a value at $m=A(\delta)$ strictly below $q(m)$, by applying $A$ to the lower choice at $\delta$. Both coordinates are below $y$. This contradicts (4).

Thus $\delta$ is the first disagreement in $R$. At that input there is just one lower value $k<m$, since two lower values would violate the definition of $m$. The only upper value is $m$.

Finally **the lower node at $\delta$ cannot extend in $R$ to input $m$**. Suppose $(\gamma,z)$ extended it with $\gamma\ge m$, and let $B$ witness the pair. Then $B(R)$ has a disagreement at $k=B(\delta)<m$, with both outputs at most $B(m)\le z$. By (4) this is also a disagreement in $A(R)$, whose first disagreement input is $A(\delta)=m$. Contradiction.

## What this does and does not identify

At every such first split the actual branch takes the larger value. The same argument works with no marker. If another cofinal branch first differs from $a$ at $\beta$, there must be unboundedly many earlier splits along $a$ below $\beta$, or the last assertion applied to a sufficiently late marker would preclude that branch. The tree still has cofinally many full splits along $a$ by the tree lemma in [40](../main/40-full-splitting.md). An unbounded set of earlier splits does not by itself decide an endpoint at a limit stage. The argument does not yet recover $a$ in $M$.
