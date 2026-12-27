# 38. Absolute derivative stages and forced jumps at the cut

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Continue under ZFR with [36](36-locally-checked-prefix-tree.md) and [37](37-pruning-and-simultaneous-reflection.md). Write $U_i=\partial^iU$, with intersections at limits. The first input where a smaller alternative to the true action survives in $U_i$ will be denoted by $\delta_i$. The main conclusion is

$$
                              \delta_\mu<\delta_{\mu+1}.
$$

The same jump is forced at $\mu^2$ and other lengths with suitable common index codes. These jumps do not yet contradict the boundedness of all the $\delta_i$'s.

## Uniform local comparison at absolute stages

First take $i<\mu$. For any $t\in U_{2\cdot i}$ with $r_t>i$,

$$
            \big(\partial^i(B_tU)\big)|r_t
                    =\big(\partial^i(AU)\big)|r_t.                \tag{1}
$$

The products on the left of the indices are ordinal products. The index on the two sides of (1) is the **same ordinal** $i$. In general $B_t(U_i)$ is the derivative at $B_t(i)$, not at $i$.

The source table $(j,u)\mapsto[u\in U_j]$ for all $j<\mu$ is a relation on finitely many copies of $\mu$ in $H$. Consequently, by the coding in 36, its target restriction to $r_t$ is unchanged under replacing the witness by one at a node extending $t$. This includes the membership of $x\in\partial^i(B_tU)$ for every node $x$ bounded by $r_t$. The same bounded coding works for the graphs of ordinal witness functions on these tables.

Prove (1) by induction. The case $0$ is (4) of 36. Limits follow by intersection.

For the successor step, let $t\in U_{2\cdot i+2}$, $r_t>i+1$. For the forward direction suppose $x\in\partial^{i+1}(B_tU)$ is bounded by $r_t$. Given $\gamma>r_t$, choose $m>\gamma$ bounding an extension output at input $\gamma$ for each source pair

$$
              j<r_t,\qquad u\in U_{j+1}|r_t ,
$$

using extensions in $U_j$. This bound exists by regularity of $\mu$ in $M$. Extend $t$ to $t'$ in $U_{2\cdot i}$ through an input larger than $m$. In the image of the table under $B_{t'}$, $x$ still belongs to stage $i+1$, by bounded coding. As $B_{t'}(r_t)=r_t$, the transported bound supplies an extension at input $B_{t'}(\gamma)\ge\gamma$ in stage $i$ with output below $B_{t'}(m)<r_{t'}$. By induction this is an extension in $\partial^i(AU)$. Varying $\gamma$ gives the result.

For the reverse, suppose $x\in\partial^{i+1}(AU)|r_t$ but $x\notin\partial^{i+1}(B_tU)$. For all $j<r_t$ and source nodes $u$ bounded by $r_t$ which fail at stage $j+1$, take bounds beyond which there is no extension in $U_j$. The least such bounds have a common upper bound $m<\mu$ by the same regularity. Take $t'$ extending $t$ in $U_{2\cdot i+1}$ through an input larger than $m$.

