# The first unbounded image and the least recurring critical point

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Working in ZF. This is a necessary condition, not an inconsistency proof.

Let $\delta$ be rank Berkeley. The only properties used are that $\delta$ is an uncountable cardinal and that arbitrarily high rank segments admit elementary self-embeddings fixing $\delta$ of critical point less than $\delta$. We assume here that these ranks can be taken to be infinite limit cardinals. This follows by the finite parameter argument in [note 106](../../2026-12-25/Rank-Berkeley-Mahlo.md). The same argument below works after requiring the maps to fix any given finite list of ordinal parameters and starting sufficiently high above that list.

Let $\mathcal{J}$ consist of all such self-embeddings $j:V_\Lambda\to V_\Lambda$ at infinite limit cardinals $\Lambda>\delta$, and write $a(j)=\Lambda$. The notation $j(x)$ implicitly requires $x<a(j)$ when $x$ is an ordinal. Put

$$
 h=\min\{x:\{j(x):j\in\mathcal{J}\}\text{ is unbounded in the ordinals}\}.
$$

The existence argument is the one in [the low label tree note](../../2026-12-25/programs/low-tag-tree.zh-CN.md), §1. In brief, if there is no such $x$, construct a continuous sequence of length $\delta+1$ starting at $\delta+1$ and taking as successor the supremum of all images of the previous term plus one. Here and below this means $\sup_j(j(x)+1)$. The recursion is definable by a single first-order formula. Fixing $\delta$ and a height correctly computing it, a sufficiently high embedding at its own critical point contradicts the definition of this successor. Equivalently, take a common bound on the least witness heights for the relevant image sets, so every high enough segment computes the sequence correctly. We have $h>\delta$ and $h$ is a limit cardinal. Indeed, any ordinal $\alpha<h$ has bounded images, so ordinals obtained from $\alpha$ by the next two cardinal operations also have bounded images, using sufficiently high domains for absolute cardinal computations. In particular there are limit cardinals unbounded in $h$.

## 1. Pointwise boundedness strictly inside $h$

There is one restriction $s$ to $V_h$ such that members $e$ of $\mathcal J$ with $e\restriction V_h=s$ have unbounded $e(h)$. The restrictions form a set since images of each $\alpha<h$ are bounded. If each restriction gave only bounded images of $h$, Replacement on restrictions would give a common bound. We have $s[\mathrm{Ord}\cap h]\subseteq h$, since $s(\alpha)\ge h$ would make the images of $\alpha$ under $e\circ e$ unbounded.

In fact

$$
 b(\alpha)=\sup_{j\in\mathcal J}(j(\alpha)+1)<h\qquad(\alpha<h).
$$

If $b(\alpha)\ge h$, take a set $B$ of such maps witnessing the supremum, by bounding the least witness heights separately for the set of possible images. For arbitrarily high $e$ realizing $s$, the assertion that the images of $\alpha$ by $B$ have supremum after adding one at least $h$ transfers to the analogous assertion for $s(\alpha)$ and $e(h)$ with witnesses $e(B)$. All maps in $e(B)$ are genuine members of $\mathcal J$, by absoluteness of elementary embeddings of the specified rank segments. The ambient limit cardinal gives ample room above each smaller set-sized witness and its satisfaction relation. This contradicts boundedness at $s(\alpha)<h$.

Let $c=\operatorname{crit}s$, meaning the least moved ordinal of any of its realizing maps. Then

$$
 \operatorname{cf}(h)\ge c>\omega .
$$

Otherwise along $e$ the image of a cofinal sequence of length less than $c$ is pointwise cofinal in $e(h)$ and lies below $h$. In particular $\operatorname{cf}(h)=\omega$ is ruled out directly. We do not assume that $s$ itself is elementary as a map on $V_h$.

## 2. Exact cofinality and local minima

Given any $\alpha<h$, there is a limit cardinal $\eta\in(\alpha,h)$ fixed by $s$. Starting above $\alpha,\delta$, at each step take a limit cardinal below $h$ strictly above the preceding value and its image under $s$. The supremum of this explicit countable sequence is below $h$, and any realizing $e$ fixes it by continuity. Thus $s\restriction V_\eta$ is an elementary self-map of $V_\eta$ by restriction of $e$ to a fixed rank. Consequently

