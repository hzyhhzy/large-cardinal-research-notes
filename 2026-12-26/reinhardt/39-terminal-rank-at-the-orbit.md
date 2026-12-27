# 39. An orbit-dependent derivative threshold and an exact terminal rank

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work under ZFR with [36](36-locally-checked-prefix-tree.md), [37](37-pruning-and-simultaneous-reflection.md) and [38](38-absolute-derivatives-and-jumps.md). We use the comparison at absolute stages below $\mu^2$, with indices $\mu\cdot\alpha+\gamma$ coded by $(\alpha,\gamma)$. The following is a necessary condition on the tree $U$. An apparent disagreement with the genuine map has a very precise last stage in the derivative hierarchy.

## The first sufficiently persistent lower alternative

For an ordinal action $f$ of a root and $\xi<\mu$ let

$$
             \chi_f(\xi)=\sup_{n<\omega}f^n(\xi),\qquad
             \tau_f(\xi)=\mu\cdot \chi_f(\xi).
$$

These are ordinary iterates. The orbits are bounded in $\mu$ by the common square. Define

$$
 \beta=\min\{\xi<\mu:\exists u<a(\xi)\
                              (\xi,u)\in U_{\tau_a(\xi)}\},
 \qquad M=A(\beta),\quad \eta=\chi_a(\beta),\quad \tau=\mu\cdot\eta .
$$

The minimum exists since the final pruned tree $L\in\mathrm{HOD}_{q,s}$ cannot have $a$ pointwise minimal everywhere by 03. Fix a lower node $p=(\beta,K)$ in $U_\tau$. In particular $M>\beta$.

We have $A[\beta]\subseteq\beta$. In fact suppose $\xi<\beta$ and $A(\xi)\ge\beta$. Then $\chi_a(\xi)=\eta$, by monotonicity and the two interlacing orbits. The witness $h$ for the prefix through $p$ therefore has $h(\xi)\ge A(\xi)$ by minimality. Equality implies agreement at $A(\xi)$ by the common square, an impossibility.

Strict inequality implies $h(\xi)>A^2(\xi)\ge M$ by the separation of orbits in 34, also impossible. Consequently $\beta$ is a limit of uncountable cofinality as otherwise $A(\beta)=\beta$. In the target, $q[M]\subseteq M$ and $\operatorname{cf}^V M>\omega$, whence

$$
           \chi_q(z)<M\quad (z<M),\qquad
           \chi_q(M)=\eta,\qquad A(\eta)=\eta .
$$

Here $q|\mu=A(a)$, and $A(\eta)=\eta$ follows by countable continuity. By elementarity, $M$ is the first input with a lower alternative to $q$ in the derivative of $A(U)$ at the input-dependent threshold $\tau_q$.

## The low part at stage $\mu\cdot M$

At any fixed input there is at most one output below $M$ in $U_{\mu\cdot M}$. For suppose $v<y<M$ are two such outputs at input $\xi$. Take $w=(\xi,y)$. Since $i=\mu\cdot\chi_q(y)$ satisfies $3\cdot i+1<\mu\cdot M$, extend $w$ to $t\in U_{3\cdot i+1}$ beyond the code coordinates of $i$ and $y$. Then $B_t$ carries the two choices to choices at $y$, with upper output $q(y)$, below $r_t$. Their derivative stage $B_t(\mu\cdot M)$ is at least $\mu\cdot M$. By absolute comparison at $i$, the lower output occurs in $\partial^i(AU)$. This contradicts the preceding minimality at $M$.

Thus $p$ gives the unique value below $M$ at $\beta$, and it first disagrees with $a$ at $\beta$. Indeed through all earlier inputs the true values are below $\beta$.

## Why the terminal rank is exact

There is **no extension of $p$ in $U_\tau$ through input $\eta$**. In particular

$$
                            p\in U_\tau\setminus U_{\tau+1}.
$$

Suppose $v\in U_\tau$ were such an extension. Fix a sufficiently high witness $B_v$ with ordinal action $g$. We compare the following question at each $\xi\le M$:

$$
          \exists u<q(\xi)\quad
             (\xi,u)\in\partial^{\mu\cdot\chi_q(\xi)}(R).
                                                                    \tag{1}
$$

For $R=A(U)$ the first positive answer is at $M$. For $R=B_v(U)$ the answers are identical through $M$.

For $\xi<M$, this follows directly from absolute comparison at $i=\mu\cdot\chi_q(\xi)$, since $3\cdot i+1<\tau$, its code is below $r_v$, and $q(\xi)<M$. For $\xi=M$ use the cofinal indices $i=\mu\cdot\gamma$, $\gamma<\eta$, whose codes are all below $r_v$. For each separately, extend $v$ to a node $t\in U_{3\cdot i+1}$ of sufficiently large input. The result at $i$ for $B_t(U)$ is the same as that for $B_v(U)$ on the part bounded by $r_v$, by the coding of the derivative table. Compare with $A(U)$ at $i$ and take intersections. This works **at each pair** $(M,u)$ for $u<q(M)<\eta$, so there is no interchange of an existential quantifier with an intersection.

But the first positive answer for $B_v(U)$ belongs to $\operatorname{ran}B_v$, since all the parameters of (1) do. In particular $q|\mu=B_v(g)$. Thus $M$ belongs to the ranges of both $A$ and $B_v$. They agree at $M$, since both take it to $q(M)$. This forces agreement at $\beta$, a contradiction.

The use of $\mu\cdot\eta$ was deliberate. At the limit it has a cofinal family of indices with **all code coordinates bounded by $\eta$**. The argument in this form does not extend to $\mu\cdot(\eta+1)$.

## A common earlier input for all finite approximations

For $n<\omega$ let $S_n$ consist of $\xi<\beta$ admitting a larger alternative to $a$ first at $\xi$ in $U_{\mu\cdot A^n(\beta)}$. Equivalently the larger node at $\xi$ has the true open prefix. Then

$$
                          K\in\bigcap_{n<\omega} A(S_n).
$$

Indeed for fixed $n$ let $i=\mu\cdot A^{n+1}(\beta)$. Extend $p$ to $t\in U_{3\cdot i+1}$ through input above $M$ and the components of $i$. The branch $B_t(a)$ of $B_t(U)$ is present in all its derivatives. It agrees with $q$ below $K$, and $B_t(a)(K)=B_t(M)>q(K)$. Its prefix through $K$ is visible below $r_t$. The absolute comparison at $i$ thus gives the assertion. By elementarity $\bigcap_n S_n\ne\varnothing$, since the sequence is a set and the natural numbers are fixed. This is the common-input observation of the main series.

For $n\ge1$ any such larger endpoint $y$ is above $\eta$. It is at least $M$ by uniqueness below $M$. Equality would force agreement at $M$ by the common square. If $M<y\le\eta$, the successive $q$-orbits of $M$ and $y$ have the same supremum, giving a common fixed point of the two actions and contradicting the split.

A common input does not immediately give a common endpoint, nor does the presence of a node at every smaller derivative stage give an extension at the limiting stage. The exact terminal rank above exhibits this second difficulty explicitly.
