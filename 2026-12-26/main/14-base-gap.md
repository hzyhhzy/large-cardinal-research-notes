# A comparison of the surjection ordinals at two bases

> Working draft · [Series index](README.md) · [Results and scope](../README.md)
>
> The model input from *A canonical model of set theory* is conditional. See [the separate check](../cross-checks/i0/01-audit.md).

Work with $M=L(X)$, $X=V_{\lambda+1}$, $\Theta=\Theta_X^M$ under ZFC + I0, using a proper witness. The first part does not use the canonical-model manuscript. A set in $M$ is called small here if it is a partial surjective image of $X$ in $M$. Put $H=J_\Theta(X)$.

For $Y\in M$ transitive, of rank at least $\omega$ and small, set $P=L(Y)$, $Z=Y^{<\omega}$, $\theta_Y=\Theta_Z^P$, and $\mathcal T=\mathcal P(Z)\cap P$. Use a distinguished constant for $Y$ throughout.

**Criterion.** The following statements are equivalent.

1. $\theta_Y<\Theta$.
2. $\mathcal T$ is small.
3. $M$ contains $Y^\#$.

The sharp is computed in $M$. Its existence in the ambient ZFC universe by itself would not suffice. The argument below combines the measurable cardinals below $\Theta$ with the countable cover from Silver indiscernibles used in [the sharp transfer note](../determinacy/01-sharp-transfer.md).

## Surjections

One always has $\theta_Y\le\Theta$. When $\theta_Y<\Theta$, [Schlutzenberg, Proposition 3.1](https://arxiv.org/pdf/2006.01077#page=8) puts all members of $\mathcal T$ in $L_{\theta_Y}(Y)$. Finite definition codes then give a partial surjection from $\theta_Y^{<\omega}\times Z$ onto $\mathcal T$ in $P$. Thus $\mathcal T$ is small in $M$.

Conversely, prewellorders of subsets of $Z$ in $P$ can be coded by members of $\mathcal T$ using finite tags, lengths and concatenation. Their lengths exhaust the ordinals below $\theta_Y$. Correctness of a well-founded prewellorder is absolute here because its ordinal rank map exists in $P$. So if $\mathcal T$ is small, $\theta_Y<\Theta$.

## From a gap to a sharp

By [Woodin's theorem, stated in Cramer, Theorem 17](https://sites.math.rutgers.edu/~ssc127/papers/i0history.pdf#page=13), in $M$ there is a measurable cardinal $\chi$ with $\theta_Y<\chi<\Theta$. Take a nonprincipal $\chi$-complete ultrafilter $U$ on $\chi$ in $M$. In particular $\chi$ is regular in $M$. We use no choice in $P$.

Every $\chi$-sequence of members of $\mathcal T$ belonging to $P$ has fewer than $\chi$ distinct entries. In fact an injection $\chi\to\mathcal T$ in $P$, combined with the definition codes, would give a partial surjection $\theta_Y^{<\omega}\times Z\to\chi$ in $P$. For each fixed tuple of ordinals the range on $Z$, being well ordered, has order type below $\theta_Y$. It is bounded in $\chi$ by regularity. The union of the ranges stays bounded because there are fewer than $\chi$ tuples. This contradicts surjectivity. Enumerating the distinct entries in order of first occurrence proves the assertion about sequences.

Use $U$ to take the ultrapower of $P$ using only functions in $P$. The witness step in Łoś's theorem works as follows. For each index where a witness exists take the least ordinal code, in the standard well-order of the codes, for a definition with some successful tuple in $Z$. Assign to the index the set of all successful tuples for this least code. Use the empty set at other indices. This sequence belongs to $P$, by its Separation and Replacement applied to the particular formula. There are fewer than $\chi$ values. On a $U$-large set there is therefore one common nonempty value if witnesses exist almost everywhere. Fix a single tuple in this value. Computing the definition with that tuple at the varying least codes and using a default elsewhere gives the required witness function in $P$.

The ultrapower is well-founded in $M$ by countable completeness and DC there, and is set-like by restricting representatives of predecessors to the pointwise predecessor sets, with a default. Any function in $P$ from $\chi$ to $Y$ is constant almost everywhere by the same argument using singleton codes. Thus the transitive collapse fixes $Y$ and every member of $Y$. It contains all ordinals and models $V=L(Y)$, so it equals $P$. Constants below $\chi$ are fixed by completeness, and the identity function witnesses movement of $\chi$. Since $\operatorname{rank}(Y)<\theta_Y$ by the rank map on a transitive set, this is a nontrivial embedding of $L(Y)$ with critical point above the rank of $Y$. The criterion recalled in [Schlutzenberg, Remark 2.4](https://arxiv.org/pdf/2006.01077#page=6) gives $Y^\#$ in $M$.

## From a sharp to a gap

Work inside $M$ with $Y^\#$. Every member of $\mathcal T$ is definable over $P$ from a tuple in $Z$ and a finite increasing tuple of Silver indiscernibles. For a fixed formula and fixed number of indiscernibles, replace the indiscernibles by the first tuple of that length. Existence, uniqueness, and the answer for each membership question with another tuple from $Z$ are preserved, so the set is unchanged. Thus countably many partial maps with domain $Z$ cover $\mathcal T$. These maps are available as a sequence in $M$ by the sharp, equivalently using the uniform $\Sigma_1$ definitions in Remark 2.4. As $Z$ is small, $\mathcal T$ is small.

This proves the criterion. It applies in particular to the base $B$ from [10](10-canonical-transfer.md), which is a subset of $X$ belonging to $M$. The obstruction to $\Theta_B^{L(B)}=\Theta$ is exactly an internal sharp. The criterion has not decided whether that sharp exists.
