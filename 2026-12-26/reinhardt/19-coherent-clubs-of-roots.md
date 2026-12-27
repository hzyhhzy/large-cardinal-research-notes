# 19. Coherent clubs from square roots and stationary fibres of the ordinal action

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work in ZFR. This gives a partial square sequence and a restriction on stationary reflection in one of the inner models. No conclusion about a full square principle in the ambient universe follows. Compare the bounded reconstruction and coherence in [the shift-colouring note](../main/21-shift-coloring.md) and the corresponding stationary-label calculation for I0 in [23](../main/23-stationary-spectrum.md). Here we use the domination obstruction for one step between two predicate HODs and the common square to compare orbits.

Fix $A=j$, $q=A\cdot A$, a fixed limit $\nu\ge\kappa_\omega(j)$, $X=V_{\nu+1}$, $s=A\restriction V_\nu$ and $\mu=\Theta_A(X)$. Write

$$
             H=\operatorname{HOD}_A,\qquad M=\operatorname{HOD}_{q,s}.
$$

By [notes 1](01-iterated-cut.md) and [14](14-all-iterates-and-inaccessibility.md), $M\subseteq H$, $\mu$ is strongly inaccessible in both and $V_\mu^M=V_\mu^H$. The nondefinability and domination results needed below are [notes 3](03-one-step-obstruction.md) and [13](13-ordinal-parameters-and-fibres.md).

Use any $\mathrm{OD}_{q,s}$ family $W$ of ordinal actions $g:\mu\to\mu$ containing $a=A\restriction\mu$, all realized by elementary maps fixing $\mu,\nu$, with the common low restriction $s$ and fixing the canonical system of partial surjections $\langle F_b:X\rightharpoonup b:b<\mu\rangle$ from note 1. For example take the actions of square roots of $q$ restricted to a sufficiently high fixed limit rank, as in [note 11](11-preserved-local-colors.md). One can require preservation of further fixed objects definable from $q,s$. Members of $W$ need not belong to $M$.

## Coherence at all cofinalities

Let

$$
 C_g=\{\alpha<\mu:\alpha\text{ is a nonzero limit and }g[\alpha]\subseteq\alpha\}.
$$

It is closed, and $C_a$ is a club of $\mu$ in $H$. In the square-root example all $C_g$ are unbounded even in the ambient universe. Indeed $g(g(\xi))=q(g(\xi))$. The successive iterates starting at $g(\xi)$ are therefore bounded below $\mu$ by regularity in $\mathrm{HOD}_q$, using $g(\xi)$ as a single ordinal parameter. If the orbit stops this gives a fixed point, and in the increasing case its supremum is fixed by countable continuity.

**Uniqueness below a closure point.** If $\alpha\in C_g\cap C_k$, then $g\restriction\alpha=k\restriction\alpha$. If $\operatorname{cf}^V\alpha=\omega$, countable continuity gives $g(\alpha)=k(\alpha)=\alpha$. If the cofinality is larger, start above any prescribed $\xi<\alpha$ and successively take an ordinal strictly above the preceding ordinal and both its images, remaining below $\alpha$. The countable supremum is a common fixed point below $\alpha$. In both cases the common action on $X$ and the surjection at any common fixed point force equality below it. In particular the proof does not require all closure points to be fixed.

Define

$$
 S=\{\alpha<\mu:\exists g\in W\quad \alpha\in\operatorname{acc}(C_g)\}.
$$

Here $\operatorname{acc}(C)$ denotes nonzero limit points. For $\alpha\in S$ put

$$
             u_\alpha=g\restriction\alpha,\qquad
             D_\alpha=C_g\cap\alpha
$$

using any witness for membership. Both are independent of the witness. The whole table of ordinal data belongs to $M$, by its definition from the allowed parameters. Each $D_\alpha$ is a club in $\alpha$, and

$$
   \xi\in\operatorname{acc}(D_\alpha)
     \ \Longrightarrow\
     \xi\in S,\quad D_\xi=D_\alpha\cap\xi,\quad
                         u_\xi=u_\alpha\restriction\xi .            \tag{1}
