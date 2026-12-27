# 54. The observable gap at a repeated minimum

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Continue [53](53-critical-minimum.md). Let $j<i$, $c_j=c_i=c$ and $j$ be the first occurrence. Keep $\Theta$ fixed. We record additional consequences of the internal rank calculation, including a cofinality conclusion for $j$. The last step is open.

## 1. All definably selected prior jumps are cofinal

In a realizing map of the required critical point let $b_h=m(L^\sigma_h(R))$, as in 53. It agrees with $c_h$ for $h<i$. Consider any class of first occurrences defined from this sequence and fixed parameters, including $j$, with the answers for all positions through $j$ computed from the available earlier entries. The same argument works using the full internal sequence of descriptor sets.

The number of selected positions below $j$ has order type $c$, by 53 §3. Let $v$ be their increasing enumeration. Inside the rank it is the restriction to $c$ of the enumeration of the selected positions. The latter is definable from fixed parameters, so

$$
                              e(v)(c)=j .
$$

If the earlier selected positions were bounded by an ordinal $q<j$, the range of $e(v)$ would be bounded by $e(q)<j$, by 53 (2). Thus they are cofinal. Taking all first occurrences,

$$
                           \operatorname{cf}j=c.
$$

Here $c$ is regular, as it is the critical point of an elementary map at a sufficiently high rank.

For the ordinary list of first occurrences write $J:\zeta\mapsto J_\zeta$ in increasing order. Then $J_c=j$, and for every $\xi<c$ both $J_\xi$ and the value first occurring there are fixed by $e$. To avoid ambiguity, here the subscript counts different values, whereas 53 used the value itself to label its first position.

## 2. A normal measure version

Let $U$ be the ultrafilter on $c$ derived from $e$ at $c$. This is a normal measure in the sense that it contains all clubs and every regressive function on a measure-one set is constant on a measure-one set. For the first assertion apply $e$ to a club and use the cofinal fixed ordinals below $c$. For the second evaluate the image of the function at $c$; the value is below $c$ and fixed. In fact $U$ is closed under intersections indexed by any ordinal less than $c$, by elementarity.

For any one of the position tests above, the set

$$
               \{\xi<c:J_\xi\text{ passes the test}\}
$$

belongs to $U$. Indeed its image contains $c$. The preceding cofinality conclusion follows even without referring to this measure. The assertion here adds simultaneous finite intersections and intersections along supplied sequences of length $<c$ for the same realizing map.

For example let $F$ be an ordinal function from fixed parameters, computed in this rank. If $j\le F(j)<i$, then for $U$-almost all $\xi<c$ the constant run starting at $J_\xi$ includes all positions up to $F(J_\xi)$ when the latter is at least $J_\xi$. To use this conclusion as an assertion about the exterior sequence, the tests for these earlier starting positions must use actual positions below $i$, as ensured in particular by monotonicity of $F$ on the relevant interval.

## 3. An ordinal computed from the true parameter

For any bounded calculation $F$ from fixed parameters available in the witnessing ranks, if $u<j$ is a fixed first occurrence, the ordinal $F(u)$, when defined and absolute there, must avoid $[j,i]$. In the final constant interval $[j,\nu)$ of 53, one can range $i$ arbitrarily high below $\nu$. Hence for any such calculation with $F(u)<\nu$ one has $F(u)<j$. More generally use any fixed finite tuple of previous first occurrences and the respective values in the calculation. Each is fixed in every witnessing map.

This leaves a possible cut $j$ which is closed under all these bounded calculations, has cofinality $c$, and is sent arbitrarily high by the chosen maps. The arguments do not show that the value at $j$ itself is definable from any bounded part of that enumeration.
