# 56. Simultaneous stabilization at every later marker

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use the local realizations and tests of [the count calculation](../main/48-counting-profiles.md). The following strengthens its accuracy requirement. The conclusion is a necessary condition on the earliest repetition with multiplicity two. No contradiction follows yet.

## 1. Marker counts

Use the cap $2$ and a fixed length $\Theta>\lambda\cdot\lambda+1$. A cell is $z=(c,A)$ with $c$ the critical point and $A$ the shortest covering table. We use the fixed parameters from the count calculation, including their readout tables. A realization at a limit height $\sigma$ marked by $R$ fixes $R<\sigma$. Keep the finite rank margins in [52](52-nested-height-tests.md).

Given a sequence of earlier sets $D_j$, a marked realization passes $C_i(e,R)$ if

$$
          \forall j<i\ \forall T\in[R,\sigma)\quad
                                W_j^\sigma(T)=D_j.               \tag{1}
$$

Here $W_j^\sigma(T)(z)$ is the largest number $n\le 2$ of different heights below $\sigma$ of realizations of $z$ passing $C_j$ at a **single common marker** $S\ge T$. A count of zero needs no marker. The earlier tests use the given earlier data, not recalculations in the smaller rank.

As in 52, omit the upper bound on heights in defining $W_i(T)$. Let $D_i$ be its eventual value as $T$ increases. It exists by monotonicity in $T$ and the set bound on cells, using the least threshold for each cell and taking a common bound. These are set recursions; the bounded tests on smaller ranks are absolute in larger limit ranks.

Write $L^\sigma(R)$ for the internal calculation of the counts using its own previous values and evaluating the outer $W_j^\sigma$ at $R$. For $C_i(e,R)$, induction gives $L^\sigma_j(R)=D_j$ for all $j<i$, and in fact the whole interval of equations (1). The $D_j$'s decrease pointwise, since the requirements on a realization increase.

## 2. Why there are enough realizations

For a fixed $R$ past all the eventual-value thresholds through $\Theta$, there is a closed unbounded class of limit ordinals $\sigma>R$ at which (1) holds simultaneously through the required length.

For every $T$, every $j$ and every cell bound the first heights needed to see $W_j(T)$. This uses only counts at most two and least ordinals. There is a single bound function $F$ on ordinals after taking suprema over the set of indices and cells. At any sufficiently large limit $\sigma$ closed under $F$, all the tests with $T<\sigma$ agree with their global values since all positive witnesses are present. The class of such closure points is closed and unbounded by ordinary countable iteration of increasing upper bounds, using suprema over initial segments of $F$.

Choose two such heights as fixed markers along with $R$ for a fresh run of 51 §2. Take a sufficiently high genuine realization and restrict it to each of the two fixed heights. The low restriction, the tests, and the cell are unchanged. Both maps fix the same $R$ and pass all the requirements through the chosen length. Consequently at every $i$ some cell has $D_i$-value two. This argument depends on the freedom to specify the two heights before the fork construction. It does not assume that arbitrary true upper witnesses have the simultaneous accuracy property.

## 3. The earlier occurrences have to be cofinal

Let $(c_j,r_j)$ be the least pair of critical point and domain height of a table with count two at stage $j$. Choose the first adjacent repetition, say

$$
                     (c_i,r_i)=(c_{i+1},r_{i+1})=(c,r).
$$

Existence follows from monotonicity and the length. Fix a table $A$ attaining the right side. Consider **any** realization $e$ of $(c,A)$ passing $C_{i+1}(e,R)$, at height $\sigma$.

The internal count at $i+1$, using $L^\sigma(R)$ for the preceding values, must satisfy

$$
             W_{i+1}^\sigma(R)(c,A)=W_{i+1}^\sigma(T)(c,A)
                                     \quad(R\le T<\sigma).       \tag{2}
$$

Here and below a comparison of counts concerns the same cell at the two markers. Suppose some count in (2) drops. At the target use the following test on a variable table $t$.

* Read $c$ at the seed, and find the first $k$ with minimum pair $(c,\operatorname{ht}t)$ in the internal calculation. Require the next entry to exist.
* Require a strict drop for this cell, from $W_{k+1}^\sigma(R)(c,t)$ to $W_{k+1}^\sigma(T)(c,t)$ for some larger ordinal $T$ in the domain.

With the local realization convention of the count calculation, the source test is an allowed $D$-subset of $Y_u$. In detail one can evaluate the defining formula over the particular $V_\sigma$, using the fixed constants, the ordinal $R$, and the source $D$-function reading $c$ at the seed. Externally this is in $D$ by set satisfaction with ordinal parameter $\sigma$. Internally the formula uses quantification over ordinals of the domain, not a constant for $\sigma$. The subset it defines has low rank, so elementarity transfers its defining property. Equivalently the Boolean flags recording a drop for each cell and row form a low set, and the corresponding source flags can be computed by the same bounded-rank satisfaction argument.

The test holds at $A$, with first index $i$. Transfer it to a shorter genuine prefix $b$ by the equal-label argument of 51. Its first index is $k<i$, since its height is smaller and the internal minima are nondecreasing. This uses the fact that the internal $L^\sigma$ itself is nonincreasing in the pointwise order on families of counts. But then $k+1\le i$, where (1) forbids a drop. This proves (2).

In particular if some earlier realization of this cell passes at the same marker $R$, then there are cofinally many earlier heights of realizations of the cell, with arbitrarily large markers below $\sigma$. The new markers may vary with the height.

## 4. The surviving pattern

Fix a bound $T_0$. Choose the least $\sigma$ which is the higher height of two realizations of $(c,A)$ passing $C_{i+1}$ at a common marker $R\ge T_0$. Such a pair exists by the count two. Then the common value in (2) is exactly one. There are cofinally many lower heights $\rho$, each admitting a nonempty set

$$
      J_\rho=\{S\in[R,\rho):\text{some realization of }(c,A)
                  \text{ at }\rho\text{ passes } C_{i+1}\text{ at } S\}.
$$

These sets are pairwise disjoint by minimality of $\sigma$. Thus the assignment $\rho\mapsto\min J_\rho$ is regressive and injective. The argument gives only cofinality of the domain of this assignment. It gives no stationarity for that domain and does not justify applying a pressing-down argument there. Also the image of an earlier realization under $e$ need not have the same cell, since $e(c)>c$.