$$

These statements are absolute between the indicated models. The set $S$ is stationary in $M$ since it contains the club $\operatorname{acc}(C_a)$ in $H$.

## The unique thread

Call a club $D\subseteq\mu$ a thread if $D\cap\alpha=D_\alpha$ whenever $\alpha\in S\cap\operatorname{acc}(D)$. In $H$ the unique thread is $C_a$. For any thread $D$ there, its limit points and the limit points of $C_a$ meet cofinally, and their corresponding initial segments agree.

There is no thread in $M$. Otherwise $C_a$ belongs to $M$ by uniqueness in $H$. Then $a$ is recovered by taking the union of $u_\alpha$ over $\operatorname{acc}(C_a)$. This contradicts note 3. The support $S$ can be taken costationary in $M$ as well. To see this, in the initial definition of $W$ require the maps to preserve the partition from [note 7](07-eventual-stationarity.md), which is fixed by $A$ and definable from the limit predicate. Its piece at $\kappa=\operatorname{crit}A$ is stationary in $\mathrm{HOD}_q$ by that note, hence stationary also in $M$ by the small-parameter club argument of note 1. No member of that piece belongs to $S$, since it has cofinality $\omega$ and the maps all move its colour $\kappa$.

## Stationary fibres

For $b,\zeta<\mu$ put

$$
 S(b,\zeta)=\{\alpha\in S:b<\alpha,\ u_\alpha(b)=\zeta\},
 \qquad
 T_b=\{\zeta<\mu:M\models S(b,\zeta)\text{ is stationary in }\mu\}.
$$

The table is in $M$, and $a(b)\in T_b$ for all $b$ since $S(b,a(b))$ contains a final segment of $\operatorname{acc}(C_a)$. In fact $H$ sees every other fibre as nonstationary.

For every sufficiently large $b<\mu$, $T_b$ is unbounded in $\mu$. Otherwise the set of $b$ with bounded $T_b$ would be unbounded and definable in $M$. At any $\xi<\mu$, take its first member $b\ge\xi$ and use $\sup T_b+1$ as an upper bound for $a(\xi)$. This gives a function in $M$ dominating $a$ everywhere, contrary to note 13. Thus for each such $b$ there are $\mu$ disjoint stationary fibres in $M$, with only one surviving in $H$.

Two different fibres at the same $b$ do not reflect simultaneously at any point $\alpha\in S$ of uncountable cofinality in $M$. For $\alpha>b$, the club of limit points of $D_\alpha$ above $b$ lies entirely in the fibre at $u_\alpha(b)$ by (1). The case $\alpha\le b$ is immediate.

Every stationary fibre refines to a stationary fibre at each prescribed higher coordinate. This follows by pressing down the regressive function $\alpha\mapsto u_\alpha(b')$ on its tail above $b'>b$ in the ZFC model $M$. The value at $b'$ determines the one at $b$ by the common surjections. This gives a tree of stationary restrictions. The fact that its high levels have size $\mu$ matters for any proposed appeal to a tree property.

## Alternation for two roots

For a pair $g,k$ from the square-root family differing at some $b<\mu$, the two ranges of fixed points above $b$ are disjoint, by uniqueness below common fixed points. For $x\ge b$ set

$$
                  g^\omega(x)=\sup_{n<\omega}g^n(x)
$$

and likewise for $k$. Both are below $\mu$ as above. If $g(x)>k(x)$, then

$$
                           g(x)>k^\omega(x).
$$

Otherwise the common square and monotonicity of $q$ give

$$
       k^\omega(x)=\sup_n q^n(k(x))=\sup_n q^n(g(x))=g^\omega(x),
$$

a common fixed point. This also covers the case of equality with $k^\omega(x)$.

Finally any alternating iteration of the two maps from $b$ is cofinal in $\mu$. A bounded supremum would be fixed by both by countable continuity, or eventual constancy. One cannot bound all these iterates by one colour below $\mu$ on the assumption that each map separately has bounded orbits there. The regularity used to construct and compare threads belongs to the indicated inner models.
