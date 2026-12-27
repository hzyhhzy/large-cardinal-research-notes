# 31. Moving the colour at a point closed under all bounded parameters

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work in ZFR, using [11](11-preserved-local-colors.md) and [25](25-stationary-copies-of-the-endpoint.md). The current application needs a closure condition on the source of a comparison. Its definition uses information from arbitrarily high ranks. The original rivals must still witness movement of a single low colour. The reindexing below does this. It does not settle the final descent.

## The local tests

Fix a limit ordinal $\tau>\mu+\omega$ and set $\nu=\tau+\omega$. Start with the original colour $\Gamma$ from note 11, taking zero up to $\tau$ and naming $\tau$ in the tests above $\tau$ as in 25. The only constant parameters needed here are $\lambda,\mu,\mathcal F,\tau$, all named as fixed. In particular none of the classes below is used to define $\Gamma$. Write $G(y)=\mu+\omega^2\cdot(y+1)$.

Here is one family of tests. A map

$$
 r:V_{G(u)}\longrightarrow V_{G(v)},\qquad \tau<u\le v,
$$

is elementary, fixes the constant parameters, sends $u$ to $v$ and $\Gamma\restriction u$ to $\Gamma\restriction v$, and has critical point below $\lambda$. Its tag is $f=r\restriction V_\tau$. All tags lie in a fixed set $X$, for instance $V_{\tau+\omega}$.

Use a parameter $F$, for now a bounded set of ordinals. Require $r$ to fix each member of $F$ and require

$$
 \xi>\max(\tau,\operatorname{rank}F),\qquad
 \sup_{n<\omega} r^n(\xi)<u .                                      \tag{1}
$$

The latter includes the requirement that every iterate is defined. Write $A_F(\xi,y)$ for the set of tags passing this test with $v<y$, and $A_F(\xi,\infty)$ when there is no bound on $v$. We use $\infty$ only as notation for an unbounded existential quantifier. All the sets of tags exist by Separation with $j$. The test is downward closed in $\xi$ in its allowed interval, and upward closed in the height bound $y$.

The argument works also for other uniform families of tests satisfying these two monotonicity conditions and the following two features.

1. For $y>\tau$ limit, tests with $v<y$ can be carried out absolutely inside $V_{G(y)}$ from the named parameters and $\Gamma\restriction y$. The uniform definition does not use $j$ separately.
2. All sufficiently late $A_m$ preserve the class of tests, with parameters transported. This follows here from preservation of the whole colour and the fixed constants by those true shifts.

The use of the letter $A$ for the sets of tags with two displayed arguments is separate from $A_m=j_m$. A finite list or a uniformly indexed set of testing rules can be handled at once by adding the rule index to the parameter. For example, any finite-iterate bound $r^n(\xi)<u$ can replace (1), or one can just ask for $u>\xi$. When computing the tests at height $y$, elementary maps are tested between the smaller ranks, with room for the necessary satisfaction relations.

## A class of closed points recognizable from its own prefixes

For brevity write $a_F=\max(\tau,\operatorname{rank}F)$. Define

$$
\begin{aligned}
 D_F&=\bigcap_{\xi>a_F} A_F(\xi,\infty),\\
 b_F&=\min\{\xi>a_F:A_F(\xi,\infty)\subseteq D_F\},\\
 C_F(y)&=\bigcap_{a_F<\xi<y} A_F(\xi,y),\\
 b_F(y)&=\min\{\xi\in(a_F,y):A_F(\xi,y)\subseteq C_F(y)\}
\end{aligned}
$$

where the last expression is left undefined if the set is empty. The first intersection is a Separation definition on $X$. For $b_F$, take a common bound on the least failing coordinates of all tags outside $D_F$ and use downward closure in $\xi$.

Let $E$ increasingly enumerate the limit ordinals $y>\nu$ such that for **every** allowed parameter $F\in V_y$,

