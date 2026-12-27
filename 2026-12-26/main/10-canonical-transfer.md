# A determinacy model at the I0 height

> Working draft · [Series index](README.md) · [Results and scope](../README.md)
>
> The model input from *A canonical model of set theory* is conditional. See [the separate check](../cross-checks/i0/01-audit.md).

We use theorems of the manuscript *A canonical model of set theory* (Berkeley Inner Model Theory Group, 26 December 2026) as inputs. The additional argument uses [Cramer's inverse limit reflection](https://sites.math.rutgers.edu/~ssc127/papers/i0reflection.pdf), Definition 3.2 and Theorem 3.7. No proper class of supercompacts in the surrounding universe is assumed.

## The setup

Work in ZFC with I0 at $\lambda$, the supremum of the critical sequence. Write $X=V_{\lambda+1}$, $M=L(X)$ and $J:M\to M$ for the embedding. Use $H=J_\Theta(X)$ in the Jensen sense with $\Theta$ computed in $M$. For facts about the bounded levels, see [01](01-escape-and-stationarity.md). We reserve $J$ with no ordinal subscript for the embedding.

For any elementary $r:V_\lambda\to V_\lambda$ of critical point $\rho$ with critical orbit cofinal in $\lambda$, we have $V_\rho\prec V_\lambda$. For any formula with parameters in $V_\rho$, the least height containing a witness for the formula as evaluated in $V_\lambda$ is fixed, hence below $\rho$. The critical points are inaccessible by the derived normal measures and their images. The same reasoning applies at the finite critical images using the shifted maps. Thus $V_\lambda$ models ZFC. It even sees a proper class of extendible cardinals. At any critical image, ordinary powers of the corresponding shifted map restrict to the required embeddings on each bounded level, and these restrictions are sets in $V_\lambda$. This also gives the supercompactness instances needed in the manuscript.

Put

$$
 W=N^{V_\lambda},\qquad
 B=\{A\subseteq W:\forall\gamma<\lambda\ (A\cap V_\gamma\in W)\}.
$$

Here $N$ is given by the parameter-free definition in the manuscript. By Proposition 2.4, Corollary 2.11 and Theorem 2.8, $W$ is closed under countable sequences belonging to $V_\lambda$, satisfies $\mathrm{AD}_{\mathbb R}$, and for its sets the ambient club filter on countable samples restricts to a normal fine ultrafilter. $W$ is transitive of height $\lambda$, $B\subseteq X$ is transitive and $B\cap V_\lambda=W$. In particular $W\in B$.

## Two choices of upper model

The basic choice is $K_0=L(B)$. A useful variant is

$$
 K=L(B)[F],\qquad
 F(A)\ \longleftrightarrow\
 A\subseteq [W]^{\le\omega}\ \text{and $A$ contains a club in }[W]^{\le\omega}.
$$

We use countable subsets including finite ones, and the external club predicate, expressed by closure under a countable family of finitary operations. All such families and countable enumerations of subsets of $W$ have graph codes in $X$, so this predicate on $M$-sets is absolute between $M$ and the ambient ZFC universe. Use the relative constructible hierarchy with transitive base $B$ as a set and unary predicate $F$ restricted to the elements of each level. There is no requirement to include the full external filter as an element. This is the standard set-predicate construction internal to $M$. It yields a transitive inner model of ZF with the predicate amenable. Indeed, reflection for formulas on the increasing hierarchy, relativizing in $M$ to the definable class with its predicate, gives Separation and Replacement. Power Set follows by bounding construction stages of the existing subsets of a set in $M$. The predicate becomes a set on any set domain of the inner model.

### Localization to levels below $\Theta$

If there is $z\in K\cap V_\lambda$ outside $W$, it occurs in the displayed hierarchy at a stage $\beta<\Theta$. To see the bound, work in $M$ and take a sufficiently large transitive set structure containing the relevant construction through a stage with $z$. Take a Skolem hull including all elements of $X$, $X$ itself and finitely many relevant parameters. Use a hull of size at most a surjective image of $X$. To supply witnesses in the structure for each question with parameters in the current hull, allow a fresh $X$-parameter and take the witness with least ordinal definition code using that parameter whenever possible. Keep all these values. Iterate countably many times. The ordinal definition codes can be taken over a common set level of $L(X)$ containing the structure. This avoids a choice function on arbitrary families in $M$.

The collapse fixes $X$ pointwise and as a set, fixes $B$ and $W$, and fixes $z$. It preserves the actual $F$ test. Every countable subset of $W$ is in the hull, by coding its enumeration in $X$, and the same is true of all operation codes. In the collapsed structure all quantifiers needed in the test range over the unchanged low sets. Thus the collapsed construction is the actual construction through the collapsed stage, by induction and truth for set structures. This stage is below $\Theta$ by the size of the hull. The argument with no predicate is immediate as well.

The resulting bounded construction is in $H$. Indeed each level up to $\beta$ and the whole recursion have transitive closures surjected by $X$ in $M$, using ordinal indices below $\Theta$ and finite tuples of base parameters. Use flat coding and the fact that every $M$-subset of $X$ is in $H$. Thus the failure can be expressed in some sufficiently high good $J_\alpha(X)$ with $\alpha<\Theta$ by the existence of an actual construction sequence and such a $z$. The computation of $W$ uses only satisfaction over the set $V_\lambda$. We may include all bounded satisfaction records as part of the assertion.

### The smaller height

By inverse limit reflection choose $\bar\lambda,\bar\alpha<\lambda$ and an elementary map

$$
 J_{\bar\alpha}(V_{\bar\lambda+1})\longrightarrow J_\alpha(V_{\lambda+1})
$$

of the indicated pointed structures, given on the base by an inverse limit. We need only preservation of the sentence asserting the failure. The ordinal $\bar\lambda$ is the supremum of the strictly increasing critical points of the component maps on $V_\lambda$. Each such point $\rho$ has $V_\rho\prec V_\lambda$ as above. For this use a smaller first critical supremum is excluded by the ZFC Kunen theorem, by restricting to the corresponding fixed rank two steps above it. Hence

$$
 \operatorname{cf}(\bar\lambda)=\omega,\qquad V_{\bar\lambda}\prec V_\lambda,\qquad
 \bar W=N^{V_{\bar\lambda}}=W\cap V_{\bar\lambda}.
$$

The critical observation is

$$
 \bar B=\{A\subseteq\bar W:\forall\gamma<\bar\lambda\ (A\cap V_\gamma\in\bar W)\}
       =\mathcal P^W(\bar W)\in W.
$$

The set $\bar W$ is an internal rank segment of $W$. Each $A$ on the left is the union of its restrictions along a countable cofinal sequence in $\bar\lambda$. That sequence of restrictions belongs to $V_\lambda$, hence to $W$ by countable closure. The converse follows by Separation in $W$. The predicate in the smaller calculation is exactly the external club predicate for countable sets of $\bar W$ as computed in $V_\lambda$, since its operation codes are subsets of $V_{\bar\lambda}$. Its restriction to $W$ is an element of $W$ by Theorem 2.8 of the manuscript. This is where it matters that the sample space is $\bar W$, not the larger $\bar B$.

Consequently the reflected hierarchy with base $\bar B$ and that predicate through every indicated stage below $\lambda$ is computed inside $W$, by absoluteness of the constructible recursion from a common transitive base and an agreeing predicate. Every element of its intersection with $V_{\bar\lambda}$ belongs to $\bar W$. This contradicts the reflected failure.

### Conclusion

Both choices of upper model give

$$
 V_\lambda^K=W,\qquad V_{\lambda+1}^K=B.
$$

The second equality follows by restricting any $K$-subset of $W$ to bounded ranks and using the first. The model $K$ satisfies $\mathrm{AD}_{\mathbb R}$ since payoff sets, strategies and runs for games on the reals all have bounded rank below $\lambda$. It also satisfies DC. A countable sequence of elements of $B$ in the ambient universe is coded by a single member of $B$ via tagged union, since every bounded restriction is given by countably many bounded restrictions in $W$ and $W$ is countably closed there. Every nonempty set in $K$ is an image in $K$ of some ordinal times $B$, by definition codes using finitely many base parameters (the single predicate is available). For a total relation, use its pullback to the parameters, choose the least available ordinal at each step in the outer universe and a corresponding member of $B$. The member sequence lies in $K$, so the sequence of least ordinals can be reconstructed recursively there. Alternatively, do this for each countable dependent choice problem by choosing at each step the least ordinal which permits *some* next member of $B$.

The external $J$ acts elementarily on this inner model since it preserves the definitions and $\lambda$. To see its restriction to $W$ belongs to $B$, first take an extendible $\delta$ of $V_\lambda$ strictly below its critical point. Such a $\delta$ exists since the least extendible of $V_\lambda$ is fixed, or one can pass to a later shift. Theorem 3.7 of the manuscript gives $\delta$-approximation for $W$ in $V_\lambda$. For every $W$ set $a$, the graph of $J|a$ belongs to $V_\lambda$ and has entries in $W$. Its intersection with every small $W$-sample belongs to $W$. Indeed project the sample to its first coordinates in $a$, call the result $s$, and take in $W$ a surjection $u:V_\xi^W\to s$ with $\xi<\delta$. The empty case is automatic. Then $J(u)\in W$ and $J(u)(v)=J(u(v))$ for $v\in V_\xi^W$. Taking all pairs $(u(v),J(u)(v))$ gives the desired graph on $s$ in $W$. Thus all bounded restrictions belong to $W$, and the full graph on $W$ is in $B$ by rank coding.

The action on $B$ is recovered by the usual union formula on its bounded restrictions. This gives an actual internal I1-type map on $V_{\lambda+1}^K$ and an **external** elementary self-map of $K$. No self-embedding of the entire universe is asserted to be definable in that universe.

## The club conclusion in $K$

Every $A\in K$ with $A\subseteq [W]^{\le\omega}$ either contains or misses an external club. The same localization and reflection work, replacing the alleged low new set by a failure of this dichotomy. In the hull include $A$ as one parameter. Its entire transitive closure is fixed by the collapse since every countable subset of $W$ and its elements are in the hull. At the lower height the resulting $\bar A$ belongs to $W$, so the required dichotomy follows from the manuscript's Theorem 2.8 applied to $\bar W$. Since the predicate is present in $K$, the restriction of the external club filter is a normal fine countably complete ultrafilter in $K$ on $[W]^{\le\omega}$. In fact diagonal closure for set-indexed families follows from the external club rule in ZFC. This filter is not claimed to be generated by the clubs coded internally.

This result gives a route to extending the domain of the fine measures via countable products. It does not by itself prove that $\omega_1$ is supercompact in $K$, or that a set coding the entire external I0 embedding belongs to $K$.
