# 48. Counts at one marked rank

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Conditional calculation in ZFR using [51](../reinhardt/51-independent-descriptions.md) and [52](../reinhardt/52-nested-height-tests.md). No contradiction yet.

## Parameters

Write $D=\mathrm{OD}_{\mathcal F}$. Take $\Theta>\lambda\cdot\lambda+1$, and $\Omega$ large enough for a strictly increasing sequence of nonzero successor ordinals $m_i<\Omega$ for $i<\Theta$, for example $\omega\cdot(i+1)+1$. Fix these constants and the sequence, assumed in D. Also fix the tables associating to $\lambda<u<\mu$ all D-subsets of $u\times V_\lambda$ and all D-functions $u\to\Omega$. Only the full tables must be fixed. All can be arranged by finite ordinal markers, with high enough rank margins.

Use the independent local realizations $e:V_\sigma\to V_\sigma$ in 51, with $\eta<C=e(c)$ and $c=\operatorname{crit}e<\lambda$. Require equivalence for every test in the indicated first table, and call $\alpha<\Omega$ readable if $e(g)(u)=\alpha$ for some g from the second. Require c and each $\xi<\eta$ readable. For genuine weak forks use the earlier function assigning to $v<x$ the least critical point on $G(v)$ at v, defaulting to zero at malformed inputs. It belongs to D and its transported value at x is c. The rest follows by [49 (2)](../reinhardt/49-paired-seeds-and-true-tables.md). All direct images of ordinals below $\Omega$ are also readable. Use of finitely many readings with bounded tests and direct images of low D-objects is legitimate, by substituting the source functions at v into the test.

## Multiplicity history

A cell is $z=(c,A)$ with A the shortest covering table in 51. As in 52 require $C_i(e,R)$ if e is a realization fixing $R<\sigma$, with

$$
                   W_j^\sigma(R)=D_j\qquad(j<i).
$$

Compute $W_j^\sigma(T)(z)$ by taking over $T\le S<\sigma$ the supremum of

$$
 \min\big(\Omega,\operatorname{otp}\{\rho<\sigma:
  \text{a realization at }\rho\text{ of }z\text{ passes } C_j(\cdot,S)\}\big).
$$

Count distinct limit heights, with the margins of 52, and use the same earlier parameters $D_k$, $k<j$, at each lower check.

Define $W_i(T)$ by dropping the outer height bound, with unbounded classes counted up to $\Omega$. This is a set formula by testing lengths of bounded increasing lists of ordinals, without choosing simultaneous realizing maps. Take $D_i$ to be its eventual value as T increases. For each cell take the first time its value achieves the minimum, and bound these times. This is ordinary set recursion for $i<\Theta$. The histories belong to D. The $D_i$'s decrease pointwise in i.

For fixed $i,T$, $W_j^\sigma(T)=W_j(T)$ for all $j\le i$ and all sufficiently large limit ranks. For each cell and each ordinal below the indicated supremum take the first high enough rank to see an increase beyond that ordinal, then bound all these ranks. Fix R high enough to reach all eventual values. All sufficiently high realizations fixing R satisfy all the $C_i$'s. By 51 with this marker such realizations exist arbitrarily high. Some one cell occurs unboundedly for this R. Thus for every i some cell has $D_i(z)=\Omega$.

At $V_\sigma$ let $L=L^\sigma(R)$ recalculate W using its own earlier outputs. This is internally definable from fixed constants. In particular a comparison of an order type with a successor length is witnessed by a bounded list with a largest height, so the truncated supremum can be computed even when the whole list is not a set in this rank. As in 52 the earlier bounded checks are absolute. If $C_i(e,R)$ holds, $L|i=\vec D|i$, and

$$
                  e(\vec D|i)=L|e(i).
$$

## An entire interval must be unreadable

Take $(c_i,r_i)$ the lexicographically least $(c,\operatorname{ht}(A))$ with $D_i(c,A)\ge m_i$. These pairs are nondecreasing. There is a first i with

$$
                        (c_i,r_i)=(c_{i+1},r_{i+1})=(c,r)
$$

by the order type bound $\lambda\cdot\lambda$. Fix A witnessing the minimum at $i+1$. For each sufficiently high T there is $R\ge T$ with at least $m_{i+1}$ distinct heights realizing $(c,A)$ and passing $C_{i+1}(\cdot,R)$, since $m_{i+1}$ is a successor. Choose any such e at the last of the first $m_{i+1}$ heights.

Let j be the first index with $c_j=c$. The internal critical component at $e(j)$ equals $e(c)>c$. The internal history agrees with the actual one through i, so $e(j)>i$, whence $e(i+1)>i+1$. The direct image $e(\vec D|(i+1))=L|e(i+1)$ therefore contains the entry at $i+1$, although this last entry need not be correct.

Suppose some $\alpha\in[m_i,m_{i+1})$ is readable. For a variable table t, using the direct image just displayed and the readings of c and $\alpha$, find the first k with internal minimum pair $(c,\operatorname{ht}(t))$, require the next position still be present, and test

$$
                             L_{k+1}(c,t)\ge\alpha .
$$

For A the first index is i by the first repetition. The test holds by counting the earlier heights at R. It must hold for some strictly shorter true prefix b, by 51. Its index k must be below i by monotonicity and the minimum at i. Hence

$$
                D_{k+1}(c,b)=L_{k+1}(c,b)\ge\alpha\ge m_{k+1}.
$$

This forces equality of the minimum pairs at k and $k+1$, too early.

In particular i is not readable if $m_i$ is given by the displayed ordinal arithmetic example. But j is readable, using the local prefix and c. Writing $i=j+s$ gives $s\ge\eta$ and $s\ge c$ for the chosen realization. This argument does not yet bound the first gap. A source parameter $\alpha$ may give $e(\alpha)$ at the target instead. Widening a whole interval by a fixed definable operation need not help.