$$
                        C_F(y)=D_F,\qquad b_F(y)=b_F.               \tag{2}
$$

These ordinals form a closed unbounded class. Here are the bounds needed for the claim.

* For each $F$ include $b_F$, and, for each $a_F<\xi<b_F$, the least possible $v$ witnessing a tag outside $D_F$ in $A_F(\xi,\infty)$.
* For each $F,\xi$ with $\xi>a_F$, and each $f\in D_F$, include the least possible $v$ witnessing $f\in A_F(\xi,\infty)$.

For each input height $\delta$, all these bounds with $F\in V_\delta$ and, in the second item, $\xi<\delta$, are bounded by a single ordinal by Replacement in the expanded language. Iterating strict upper bounds countably often above any starting height and taking the supremum yields a point satisfying (2). Indeed the second item implies $D_F\subseteq C_F(y)$, and the test at $b_F$ gives the reverse inclusion. The first item ensures exactness of the local minimum. Closedness at a limit of points satisfying (2) follows by using a sufficiently high earlier point for each $(F,\xi)$ and a single point high enough for the first item for that $F$. No choices of maps are made.

If $x=E(i)$, the rank $V_{G(x)}$ computes **the entire graph** $E\restriction(i+1)$ from $x,\Gamma\restriction x$ and the fixed constants. It first uses the local values at $x$ to recover the right sides of (2) for all $F\in V_x$. For each limit $y\in(\nu,x)$ it can now check (2) using the same right sides. This gives the preceding points and their order, and adjoining $x$ gives $i$ and the graph. The necessary families over $V_x$ and the ordinal sequences of length at most $x+1$ fit within the final margin in $G(x)$. In particular every rival from the original $W_{m,x}$ in the revised colour, as well as the corresponding true restriction, fixes this graph and $i$. It need not fix each individual parameter $F$.

## The comparison indexed by $i$

Put $K(i)=G(E(i))$. In the fork of note 25 use the input index $i>\nu$ with

$$
 i\le d(i)=\kappa<e(i)=L
$$

and require heights at least $K(\kappa),K(L)$, respectively. The two selfmaps fix the named constants, agree on $V_\nu$ and have critical point below $\lambda$. They carry the two objects

$$
              E\restriction(i+1),\qquad \Gamma\restriction E(i)
$$

to the corresponding objects at $\kappa,L$. Fixation of $\nu$ follows from $\tau$.

Such forks exist. To see this, test individual selfmaps on arbitrary sufficiently high ranks subject to the indicated parameter and transport conditions at the given input. Suppose the possible images at each input were bounded. Define a strictly increasing continuous sequence by starting above $\nu$, and at successor steps going strictly above every possible image of the preceding term as well as above that term itself. Use least such ordinals, through index $\lambda$. This definition is preserved by each sufficiently late $A_m$, since all the tests, $\Gamma$ and the definition of $E$ are preserved as classes. Each such true map admits restrictions at arbitrarily high fixed ranks, including above the needed $K$-values, so its action on every input is covered by the bound. At $c=\operatorname{crit}(A_m)$, if the sequence is $s$, we obtain $A_m(s(c))=s(A_m(c))\ge s(c+1)$, a contradiction. At an input with unbounded possible images the restrictions to $V_\nu$ range over a set, so some two maps with the same restriction disagree.

Minimize $L$. For every $i$ let $\mathcal J_i$ consist of the elementary selfmaps on $V_{K(i)}$ fixing $i$, the indicated objects at $i$ and the constant parameters, of critical point below $\lambda$. These exist by late true shifts. If $i<\kappa$, take $t\in\mathcal J_i$ of least critical point. The images $q=d(t),p=e(t)$ are in $\mathcal J_\kappa,\mathcal J_L$ and agree on $V_\nu$, by the fixed limit-rank restriction argument. If $p(\kappa)>\kappa$, their restrictions give a smaller fork at $\kappa$. If $p(\kappa)=\kappa$, then $p$ fixes the data for $\mathcal J_\kappa$ and its least critical point, which equals $\operatorname{crit}p$ by low agreement of $d,e$ and elementarity. This is impossible. When $i<\kappa$ the margin for computing the full set of maps at $K(\kappa)$ in the lower side follows by applying $d$ to the corresponding margin at $K(i)$, exactly as in 25.

