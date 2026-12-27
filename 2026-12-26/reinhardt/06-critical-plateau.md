# 6. Escape of histories and the exceptional critical color

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

These are consequences of ZFR. The first assertion also follows by the local-minimum argument in [the independent rank Berkeley note](../rank-berkeley/01-first-unbounded.md), with a corresponding restriction to maps whose critical orbit is cofinal in $\lambda$. The history proof gives extra information about the color function.

## The plateau calculation

Use the single history of [note 5](05-fixed-histories.md). More generally let $r:\nu\to\nu$ be an ordinal-labeling function. Assume the witness $t$ at $\eta$ fixes $r\restriction(\eta+1)$ as an object. Suppose

$$
 \forall\alpha<r(\eta)\quad\exists\xi<\eta\quad r(\xi)\ge\alpha .
 \tag{1}
$$

The identity function works. A second example is the last stage at which an ordinal belongs to the successive derivatives of a class of regular cardinals, taking zero elsewhere and retaining at successor stages only those points below which the preceding derivative is cofinal. In that example use only stages through the first failure or through a fixed length, and choose the parameter function accordingly. Assume that $r$ has unbounded range, that $\nu$ is regular in the ambient universe, and that $\lambda<\nu$.

Let $d<\lambda$ be the least color for which the ranks of the points of that color are unbounded in $\nu$. For $b<d$ put

$$
 B_b=\sup\{r(\xi)+1:\xi<\nu,\ c(\xi)=b\},\qquad B=\sup_{b<d} B_b.
$$

All these bounds are below $\nu$. For every sufficiently large $\eta$ the same suprema are obtained over $\xi<\eta$. Indeed for every realized pair of a smaller color and rank take its first occurrence. The set of such pairs injects into $d\times B$, of well-ordered cardinality below $\nu$. Regularity suffices and no choice is needed.

Take such an $\eta$ of color $d$, with $r(\eta)>B$. A witnessing $t$ fixes $r(\eta)$ and each $B_b$, since $b<\operatorname{crit}t=d$. It satisfies

$$
 t^n(B)=\sup\{r(\xi)+1:\xi<\eta,\ c(\xi)<t^n(d)\}\quad(n<\omega).
$$

The union of these sets of rank values covers every earlier point. By (1) and $t^n(B)<r(\eta)$, this implies

$$
                  \sup_{n<\omega}t^n(B)=r(\eta).
$$

In particular $t(B)>B$, so the supremum $B$ of the fixed ordinals $B_b$ is not attained. Its cofinality is exactly $d$: it is at most $d$, and if smaller, a cofinal subsequence of the $B_b$'s of length less than $d$ would force $t(B)=B$ by continuity. Thus

$$
 \operatorname{cf}B=d,\qquad
 \operatorname{cf}r(\eta)=\omega,\qquad
 r(\eta)=\text{the first fixed point of }t\text{ above }B.
$$

The identity example shows that all sufficiently late occurrences of the least unbounded color have cofinality $\omega$. The derivative example does not remove this obstruction: although the points themselves may be regular, their derivative ranks can have cofinality $\omega$.

## Local clocks below the first escape

Let $\mathcal J$ consist of elementary self-maps of ranks at limit cardinal heights above $\lambda$, fixing $\lambda$, with critical point below $\lambda$ and critical orbit cofinal in $\lambda$. This class is closed under powers at a common height. It admits arbitrarily high maps by the genuine global $j$, restricting to fixed limit cardinals. Let $h$ be its first unbounded image point and take the common low restriction $s$ of a family of escaping maps $e$ with unbounded $e(h)$. Write $\sigma=\operatorname{cf}h$. Existence and

$$
 s[h]\subseteq h,\qquad \omega<\operatorname{crit}s\le\sigma,
 \qquad B(x)=\sup_{t\in\mathcal J}(t(x)+1)<h\quad (x<h)
$$

are as in the first section of the rank Berkeley note cited above.

Now use a local pure recursion. For $\eta\ge\lambda$, let $\Gamma_\eta$ be the first limit cardinal above $\eta+\omega$. Define $c(\eta)$ by the minimum critical point among maps of $\mathcal J$ of domain $V_{\Gamma_\eta}$ fixing $\eta$ and the preceding history $c\restriction[\lambda,\eta)$. Existence is by finite-parameter stabilization as in note 5, since each prefix is defined purely from $\lambda,\eta$. There are limit cardinals cofinal in $h$, so all calculations below $h$ are absolute to the domains of the escaping maps. If $c_h=c\restriction[\lambda,h)$, we have

$$
                       e(c_h)\restriction[\lambda,h)=c_h .
$$

Define the least color threshold

$$
 D=\min\{a\le\lambda:\{\xi\in[\lambda,h):c(\xi)<a\}
                                        \text{ is unbounded in }h\}.
$$

It cannot be a successor $d+1$. Otherwise bound all occurrences of smaller colors by $B_*<h$, using the exact supremum of the earlier positions plus one. At any sufficiently late occurrence $\eta$ of $d$, the same argument as for the plateau yields $\sup_nt^n(B_*)=\eta$ for a witnessing $t$. This contradicts $B(B_*)<h$, since the finite powers are members of $\mathcal J$.

Because $D$ is a limit, $\operatorname{cf}D=\operatorname{cf}h$. The nondecreasing sequence of suprema of positions with colors below $a$, for $a<D$, is cofinal in $h$ and is pointwise bounded below $h$. In particular $D<\lambda$, since $\operatorname{cf}\lambda=\omega$.

Finally $s[D]\subseteq D$. Indeed, for $a<D$ take an upper bound $x<h$ on all positions with colors below $a$. Its image under any realizing $e$ is $s(x)<h$, and the image history still agrees through $h$. Thus $s(x)$ bounds all positions below $h$ of color less than $s(a)$. This proves the inclusion. Since the critical orbit of $s$ is cofinal in $\lambda$, we conclude

$$
                 D\le\operatorname{crit}s\le\sigma=\operatorname{cf}D\le D .
$$

All four quantities coincide.

## What this leaves open

The least threshold may be precisely the critical point of every escaping restriction. This does not imply that it is the critical point of the original global embedding. In fact the terminal-height argument in the rank Berkeley note shows that the latter must be strictly larger. In the version where the admissible maps must additionally have critical point above $b<\lambda$, the same arguments give a new escape height and a new cofinality strictly between $b$ and $\lambda$. The threshold rises under that change. No uniform equality of these heights follows.