$$
 m(x)=\min\{\operatorname{crit}j:j\in\mathcal J,\ x<a(j)<h\}
$$

is defined for all $x<h$, nondecreasing, and at most $c$.

It is not eventually constant. Otherwise suppose $m(x)=d$ for $x_0\le x<h$. Choose successively two witnesses $j_1,j_2$ for this minimum with

$$
 b(x_0)<a(j_1)<a(j_2)<h.
$$

There is no simultaneous selection here. In the segment of height $a(j_2)$, the analogous minimum taken only over domains inside that segment is $d$ both at $x_0$ and at $j_2(x_0)$, witnessed in each case by $j_1$. It follows that $j_2(d)=d$, although $d=\operatorname{crit}j_2$.

If $\operatorname{cf}h>c$, a nondecreasing map from $h$ into $c+1$ would be eventually constant, by taking the bound of the first occurrences of its values. The same argument applies if its range is bounded below $c$ when $\operatorname{cf}h=c$. Thus

$$
 \boxed{\operatorname{cf}h=c,\qquad \sup_{x<h}m(x)=c,\qquad \forall x<h\ \ m(x)<c .}
$$

The critical point $c$ is the same for every unbounded restriction. A stronger global assertion follows. For each $\gamma<c$ all maps with critical point at most $\gamma$ have domain bounded below $h$. The local assertion for domains below $h$ is immediate from $m$. If a witness of height at least $h$ had critical point less than $c$, it would have unboundedly many fixed limit cardinals below $h$ by the argument above using $b$, and restrictions to those heights contradict $m$.

## 3. A canonical clock and a terminal obstruction

Put $t_0=\delta+1$, use $t_{\xi+1}=b(t_\xi)$ for as long as $t_\xi<h$, and take suprema at limits. For all $\xi<c$ one has $t_\xi<h$ by cofinality. Then

$$
 t_c=h.
$$

If $t_c<h$, a sufficiently high realizing map $e$ can compute the finite-formula definition of $\langle t_\xi:\xi\le c+1\rangle$ inside its domain, by bounding the least witness heights for each of the set of image values used. The same domain computes the full recursion up to $\delta$ or the first internally unbounded value, by stopping when necessary. Alternatively take the identical recursion through $c+1$ and transfer it along $e$. Then $e(t_c)$ is at least $t_{c+1}>e(t_c)$.

For every $\xi<c$, all values $b(t_\zeta)$ for $\zeta\le\xi$ can in fact be computed correctly above a common height strictly below $h$. Prove this by induction. Once all earlier calculations have witnesses bounded in height below $h$, use $\operatorname{cf}h=c$ to bound these common cutoffs, and increase the bound below $h$ until all maps above it have critical point greater than $\xi$. Such maps fix $t_\xi$ by correctness of the earlier recursion. All remaining images for the supremum therefore occur below that bound, except possibly the fixed value, which is also realized below $h$ by restricting the common $s$ at a sufficiently high fixed limit cardinal. The case $\xi=0$ uses just the fixed starting ordinal.

Now any $j\in\mathcal J$ of critical point $c$ with $a(j)>h$ computes the recursion up through $t_c$ internally, by the preceding paragraph. Therefore it moves $h$ and has **no fixed limit cardinal above $h$ and below $a(j)$**. Indeed, for such a fixed height $\eta$ the internal computation of the next step at $h$ includes the map $j\restriction V_\eta$ and so is at least $j(h)+1$. But $j(h)$ itself is the term at $j(c)>c$ in that same internal recursion, by transfer. This is impossible. In particular every such $j$ has $\operatorname{cf}(a(j))=\omega$.

In fact $a(j)=\sup_{n<\omega}j^n(h)$. Otherwise the supremum of this strictly increasing sequence of limit cardinals would be a fixed limit cardinal in the forbidden interval. Thus there is no fixed ordinal at all in $[h,a(j))$.

## 4. Open issue

Replacing the admissible domain heights by ones of uncountable cofinality changes the first unbounded point. Taking the countable closure above the new point need not produce an admissible height. The same issue persists for a class of domains carrying additional fixed parameters. No contradiction follows merely from the terminal nature of the critical-point-$c$ witnesses.
