# 37. Pruning the local tree and the obstruction at simultaneous closure points

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This note continues [36](36-locally-checked-prefix-tree.md) under ZFR. It isolates an obstruction to reversing a local inclusion. In particular it is not enough to check that the rank relation for the discarded nodes is well-founded. One also needs extensions meeting two specified clubs at the same time.

Use $H=\mathrm{HOD}_A,\ M=\mathrm{HOD}_{q,s}$ and the notation $U,T,D,r(y)$ of 36. The tree $U\in M$ is represented by pairs $(\xi,y)$ specifying a full prefix through $\xi$. The relation of one node extending another is recovered by the surjections $\mathcal F$ and $s$. At a node $t=(\xi,y)$ write $B_t$ for **any** sufficiently high witness from 36. No simultaneous choice of these maps is used. Put $r_t=r(y)$.

A bookkeeping observation is useful. For every relation $Z\in H$ on finitely many copies of $\mu$, $B_t(Z)|r_t$ is independent of the witness and remains unchanged at every node extending $t$. Indeed, $r_t$ is fixed by all the witnesses in question. Use the coding in (2) of 36, or an equivalent uniform coding with finitely many coordinates. A binary relation suffices for the tree calculations below.

## The part admitting arbitrarily long further extensions

For a tree $R$ let

$$
  \partial R=\{u\in R:\forall\gamma<\mu\ \exists v\in R\
       (v\text{ extends }u \text{ and has input at least }\gamma)\}.
$$

Iterate by intersections at limits until constant and write $L(R)$ for the result. This is the largest subtree admitting arbitrarily long further extensions at every node. Use strict extensions when required by increasing $\gamma$. The operation is absolute between the models here when they contain the tree, since the stabilization recursion and the checks at individual stages only use ordinals and the tree. It does not assert that every surviving node belongs to an actual cofinal branch.

Put $L=L(U)$. Then $L\in M$, and all true nodes belong to $L$.

**Local forward inclusion.** For each $t\in L$,

$$
                       B_t(L)|r_t\ \subseteq\ A(L)|r_t .           \tag{1}
$$

Take the union of the left sides over all $t\in L$. By (4) of 36 the union is in $A(U)$ in the sense of being a subtree. To see that it is pruned, take $x\in B_t(L)|r_t$ and an input bound $\gamma$ larger than $r_t$. In $M$, using regularity of $\mu$, find $m>\gamma$ such that each node of $L|r_t$ has an extension at input $\gamma$ with output less than $m$. Take $t'\in L$ extending $t$ with input above $m$. The bookkeeping observation gives $x\in B_{t'}(L)|r_t$. By transport $x$ has an extension in $B_{t'}(L)$ at input $B_{t'}(\gamma)\ge\gamma$ with output less than $B_{t'}(m)<r_{t'}$. Thus this extension is in the union. Maximality of $A(L)=L(A(U))$ now proves (1).

The same inclusion holds for the restriction $L_b$ to nodes through the true marker $b,A(b)$ at inputs at least $b$, at every $t\in L_b$. This follows by filtering (1), since the marker and the common prefix reconstruction parameters have identical images and both coordinates of the marker image are below $r_t$. The latter follows from $B_t(b)\le y$ and $B_t(A(b))=q(A(b))\le q(y)<r_t$.

## Local reflection of the pruning

There is a club $C\in M$ of $\mu$ such that

$$
               L|\beta=L_\beta(U|\beta)\qquad(\beta\in C),       \tag{2}
$$

where $L_\beta$ uses the height $\beta$ in place of $\mu$. We may take $C$ to consist of limit ordinals.

For a surviving node and a prescribed higher input, record one bound on an extension output. For a discarded node $u$, let $d(u)$ be the index $i$ at which $u\in\partial^i U\setminus\partial^{i+1}U$. Record a killing input $k(u)$ above the input of $u$ such that all extensions through $k(u)$ are discarded at indices strictly smaller than $d(u)$. These are ordinal definitions in $M$, and one can use the least choices. Take the club of limit closure points for the two functions, using a few ordinal arguments for a node. At such a point $\beta$ the surviving nodes below $\beta$ are still pruned. A discarded node cannot be in any pruned subtree of $U|\beta$, by taking one of least discard index in that subtree and extending it through its killing input. This proves (2) without assuming the ordinal values $d(u)$ are below $\mu$.

Suppose $t\in L$ has an extension $t'=(\beta,y')\in L$ with

$$
                    \beta\in C,\quad y'\in A(C),\quad
                                      \beta>r_t .                 \tag{3}
$$

Then the inclusion (1) at $t$ is an equality. Indeed $B_{t'}(\beta)=y'$. Apply $B_{t'}$ and $A$ to (2), using the indicated memberships. The restrictions of $B_{t'}(U)$ and $A(U)$ to $y'$ are equal by 36. Their local prunings agree as the prefix parameters have identical images. Restrict this equality to $r_t$ and use the bookkeeping observation. This argument also gives equality for $L_b$ at $t\in L_b$.

## A cofinal family of failures below the first larger output

Fix $b<\mu$. The tree $L_b\in M$ has disagreements by [03](03-one-step-obstruction.md), since it contains all true nodes from $b$ onwards. Let $m$ be the least larger disagreement output in $L_b$, attained at $\delta$. By (1), the minimum calculation in 36 still gives $m=A(\delta)$. Again $a$ is pointwise minimal on $[b,\delta)$, and there is a unique lower value $k<m$ at $\delta$. Its node agrees with $a$ below $\delta$ since any earlier disagreement would have both outputs below $m$.

Now take **any** $\alpha\in[b,\delta)$. Pass to $L_\alpha$, retaining both choices at $\delta$. Since $L$ is pruned there is an extension $v$ of the lower choice through input $m$. Write $g=B_v\restriction\mu$. Transferring the split at $\delta$ by (1) for this marker gives a split in $A(L_\alpha)$ at $k$ with lower output $g(k)=q(k)$ and upper output $g(m)$. Both are within the available bound $r_v$. Moreover $q(k)<m$, since $k=g(\delta)<A(\delta)=m$ and the common-square separation of the orbits gives $g^\omega(\delta)<m$, as in [34](34-inversions-of-root-disagreements.md).

The lower output at $k$ is that of the distinguished branch $A(a)=q|\mu$. By elementarity, in $L_\alpha$ there is a larger alternative to $a$ at some input below $\delta$. Going to its first disagreement yields a node $t=(\xi,y)$ with

$$
           \alpha<\xi<\delta,\qquad y>A(\xi),\qquad y>q(m).
$$

The last inequality follows exactly as in 36. The argument there excluding such an early jump uses the reverse of (1). More explicitly, $B_t(a)|y=q|y$, since the witnessing prefix agrees with $a$ below $\xi$. In $B_t(L_b)$ this $q$-branch is minimal at every input in $[A(b),y)$. In $A(L_b)$ it is not minimal at $m<y$, and the lower alternative there is below $q(m)<y$. Hence (1) is strict at $t$.

Consequently none of these early jumps has any extension as in (3). In particular there are cofinally many such $\xi<\delta$, even though the entire construction has the true branch. At an obstructed node, every further extension through a sufficiently high argument of $C$ must miss the corresponding target club $A(C)$.

The tree $U$ in 36 has the stronger local equality and its lower choice at its first split cannot be extended to the higher input. The pruned tree $L$ has all required extensions, with exactly the indicated obstruction to local equality. The two properties have not been established on a common tree.