In the transported table $x$ still fails at $i+1$. Its **least killing input** in that table is now below $r_{t'}$, so remains fixed under all further extensions, by bounded coding of the graph of the killing-input function. Take an extension $x'$ in $\partial^i(AU)$ through that input. Extend $t'$ to $t''\in U_{2\cdot i}$ through an input above both coordinates of $x'$. The induction hypothesis puts $x'$ in $\partial^i(B_{t''}U)$, contradicting the preserved killing input. This proves (1).

## The cut

Every $U_i$ is a tree in $M$ containing all true nodes. The $\delta_i$'s exist: if there were no smaller alternative the true value at every input would be the minimum, contradicting [03](03-one-step-obstruction.md). They are nondecreasing, and bounded by the corresponding input for $L$ in 37.

Let $m$ be the least larger output of a disagreement in $U_\mu$. Choose $k<\mu$ such that

$$
                       U_k|(m+1)=U_\mu|(m+1).                     \tag{2}
$$

This uses regularity of $\mu$ in $M$, since only boundedly many pairs are being compared. In particular $m$ is already the least larger output in $U_k$.

Take a pair at $\delta$ realizing that larger output, with upper node $u=(\delta,m)$. Extend $u$ to a node $t\in U_{2\cdot A(k)}$ through an input larger than $A(k),m$. This is possible since $2\cdot A(k)+1<\mu$. The images of both choices are in $\partial^\mu(B_tU)$ since $B_t(\mu)=\mu$. They are visible below $r_t$, as both outputs are at most $B_t(m)=q(m)$. By (1) at $A(k)$, they occur in $A(U_k)$.

Thus $A(m)\le q(m)\le A(m)$, giving $m=A(\delta)$ by agreement through $m$. Also $\delta=\delta_\mu$, and the true action is minimal in $U_k$ below $\delta$. There is a unique lower value $K<m$ in $U_\mu$ at $\delta$. Its node agrees with $a$ below $\delta$, by minimality of $m$. We have $q(K)<m$ by the common-square separation in 34.

Assume towards a contradiction that $\delta_{\mu+1}=\delta$. Then the lower node survives in $U_{\mu+1}$. Extend it to $v\in U_\mu$ through an input larger than $m,A^2(k)$. For any witness at $v$ or an extension of $v$, the values

$$
                        d(K),\quad d(A(k)),\qquad d=B_v(a)
$$

are already fixed. Indeed $K=B_v(\delta)$, $d(K)=B_v(m)$ and

$$
                 d(A(k))\le d(B_v(A(k)))=B_v(A^2(k))<r_v .
$$

The graph of $a$ belongs to $H$, so bounded coding gives the assertion. In particular $d$ and $q$ agree below $K$ and $d(K)>q(K)$.

Choose $j<\mu$ with $j\ge k$ and $A(j)>2\cdot d(A(k))$. Extend $v$ to $t\in U_{2\cdot A(j)}$ through an input above $A(j)$. The branch $B_t(a)$ lies in every derivative of $B_tU$, and by (1) at $A(j)$ its prefix through $\max(K,A(k))$ occurs in $A(U_j)$. This prefix agrees with $d$ on those coordinates, by the preceding bounds.

By elementarity of $A$, there is a node $w\in U_j$ whose prefix $g$ through $\max(\xi,k)$ satisfies

$$
 \xi<\delta,\qquad g|\xi=a|\xi,\qquad y=g(\xi)>A(\xi),\qquad
                                      2\cdot g(k)<j .             \tag{3}
$$

Here the target input was $K<A(\delta)$, and the strict inequality on $j$ used the fixed value $d(A(k))$.

Since $w\in U_k$, $y\ge m$. Equality is impossible by the common square and agreement at $m$. In fact $y>q(m)$, by the common-orbit argument of 36. For a witness $B_w$, $B_w(a)|y=q|y$, and hence in $B_w(U_k)$ this $q$-branch is minimal below $y$. But (3) allows (1) to be applied at $g(k)$, which is less than $r_w$. Thus

$$
                   B_w(U_k)|r_w=\partial^{g(k)}(AU)|r_w.
$$

The right side contains the lower choice $A(K)<q(m)$ at input $m$, since that choice lies in $A(U_\mu)=\partial^\mu(AU)$. This contradiction proves the asserted jump.

The intermediate extension $v$ and the order of choices are essential. Choosing $j$ before fixing the image of $a$ at $A(k)$ gives no bound on $g(k)$ in (3).

## Longer commonly indexed stages

For $\tau=\mu^2$ use the ordinary lexicographic wellorder on $\mu\times\mu$, so that all witnesses and $A$ fix $\tau$ and the indexing relation. Its cofinality in $M$ is $\mu$. The same proof works for a fixed wellorder on a subset of a finite power of $\mu$ if it belongs to $H$, is carried to itself by $A$ and the witnesses, and its order type $\tau$ satisfies $\operatorname{cf}^M\tau=\mu$ and $3\cdot i+3<\tau$ for every $i<\tau$.

Here are the details needed to use a longer index. Store the derivative table indexed by the codes of the ordinals below $\tau$. Modify (1) to use cost $c(i)=3\cdot i+1$, with all coordinates of the code for $i$ below $r_t$. The successor proof is unchanged, using bounds over all source codes with coordinates below $r_t$. At limits it is necessary to handle indices with some large coordinates. If $x$ fails at a limit on the $A$-side, take a failing earlier index $j$ and extend $t$ in $U_{c(j)}$ above its code coordinates. The membership at $i$ is stable by bounded coding, and comparison at $j$ suffices.

If $x$ instead fails at the limit on the $B_t$-side, use the source function assigning a code of the least earlier failure to each failed pair (limit index, node). First bound all the output coordinates on source inputs below $r_t$, by regularity in $M$. Extend $t$ beyond that bound in $U_{3\cdot i}$. The earlier failing code for $x$ is now within the new local bound. For every $j<i$ we have $c(j)\le 3\cdot i$, so comparison at that earlier stage gives the desired contradiction. All of this uses the same index codes on both target sides.

In the proof at the cut, use $\tau$ in place of $\mu$ as the iteration length and $c$ in place of $2\cdot{}$. Equation (2) follows from cofinality $\mu$ in $M$. To freeze $d(A(k))$ one freezes its **code**, taking the input of $v$ larger than $m$ and the finitely many $A^2$-images of the code coordinates of $k$. When transferring the prefix in (3), use all these code coordinates in addition to $\xi$, and use the fixed wellorder to express the cost comparison as an ordinal comparison. All input bounds in extensions refer to code coordinates, never to an ordinal input at least $\mu$. This proves $\delta_\tau<\delta_{\tau+1}$.

The common-index hypothesis matters. If the code relation itself has unrelated images, the target index at which one derivative fails need not denote the same ordinal on the other side. This proof does not give a jump at every ordinal of cofinality $\mu$ below $(\mu^+)^M$.
