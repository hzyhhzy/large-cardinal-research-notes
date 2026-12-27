# 12. Local colors at arbitrary Mahlo ranks

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is a constraint on ZFR, using [the local color](11-preserved-local-colors.md). It does not give a contradiction. The roles of external cofinality and cofinality in a model with Choice differ here.

## A local calculation

Keep $\lambda,\mu,\mathcal F,X,G,\Gamma$ and $W_{m,\eta}$ from [11](11-preserved-local-colors.md). For each $\eta$ and all sufficiently large $m$, choose one $B\in W_{m,\eta}$ differing from $A_m$ at $c=c_{m,\eta}$. The choice is used for only one $m,\eta$ at a time. By note 11,

* $B,A_m$ fix $\eta,\lambda,\mu,\mathcal F,\Gamma\restriction\eta$.
* They agree pointwise on $X$ and on the ordinal segment $c$. They have different values at every point of $[c,\mu)$.
* $c_{m,\eta}$ is eventually nondecreasing in $m$ with supremum $\Gamma(\eta)$.

In particular, every $y<\mu$ uniquely specified in $V_{G(\eta)}$ using the displayed fixed inputs, a finite tuple from $X$, and any finite tuple of ordinals below $\Gamma(\eta)$, is strictly below $\Gamma(\eta)$. Take $m$ sufficiently large for the last tuple to be below $c$. Each of the other movable inputs has the same image under both maps, which suffices for the unique output to have the same image.

We use subsets $S$ of the uncountable regular cardinals with a fixed local definition. This means that $S\cap(\eta+1)$ is uniformly computed over $V_{G(\eta)}$ from the displayed fixed inputs, without a parameter that depends on our choice of $m,B$. It will be enough to use pure definitions with $\eta$ alone. Define

$$
 S^0=S,\qquad
 S^{a+1}=\{\rho\in S^a:\rho>a,\ S^a\cap\rho
                       \text{ stationary in }\rho\},
$$

and at limit $b$ take the intersection through earlier stages, restricted to $\rho\ge b$. Write

$$
 r_S(\rho)=\max\{a\le\rho:\rho\in S^a\},\qquad
 D(S)=\{\rho\in S:r_S(\rho)=\rho\}.
$$

Each calculation through a stage $\le\eta$ at an argument $\le\eta$ is local. In fact the recursion tables on pairs of ordinals and all the club tests fit in the available margin. If $a<r_S(\eta)$, there are stationarily many $\rho<\eta$ in $S$ with $r_S(\rho)\ge a$.

The [rank Berkeley Mahlo argument](../../2026-12-25/Rank-Berkeley-Mahlo.md) gives unboundedly many $\eta$ with $r_S(\eta)=\eta$ for $S$ the class of uncountable regulars, and for each of its finitely iterated diagonal derivatives. The extra bounds in the recursion have no effect at stages through the argument in that proof. Rank Berkeley follows here directly by restricting a sufficiently late $A_m$ fixing the requested height, since their critical points are cofinal in $\lambda$. The following statement only requires that $r_S$ have unbounded range.

## The first color of unbounded rank

Let $d=d(S)$ be the least color for which the ranks $r_S(\rho)$ at $\rho\in S$ of that color are unbounded in the ordinals. There is one because the colors are indexed by a set. All bounds and the recursions on bounded sets here are available in ZFR with its class predicate. Choose $b$ strictly bounding the ranks of all occurrences in $S$ of colors below $d$.

**Proposition.** At every $\eta\in S$ with $\Gamma(\eta)=d$ and $r=r_S(\eta)>b+1$, all earlier $S$-ranks are below $r$, and

$$
 \begin{split}
 r\text{ is a limit},\qquad
 &\liminf_{\substack{\rho\in S\cap\eta\\r_S(\rho)\to r}}
                                        \Gamma(\rho)=\mu,\\
 \operatorname{cf}^{\mathrm{HOD}_j}(r)&=\mu,\qquad
 \operatorname{cf}^V(r)=\omega.
 \end{split}
$$

In particular $r<\eta$.

Indeed if some earlier $S$-rank reached $r$, the first such argument, hence its color, would have a local definition from the fixed inputs. That color is at least $d$, which is impossible. The same proof works at a successor $r$, using its predecessor and the fact that an earlier rank reaches that predecessor. If the liminf in the display were smaller than $\mu$, its local definition would give the same contradiction since every rank above $b$ has color at least $d$.

For $i<\mu$ the ordinals

$$
 v(i)=\sup\{r_S(\rho)+1:\rho\in S\cap\eta,\ \Gamma(\rho)\le i\}
$$

are below $r$, are nondecreasing and have supremum $r$. Thus the two cofinalities of $r$ equal the corresponding cofinalities of $\mu$. For the reverse inequality, take the first $i$ with $v(i)$ exceeding each entry of any proposed cofinal sequence. The table belongs to $\mathrm{HOD}_j$, where $\mu$ is regular by [note 1](01-iterated-cut.md). In $V$ the cofinality of $\mu$ is $\omega$. Directly, if it were larger, a simultaneous countable iteration of $A_m,B$ from any seed above $c$ below $\mu$, increasing strictly at each step, would yield a common fixed point there. This contradicts their disagreement on the whole interval. This argument only uses the two maps already chosen, and needs no dependent choice.

## Strict increase along diagonal levels

It follows that

$$
                           d(D(S))>d(S)
$$

whenever $r_{D(S)}$ has unbounded range. Indeed a color below $d(S)$ cannot occur at arbitrarily high diagonal points, and the proposition excludes $d(S)$ at all sufficiently high such points. Thus the successive finite diagonal derivatives of the regulars give a strictly increasing sequence of colors below $\mu$. The sequence is bounded there by regularity in $\mathrm{HOD}_j$.

Another description exposes a limitation. Let $d_a$ be the least color occurring at unboundedly many points of $S^a$. Then the $d_a$ form a nondecreasing class function eventually equal to $d(S)$. Each lower color has bounded ranks, and a single bound works for all of them. For any $a$,

$$
                   a<d_{a+1}\quad\Longrightarrow\quad
                   d_a<d_{a+1}.
$$

To prove this take a sufficiently large $\eta\in S^{a+1}$ of color $d_{a+1}$ past the bound on the smaller colors of $S^a$. There is a least color unbounded in $S^a\cap\eta$ by regularity of $\eta>\mu$. It is at least $d_a$ and is locally defined from the extra parameter $a$, hence strictly below $d_{a+1}$. The same proof works whenever $a$ itself is locally definable from parameters on which the two maps agree.

The inequality does not justify induction giving $d_a\ge a$ through $\mu$. At $a=d_a=d_{a+1}$ the parameter $a$ lies outside the segment of agreement. Nor can an arbitrary stationary subset of the regular cardinals be assumed to reflect at one of its own members. Both issues matter for a proposed contradiction from the sequence of colors.