Thus $i=\kappa$, and $d,e$ agree on all ordinals below $\kappa$ by restriction to shorter prefixes and minimality. The usual cofinal-map proof gives regularity. Indeed if $\xi=\operatorname{cf}(\kappa)<\kappa$, then $d(\xi)=\xi=e(\xi)$ and for a cofinal map from $\xi$ to $\kappa$ the image under $e$ has values below $\kappa$ on a cofinal subset of $\xi$. Use an increasing cofinal map to obtain the contradiction with $e(\kappa)=L$. In particular

$$
                       x=E(\kappa),\qquad \operatorname{cf}x=\kappa
$$

by continuity and strict increase.

## The moved ordinate

For $t\in\mathcal J_\kappa$ take $q=d\cdot t$ on $V_{K(\kappa)}$ and $p=e(t)$. These are in $\mathcal J_\kappa,\mathcal J_L$, respectively, and agree on $V_\nu$, by bounded transport as in 25. Minimality gives $p(\kappa)=\kappa$. Hence $p(x)=x$, because $p$ fixes the longer $E$-graph. Since $x<E(L)$, it follows that

$$
                   q(\Gamma(x))=p(\Gamma(x))=\Gamma(x).
$$

The map $d$ must move $\Gamma(x)$. Otherwise $q d=d t$ would force every member of $\mathcal J_\kappa$ to fix that colour. For sufficiently large $m$, $A_m$ fixes $\tau,x,\Gamma(x)$. Its original rival in $W_{m,x}$ at the first disagreement moves $\Gamma(x)$, by the common surjections as in 11. The local recognition of the $E$-graph shows that this rival belongs to $\mathcal J_\kappa$.

In summary, there is a lower map $d_0=d\restriction V_{G(x)}$ fixing $x$ and $\Gamma\restriction x$ with

$$
                      d_0(\Gamma(x))>\Gamma(x).                    \tag{3}
$$

For every bounded set $F\subseteq x$ **pointwise fixed by $d_0$** its tag $f=d_0\restriction V_\tau$ belongs to $C_F(x)=D_F$. Given any allowed $\xi<x$, countably iterating $d_0$ from sufficiently far above $\xi$ gives a fixed point $w<x$ strictly above $\sup_n d_0^n(\xi)$, by uncountable cofinality. Restriction to $V_{G(w)}$ witnesses the test. The set $F$ may be chosen after $d_0$ is obtained. This statement does not require $d_0(F)=F$.

## The unresolved boundary of a descent

For $F=\varnothing$ omit subscripts. Minimize $r(x)$ among the witnesses to $f\in A(x,\infty)$. Each moves $x$ by (3) and preservation of the colour prefix. By (2) and bounded definability,

$$
                    r(A(b,u))=A(r(b),v)\subseteq r(D)=C(r(x)).
$$

If $\sup_n r^n(r(b))<w<u$, then $r\restriction V_{G(w)}$ witnesses $f\in A(r(b),v)$, since $r(w)<v$. This would give a new witness to the test at $x$ with target below $r(x)$.

Consequently every minimizer for (1) must satisfy

$$
            u=\sup_n r^n(r(b))+1=\sup_n r^n(x)+1 .
$$

It then also satisfies $v=u$, by countable continuity and the successor operation. The strict inequality in (1) alone does **not** exclude this case. Restricting the permitted sources to limit ordinals produces an analogous issue with the first permitted source above the bound. Replacing (1) by a weak bound can put the supremum at the source itself. Neither version here proves inconsistency.
