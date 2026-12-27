# 50. Records at the first zero and the data of a profile

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

These deductions use [the paired seeds](../reinhardt/49-paired-seeds-and-true-tables.md) and [the first-zero recursion, §3](../reinhardt/61-first-zero-and-critical-image.md). They are conditional on the hypotheses in those drafts.

## 1. A record on a proper prefix

Use the single-row version. Write $g_X(a)$ for the least point of $[a,\lambda)$ missing from $X$, when one exists. Let $t$ have least rank among the rows for which $Q(t)$ contains a tail of $\lambda$, and let $a$ be its least tail start. Write $p\prec t$ for a proper rank restriction of the table $t$. All such rows have a zero at or above $a$. Put

$$
 B(t,a)=\sup_{p\prec t}\bigl(g_{Q(p)}(a)+1\bigr).
$$

The bounding observation in §1 of the first-zero note gives $B(t,a)<\lambda$. The restrictions are indexed by the height of $t$, and the function being bounded is ordinal-definable from the permitted parameters, $t$ and $a$.

For each $z>\max(a,B(t,a))$ below $\lambda$, take a witness from §3 of that note. Write $\kappa=e(c)$ and $h=e(d)$. Its prediction $s=s_e$ satisfies

$$
 a=h(\kappa)=e(\kappa),\qquad g_{s(t)}(a)=z,\qquad
 s(p)=Q(p)\quad(p\prec t).
$$

At the seed with second component $t$ we can use $a$ by supplying $\kappa$ as a source ordinal. The following test needs no separate reading of $z$ or $B(t,a)$. Require that the first zero of the current row from $a$ exist, be greater than $a$, and exceed the corresponding first zeros of all proper rank restrictions, all of which must exist. The test holds at $t$. For any true proper prefix $b$ of the same trace it therefore gives

$$
 a<g_{Q(b)}(a),\qquad
 g_{Q(p)}(a)<g_{Q(b)}(a)\quad(p\prec b).
$$

In particular the earlier rows must have a strict record of their own. The row at $b$ actually has a zero. The argument gives no reason that the record survives another shortening.

The zeros of $Q(b)$ are cofinal below $a$. In fact $h$ fixes $Q(b)=s(b)$ and $b$. Its zeros below $\kappa$ are cofinal there, since otherwise those zeros form a bounded set which $h$ fixes, and iterating would preclude all further zeros up to $\lambda$. Applying $h$ now gives the assertion at $a$.

There is a separate conclusion for small offsets. If $\delta<\eta$, take $z=a+\delta$ and any witness at that point. The test that the first zero is exactly $a+\delta$ uses the individual reading of $\delta$ from the paired-seed construction. Thus **for every** $\delta<\eta$ there is a proper prefix $b$ with $g_{Q(b)}(a)=a+\delta$. The witness and prefix need not be the same for two offsets.

## 2. Compressing the table

For a table $u$ on $V_r$ with values in $\mathcal P(\eta)$, group the values by the first rank at which they appear. For $\alpha<r$ form

$$
 L_\alpha=\operatorname{ran}(u|V_{\alpha+1})\setminus
                         \operatorname{ran}(u|V_\alpha).
$$

Discard empty layers. Code the resulting ordered partition $P(u)$ by its field and the binary relation on values comparing their first ranks. All codes lie in $V_{\eta+\omega}$, regardless of the original heights. At a shortest covering table $t$, every proper restriction $b$ has $P(b)$ a strict initial part of $P(t)$, since the restriction omits at least one value. The computation uses only the supplied table. The critical point of $h$ exceeds $\eta+\omega$, so it fixes all these codes individually.

Consequently a family of bounds below $\lambda$ assigned by one partial function in the allowed definability class to such codes has a common bound below $\lambda$. The same assertion for a family indexed by **full** tables of unbounded heights does not follow. Nor does compression recover the full table from its code. One must build a new recursion on profiles to use the uniform bound.

## 3. A remaining reflection question

One could test at a column $\delta<\lambda$ for a witness with the specified profile, $\delta$ in its ordinal image, and a prediction agreeing with all earlier columns. An exact predictor then gives cofinally many successes. A descent argument would need a notion of largeness still witnessed at shorter prefixes using just those earlier columns. A cofinal set can be discrete. An image point need not be a limit of earlier image points, and different witnesses with arbitrarily long agreements need not give a single exact one. No such reflection argument is supplied here.
