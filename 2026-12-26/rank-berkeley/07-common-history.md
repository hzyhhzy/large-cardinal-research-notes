# A common fixed history for all low maps

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use $\mathcal J,h,c$ of [01](01-first-unbounded.md). This version strengthens a part of the earlier [ordinal prediction note](../../2026-12-25/obstructions/31-ordinal-prediction.zh-CN.md). It does not entail a contradiction.

Enumerate in increasing order all infinite limit cardinals admitting a member of $\mathcal J$ of critical point $c$. Write them as $\Lambda_i$. There are unboundedly many by note 01. For sufficiently large $i$ fix any such witness $e$ at $\Lambda_i$. Let $b=e(c)$ and $K=e(h)$, so that $K<\Lambda_i$.

## The earlier occurrences are bounded even strictly below $K$

For each $x<c$, note 01 gives a bound **strictly below** $h$ on the domain heights of maps of critical point $x$. The same assertion holds inside $V_{\Lambda_i}$, since the set-sized map tests there at all lower limit cardinals are absolute. Transfer along $e$ now yields for each $x<b$ a bound strictly below $K$ on all the domain heights below $\Lambda_i$ of maps with critical point $x$. In particular

$$
 A=\{\Lambda_j:j<i\}\text{ is bounded strictly below }K.
$$

It follows that $i<K$. The set $A$ is exactly the set of occurrences internally below $K$ at critical point $c$.

## Every cofinal low map preserves the seed after transport

Let $t:V_h\to V_h$ preserve and reflect bounded formulas, carry $V_\gamma$ to $V_{t(\gamma)}$ for $\gamma<h$, and have critical point at least $c$. Suppose $t$ fixes $\delta$. These hypotheses allow the common low restriction of note 01 even without its full elementarity. Put $p=e(t)$ on $V_K$. It has the same bounded-formula and rank-segment properties, and its critical point is at least $b$. In particular $p(c)=c$.

For each sufficiently high $\eta<K$ the statement giving the correct set $A\cap\eta$ can be evaluated absolutely in $V_{\eta+\omega\cdot 3}$, by the same rank margins as in note 01. Relative to that set structure the statement is bounded, hence

$$
 p(A\cap\eta)=A\cap p(\eta).
$$

One may take $\eta$ to run through limit cardinals, so that the chosen margins and their images are unambiguous. Taking $\eta$ above the bound of $A$ gives $p(A)=A$, and hence $p(i)=i$. The last inference uses an order-type enumeration of $A$, also of bounded rank below $K$. The same calculation fixes the entire sequence of least second critical images at the earlier occurrences, since each is determined by the corresponding bounded rank calculation.

Consequently the ultrafilter on $h$ given by

$$
 D_i=\{X\subseteq h:i\in e(X)\}
$$

contains $\{x<h:t(x)=x\}$ for **every** such $t$. This is a single ultrafilter with a common family of tests. It is not asserted that the simultaneous intersection of those fixed sets belongs to it.

## The remaining dependence

Although $i$ can be any sufficiently large ordinal, the value $b=e(c)$ varies with $i$ and with the witness. An attempt to encode an earlier branch of second value $b$ by a marker inside $i$ runs into the fact that an earlier image of $h$ has cofinality equal to that earlier second value. Fixing the marker can therefore already force that second value to be smaller than $b$ rather than equal to it. The common-test conclusion above does not remove this issue.
