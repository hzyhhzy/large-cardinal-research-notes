# 50. A plateau argument for tables and a moving index

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use [49](49-paired-seeds-and-true-tables.md). This note isolates one unresolved step in a self-referential table argument. All witnesses here have a *fixed* upper value $y$, the same tuple of root parameters, and the same test enumeration of length $\eta$.

## 1. A flexible prediction register

Fix a regular $\nu>\lambda+\omega$ larger than the Hartogs number of $\mathcal P(V_\lambda)$. One may choose it in the initial tuple as in 45, using [Goldberg, Theorem 2.20](https://arxiv.org/pdf/2106.05916). Include $\nu$ as a fixed constant from the start. We allow a further entry $s_e$ in the prediction of 49 (1). Take as base witnesses all sufficiently high ones for which the other prediction entries are correct, and $C=e(c)>\eta+\omega$. Use a fixed height threshold. The extra entry is normalized to a $\lambda$-sequence of $\nu$-sequences, with a default sequence for malformed predictions. It is obtained by an elementary calculation in the upper domain from the corresponding entry, $\lambda,\nu$.

For every $D$-definable sequence of this shape there are base witnesses with exactly this extra entry. This follows by coding it jointly with the required entries, as in 49 (1). We only apply the prediction argument to set-sized objects. On each witness, the row array $s_e$ is available in the tests on the second seed, since it is a value of a fixed low table evaluated at $x$.

For a witness $e$, let $\rho(e)$ be the first ordinal $\rho<C$ such that $H_e|V_\rho$ has the same range as $H_e$. Set $A_e=H_e|V_{\rho(e)}$. Then $A_e\in V_\lambda$, and every $A_e$ is the shortest initial segment of itself having its full range. For $A=A_e$, any $b\in V_{\rho(e)}$ with $A(b)=H_e(A)$ satisfies

$$
                        b=A|V_{\rho'}\quad\text{for some }\rho'<\rho(e)
$$

by 49 (3). In particular the possible $b$'s, even as $e$ varies at fixed $A$, are indexed by fewer than $\lambda$ ordinals.

## 2. Rows with a fixed point requirement

Construct an array $R=\langle R_i^\alpha:i<\lambda,\alpha<\nu\rangle$ in row order. At row $i$ the preceding rows have already been completed. Say $e$ matches through $i$ **below** $\delta$ if

$$
              \forall k<i\quad s_e(k)|\delta=R_k|\delta .
$$

The notation $|\delta$ is a strict restriction to arguments below $\delta$.

At column $\alpha$, put into $R_i^\alpha$ all triples

$$
        (A_e,\ s_e(i)|\alpha,\ \mathbf 1_{e(\alpha)=\alpha})
$$

from base witnesses matching through $i$ below some $\delta\ge\alpha$ fixed by $e$. There is no circular reference to $R_i$ in this formula. To see that this is a set, bound the possible second entries by their syntactic shape. Namely, in the initial prediction normalization require for every $\alpha$ and every row $k$ that $s_e(k)(\alpha)$ be a subset of

$$
        V_\lambda\times \Big(\prod_{\beta<\alpha} B_\beta\Big)\times 2 ,
$$

where $B_\alpha$ is the power set of the displayed product. The $B_\alpha$ are an ordinary set recursion formed before any row. One may place its entire rank margin below the initial height constant in 45 by choosing that constant after $\nu$. Default all entries to the empty set on malformed input. The test uses just $\lambda,\nu$, and the final array $R$ qualifies as a prediction. Thus the recursion is set-sized and $D$-definable. The use of the base witnesses in this definition is a quantification over ordinals and finite-rank test data with the predicate, not an assumption of any class choice.

For $i\le\lambda$ let $S_i$ be the set of all $A$ for which cofinally many $\delta<\nu$ admit a base witness with

$$
        A_e=A,\qquad e(\delta)=\delta,\qquad
                    e\text{ matches through }i\text{ below }\delta .
$$

All these sets are nonempty, using a witness predicting the complete array. Since $e$ fixes $\nu$, it has cofinally many fixed points there by closing under $e$ for $\omega$ steps. The sets $S_i$ decrease with $i$. Write $r_i$ for the least domain height of an $A$ in $S_i$. The $r_i$'s increase weakly and are bounded by the height of the table of the witness of the complete array, an ordinal $<\lambda$. Thus there is a first $j<\lambda$ with $r_j=r_{j+1}$.

For all sufficiently large $\alpha<\nu$, simultaneously for every $i<\lambda$, the set of first coordinates in $R_i^\alpha$ is exactly $S_i$. For fixed $i$, first-coordinate projections decrease with $\alpha$ by the qualifying fixed point $\delta$. Their intersection is $S_i$. For each $A$ ever lost, use its first exclusion index. Distinct such indices inject into $\mathcal P(V_\lambda)$ by the nonempty sets of tables lost at them. Thus these indices have order type below $\nu$, and hence are bounded. Take the least sufficient bound for each $i$ and use regularity once more.

## 3. What would suffice

Suppose there is a table $A\in S_{j+1}$ of height $r_j$ with the following stronger property. For cofinally many $\alpha<\nu$ some base witness $e$ satisfies

$$
   A_e=A,\quad e(\alpha)=\alpha,\quad
              e\text{ matches through }j+1\text{ below }\alpha+1.
              \tag{*}
$$

Here $\alpha+1$ is essential.

At such an $e,\alpha$, use a $D$-test on $(v,t)$, described at its target $(x,t)$ as follows. The ordinal $\alpha$ is available by including the source ordinal parameter $\alpha$, since $e(\alpha)=\alpha$. The array in this test is $s_e$, obtained as a seed prediction. Require that $t$ be a function with domain $V_r$, the shortest initial segment having its range. Find the first $k<\lambda$ for which the least domain height in the first-coordinate projection of $s_e(k)(\alpha)$ is at least $r$, ignoring empty projections. Require that this least height be $r$ and

$$
                   (t,\ s_e(k)|\alpha,\ 1)\in s_e(k)(\alpha).
              \tag{4}
$$

These are bounded tests of sets. No parameter for $j$, $r_j$, or the true array $R$ occurs in the test.

For sufficiently large $\alpha$ as above, the test holds for $t=A$. Indeed $k=j$ by the first plateau and §2. The witness itself supplies the triple with fixed point $\delta=\alpha$. Take $b\in V_{r_j}$ with $H_e(b)=H_e(A)$. By §1 it is a shorter true prefix, and by equality on all $D$-tests the test holds for $t=b$ as well. Its resulting $k$ is below $j$, and its height is $r_k$. Up through row $k$ all the array entries used in (4) really agree with $R$.

There are fewer than $\lambda$ possible prefixes $b$ of $A$ and fewer than $\lambda$ choices of $k$. Using regularity of $\nu$, one pair works for cofinally many $\alpha$. For each such $\alpha$, (4) supplies a base witness with table $b$, fixing $\alpha$ and matching through $k+1$ below $\alpha$. Thus $b\in S_{k+1}$, so $r_{k+1}=r_k$, contradicting the first plateau.

## 4. Unresolved shift by one level

This proves that (*) fails for **every** minimal table at the first plateau. In particular, along the cofinal approximations to one such table by fixed $\delta$'s there is a uniform bound on the fixed points of the respective maps strictly below $\delta$. Otherwise restricting each approximation to one of those smaller fixed points plus one would give (*). Beyond a bound, all such $\delta$'s therefore have cofinality $\omega$. If $\operatorname{cf}\delta>\omega$, closing an arbitrary ordinal below $\delta$ under the map for $\omega$ steps would produce cofinal fixed points below it.

Requiring fixed points of uncountable cofinality at the outset loses that requirement at the witness supplied by (4). In particular, the occurrence of a fixed $\alpha$ in the triple does not permit testing the next column at that same $\alpha$. One needs an additional argument that uses the embeddings beyond merely testing a finite list of predicates with the extra prediction.
