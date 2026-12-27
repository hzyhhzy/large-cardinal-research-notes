# 10. Exact demands on roots

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Continue in ZFR, with $\kappa=\operatorname{crit}j$, $\lambda=\kappa_\omega(j)$, and notation as in [9](09-registered-roots.md).

## A synchronized Laver condition

Let $a:\kappa\to V$ be any set function, each of whose values $a(\xi)$ is fixed by $j$. In particular every function into $V_\kappa$ qualifies. For any prescribed finite list of set parameters $z$, the following holds for $U_j$-almost every $d<\kappa$ at arbitrarily high fixed limit heights $\eta$. There is an elementary $g:V_\eta\to V_\eta$ with

$$
 g\cdot g=j\restriction V_\eta,\qquad
 \operatorname{crit}g=d,\qquad g(d)=\kappa,\qquad
 g(z)=j(z),\qquad
 g(a\restriction d)=a .
$$

If $z$ contains an ordinal list pointwise fixed by $j$ of length less than $d$, it is pointwise fixed by $g$ as well.

Indeed, in the root lemma include $a,\kappa$ among the markers. Then

$$
    g(a\restriction d)=g(a)\restriction g(d)
           =j(a)\restriction\kappa=a .
$$

Here $j$ fixes all indices below $\kappa$ and all values by hypothesis. The measure-one argument for an arbitrary high bound is as in note 9, using an additional marker $T\in U_j$. For the quantifier “arbitrarily high” first take all $d$'s that fail it, and use Replacement in the class-predicate language to take a common upper bound on their least bounds. Equivalently, for a set $T\in U_j$ one can directly force a root with $d\in T$ at arbitrarily high heights, and the same boundedness argument gives the conclusion.

In particular, all the following hold simultaneously:

$$
     g(a\restriction d)(d)=a(d),\qquad
     g(a(d))=j(a)(\kappa),\qquad
     g(U_g)=U_j.
$$

For two functions as above simply take the list of both. The first equality permits $a(d)$ to have rank much larger than $d$.

## The first universal demand below $\kappa$

Fix any ordinal $\Gamma$ and a set $I$ of ordinals fixed by $j$, or of finite tuples of such ordinals. Use the natural well-order on the finite tuples by length and lexicographic order. Define $a:\kappa\to I$ recursively, assuming $I\ne\varnothing$. At stage $d$, given $b=a\restriction d$, test every $x\in I$ for the existence of arbitrarily high roots, with the prescribed parameters of the first section, such that

$$
   g(b)\restriction d=b,\qquad g(b)(d)=x .
$$

One may also impose the height bound $\Gamma$. If a target fails this test, let $a(d)$ be the least failing target. Otherwise use a fixed default in $I$. This construction is legitimate in the class-predicate language. It uses no well-order on the embeddings. The first section shows that for $U_j$-almost every $d$ **every** target passes. The corresponding fixed $b$ works for all targets. For finite lists of fixed target sets one may use products.

This modifies the [rank Berkeley prediction lemma](../../2026-12-25/obstructions/45-ordinal-laver-prediction.zh-CN.md) by requiring a common prescribed square, by giving a fixed target for the critical point and by obtaining the predictors for a set of full $U_j$-measure. It says nothing about simultaneous choices of witnessing roots.

The target collection $I$ may also be the entire **proper class** of fixed ordinals of $j$. At a failing stage there is a least failing ordinal, with each preceding initial segment a set. Total recursion on the set $\kappa$ in the class-predicate language is still legitimate. Thus for almost all $d$ there is one $b:d\to\operatorname{Fix}(j)$ such that every fixed ordinal is $g(b)(d)$ for a suitable root of the same square. With $\beta=\sup\operatorname{ran}b+1$, we have $j(\beta)=\beta$. The ordinals $g(\beta)$ for these roots are unbounded in the universe.

There is a second consequence for this construction. For such a $d$, the same $b$ predicts **all fixed ordinals of $Q=j\cdot j$** using roots of $Q$ at critical point $d$, with the transported prescribed marker $j(z)$. Given $x$ fixed by $Q$, choose $y>x$ fixed by $j$ and take an arbitrarily high root $g$ predicting $y$ at $d$. For the original predictor the following is a true assertion at any desired lower height bound $D$. For every $i<d$ and every fixed ordinal below $b(i)$, there is a witnessing root for that target with height above $D$, through the initial predictor $b\restriction i$. This follows from the least-failure rule, also in the default case. Bound the needed witnessing heights uniformly over this set of requirements by taking the supremum of their least possible heights plus one. For $g$ sufficiently high there is a bounded-rank certificate for this assertion using just a bounded graph of $j$. The graph is sent to the corresponding restriction of $Q$, since $g\cdot j=g\cdot(g\cdot g)=(g\cdot g)\cdot(g\cdot g)=Q$ on every relevant restriction. This last identity can equally be checked by applying $g$ to each bounded graph. The transported requirement includes $i=d<g(d)$ and the target $x<g(b)(d)$, and $g(b)\restriction d=b$. Hence $x$ has the desired root of $Q$ above $g(D)\ge D$. The bound $D$ was arbitrary. There is also a shortcut. Since $b$ has length $d<\kappa$ and is pointwise $j$-fixed, $j(b)=b$, so expanded-language elementarity gives the result directly.

For the special choice $I=\kappa$, this gives a function $b:d\to\kappa$ with $g(b)(d)$ hitting every ordinal below $\kappa$ while $g(d)=\kappa$. There is no contradiction merely from $b$ being bounded in $\kappa$. In fact the equation $g(b)\restriction d=b$ and the critical orbit condition force its entries in $[0,\kappa)$ to lie below $d$. Suprema of the images at the new argument $d$ need not be bounded below $\kappa$.

## An exact rooted coloring

Let $\langle t_\xi:\xi<\kappa\rangle$ be a strictly increasing sequence of fixed ordinals for $j$. For $d<\kappa$ let $a_d=\sup_{\xi<d}t_\xi$, and put $a_\kappa=\sup_{\xi<\kappa}t_\xi$. The synchronized demand gives

$$
         g(a_d)=a_\kappa
$$

for almost all $d<\kappa$ with $g$ a root of $j$ and $\operatorname{crit}g=d$. The common upper value need not be fixed by $j$. Indeed $\operatorname{cf}a_\kappa=\kappa$, so it cannot be fixed.

This has a first-escape consequence. There is a $d<\kappa$ for which a single $x$ has unbounded images among all roots of the same square $j$ of this critical point, with any initially prescribed finite tuple $z$ as above. Otherwise, at stage $\xi<\kappa$ choose a $j$-fixed ordinal $t_\xi>a_\xi$ strictly above every such root's possible image of $a_\xi$. This is an ordinal recursion in the predicate language. The preceding equality now gives $t_d>g(a_d)=a_\kappa>t_d$. In this argument the convention for an empty set of images is zero. One can start the recursion with $t_0$ above any preassigned bound. One may also prescribe $d$ to lie in a given $U_j$-large subset of $\kappa$, applying the bound only for indices in that subset. In particular, the set of escaping critical points belongs to $U_j$.

This last deduction forces escape even for roots that agree with $j$ on $z$. It does not prove escape above every chosen input, or that the input $x$ is independent of $d$. The case where the next $a_d$ is already the first escaping input for critical point $d$ is not bypassed by the recursion.
