# Elementary embeddings and determinacy

[中文导读](README.zh-CN.md) · [Repository home](../README.md) · [Earlier research notes](../2026-12-25/README.md) · [The separate Berkeley argument](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)

This archive contains **958 working papers and notes** and one finite verification program. Three questions tie them together. What information survives iteration of an elementary embedding? Which witnesses can be chosen simultaneously without choice? What follows if a family of embeddings is required to preserve more of its own structure?

**These notes give no contradiction from I0, I1, Reinhardt or rank Berkeley.** The proposed stronger principles come with conditional lower bounds. The results below describe the arguments in the drafts, including proofs of known results and proposals awaiting independent checks. None of this archive has been formalized in Lean. The [Lean project](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/lean/README.md) covers the separate Berkeley argument.

## Selected results

| Question | Conclusion in the draft | Where to start |
| --- | --- | --- |
| What survives the finite I0 expansions? | The models strictly decrease to the original model. The first expansion adds no functions on the original base whose individual values belong to that model. | [Main 22](main/22-intersection.md) |
| Can ordinal fixed points distinguish two expansions? | For proper witnesses on the same base, inclusion between expansions is equivalent to reverse inclusion of the classes of fixed ordinals. | [Limit models 127](limit-models/127-global-stationary-spectrum.md) |
| How much choice survives in an intersection? | In three specified iterations the intersection satisfies ZF and DC, with choice for sequences of length $\theta$ exactly when $\theta<\mathfrak b$. | [Iterations 69](iterations/69-choice-threshold.md) |
| How long is the first quotient by the Solovay measure? | Under real determinacy, the quotient of all $\omega_1$-valued functions has order type $\Theta$. A further regularity condition governs simultaneous representatives. | [Determinacy 145](determinacy/145-rank-without-dc.md) |
| Do lifts of all finite restrictions yield a single lift? | The least rank Berkeley construction gives a cofinal elementary map with lifts at every finite stage and no elementary extension to the next power set level. | [Rank embeddings 65](rank-forks/65-tree-of-approximations.md) |
| What follows from one more return requirement? | Under the successor requirement, the rank segment itself models ZF with unboundedly many instances of the preceding requirement. | [Families 165](stronger-ranks/165-iterating-the-measure-test-inside-one-family.md) |

## 1. Iterations of I0 and I1

**Intersections, stationary sets and fixed points.** In an ambient model of ZFC let $J:M\to M$ be a proper I0 witness, with $X=V_{\lambda+1}$ and $M=L(X)$. Set $J_0=J$, $J_{n+1}=J_n\cdot J_n$ using application, and $N_n=M[J_n]$. [Main 20](main/20-single-nonreflection.md)–[23](main/23-stationary-spectrum.md) give

$$
 N_{n+1}\subsetneq N_n,\qquad \bigcap_{n<\omega}N_n=M.
$$

More precisely, if $f\in N_0$ has domain $X$ and $f(x)\in M$ for each $x$, then $f\in M$. The difference between the expansions can still be detected at $\Theta^M$. For one fixed regular cofinality, a family of tests recovers the ordinal action of $J_n$ from the unique stationary alternative in $N_n$. A related argument gives a single stationary set that fails to reflect at every lower point of uncountable cofinality in the indicated models.

For proper witnesses $J,U$ on the same original base, [Limit models 127](limit-models/127-global-stationary-spectrum.md) gives

$$
 M[U]\subseteq M[J]\quad\Longleftrightarrow\quad
 \operatorname{Fix}(J)\subseteq\operatorname{Fix}(U).
$$

The fixed points range over all ordinals. [Note 130](limit-models/130-changing-generators.md) considers changing the generating witness at each step while preserving the ordinal action at the first $\omega$ limit.

**Subsequences and individual coordinates.** In the [Prikry presentation at the first limit](iterations/03-prikry-presentation.md), $M=G[\vec x]$. The models $M_A=G[\vec x_A]$ satisfy $M_A\cap M_B=M_{A\cap B}$, and inclusion corresponds to inclusion of index sets modulo finite differences. A different construction with bounded seeds can distinguish even a single coordinate, with $x_i\in K[A]$ exactly when $i\in A$. See [Iterations 04](iterations/04-intermediate-models.md), [58](iterations/58-exact-bounded-intersection.md) and [90](iterations/90-coordinate-bases.md).

[Main 31](main/31-many-factors.md)–[32](main/32-linear-support.md) construct an application root $w_S$ for each odd subset $S$ of $r$ coordinates, giving $2^{r-1}$ distinct roots. In the full-base models of those notes, $w_S\in D_A$ exactly when $S\subseteq A$. [Iterations 21](iterations/21-block-powers.md) shows that other constructions can give more roots. The [verification program](iterations/32-check-roots.cjs) accompanying [the bounded counts](iterations/32-bounded-counts.md) checks finite terms only.

**A threshold for choice.** The intersection $W$ of [Iterations 68](iterations/68-diagonal-support.md)–[69](iterations/69-choice-threshold.md) comes from an I2 iteration of the universe, the bounded-seed iteration of an I1 witness, or the indicated sparse I0 system with bounded seeds. Write $\mathfrak b$ for the least size of a family unbounded in $\omega^\omega$ under eventual domination. The draft obtains $W\models\mathrm{AC}_\theta$ exactly for $\theta<\mathfrak b$, where $\mathrm{AC}_\theta$ asks for a choice function for every $\theta$-sequence of nonempty sets. This is a different intersection from $\bigcap_n N_n$ above.

## 2. Real determinacy, measures and simultaneous choices

Here $\Theta$ is the least ordinal which is not a surjective image of the reals. Let $m$ be the Solovay measure on the at most countable subsets of the reals. Write $T_U(\xi)$ for the linear order of $\xi$-valued functions modulo an ultrafilter $U$, and $J_U(\xi)$ for its order type when well-founded.

- **One quotient.** [Determinacy 141](determinacy/141-real-rank-game.md) and [145](determinacy/145-rank-without-dc.md) use a rank game in $\mathrm{ZF}+\mathrm{AD}_{\mathbb R}$ to obtain $J_m(\omega_1)=\Theta$. All points below $\Theta$ have representatives. The ability to supply a single table of representatives for every given $g:\mathbb R\to\Theta$ is equivalent to regularity of $\Theta$.
- **Two quotients.** The natural section map from the product quotient to $T_m(\Theta)$ has exactly the classes with bounded representatives as its image. Without full DC, surjectivity is equivalent to $\operatorname{cf}(\Theta)=\omega$ or regularity of $\Theta$. With DC only the regular case remains. Well-foundedness of the orders is a separate issue. See [142](determinacy/142-regular-fubini.md) and [145 §§4–5](determinacy/145-rank-without-dc.md).
- **Ordered products and projections.** [139](determinacy/139-first-high-fixed.md), [150](determinacy/150-arbitrary-countable-support.md) and [151](determinacy/151-closed-projections.md) analyze the order types of products, the positions of projections and minimal finite supports. The [series guide](determinacy/README.md) identifies the classical classifications by Solovay, Kunen and others. [148](determinacy/148-long-table-criterion.md)–[149](determinacy/149-simultaneous-projections.md) examine a characterization of real determinacy over $\mathrm{ZF}+\mathrm{AD}^+$ by the absence of an injection from $\Theta$ to $\mathcal P(\mathbb R)$.
- **Transfer between models.** [Main 10](main/10-canonical-transfer.md) and [12](main/12-determinacy-with-i0.md) use specified results of *A canonical model of set theory* in an attempt to obtain, from an outer I0 hypothesis, a model of real determinacy with internal I0 and a self-embedding of its own $V_{\lambda+2}$. The [separate check](cross-checks/i0/01-audit.md) concerns the transfer, not the external manuscript. [Determinacy 13](determinacy/13-bounded-memory.md) changes the base. [Note 14](determinacy/14-measure-sharp.md) explains the extra strength required for a measure on the larger base.

## 3. Rank Berkeley and Reinhardt

Rank Berkeley concerns embeddings of rank segments. The [earlier proof for ordinary Berkeley](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md) uses other transitive sets as well. The Reinhardt series works in ZFR, allowing the symbol $j$ in Separation and Collection and requiring $j:V\to V$ to be elementary for the language of membership.

- **Two prediction functions.** Let $\delta$ be the least rank Berkeley cardinal. For cofinally many $c<\delta$, [Rank embeddings 50](rank-forks/50-two-laver-functions.md) constructs two ordinal-definable functions $f,g$. For each pair of ordinal-definable targets $Z,z$ with $z\in V_\delta$, one can find witnesses $d$ at arbitrarily high ranks with $\operatorname{crit}(d)=c$, $d(f)(c)=Z$ and $d(g)(c)=z$ simultaneously. The witness can depend on the pair.
- **The limit of local agreement.** In [note 65](rank-forks/65-tree-of-approximations.md) the natural image of a tree acquires a branch while the original tree has none. This blocks the lift of the entire map even though the finite restrictions have realizations. A separate descent tree cannot start if the rank of the root reaches the proposed upper bound. See [66](rank-forks/66-simultaneous-root-pullback.md) and the [series guide](rank-forks/README.md).
- **A common cutoff under iteration.** [Reinhardt 14](reinhardt/14-all-iterates-and-inaccessibility.md) compares definable partial surjections for different iterate predicates on one fixed external base. The first missed ordinal is the same and is strongly inaccessible in the specified $\mathrm{HOD}_j$. [Note 49](reinhardt/49-paired-seeds-and-true-tables.md) produces a strictly shorter table that passes all available tests. [Main 47](main/47-table-check.md) explains how it can still miss values. [Reinhardt 61](reinhardt/61-first-zero-and-critical-image.md) and [Main 50](main/50-first-zero-records.md) constrain the first zero and the image of the critical point. The remaining jumps over intervals have not been excluded.

## 4. Proposed stronger principles

[The two equations](stronger-ranks/07-stationary-equations.md) govern families of self-embeddings of $V_\Theta$ preserving a given predicate. The maps have a common critical point $d$. Order them by the first image $i(d)$ and let $S$ be the set of these images. The original rule requires $S$ stationary and

$$
\begin{aligned}
i<j&\ \Longrightarrow\ (i\circ j)\restriction V_{d+1}=j\restriction V_{d+1},\\
i<j<k&\ \Longrightarrow\ (j\cdot k)\cdot i=i .
\end{aligned}
$$

The first equation uses ordinary composition and the second uses application. [Families 165](stronger-ranks/165-iterating-the-measure-test-inside-one-family.md) starts with unbounded $S$ and iterates a test using the common measure $D$. Start with $S^0=S$. At the successor step retain the first images for which $S^\alpha\cap i(d)\in i(D)$, and intersect at limits. Require such a family with $S^\alpha\ne\varnothing$ for each predicate, and call the principle $R_\alpha(\Theta)$. For fixed $\alpha$ the proposed implication is

$$
 R_{\alpha+1}(\Theta)\quad\Longrightarrow\quad
 V_\Theta\models\mathrm{ZF}+\text{“unboundedly many }d\text{ satisfy }R_\alpha(d)\text{”}.
$$

This gives a transitive-model lower bound. [79](stronger-ranks/79-no-return-of-an-entire-member.md)–[80](stronger-ranks/80-the-second-jump-must-drop.md) rule out requiring the return of an entire member map in the specified sense. [155](stronger-ranks/155-one-label-and-the-existential-predicate-test.md) and [158](stronger-ranks/158-unlabelled-compactness-is-strictly-weaker-for-actual-rows.md) show why an additional label matters at a countable limit. The consistency of the proposed principles remains open here.

[Incoming maps 142](incoming/142-pure-counterexamples-in-the-real-rank-and-its-inner-model.zh-CN.md) compares two models arising from one stationary family. Let $r(N,d)$ be the first rank in $N$ of a transitive set containing $d$ as an element and admitting no elementary self-embedding with critical point below $d$. The draft gets $d+1$ in the outer $V_\Lambda$ and $d+2$ in the indicated inner model $W_0$. A counterexample at that rank can be a particular transitive set. This does not rule out self-embeddings of the entire rank segment.

## 5. Weakening Power Set

[A separate comparison](weaker-power-set.zh-CN.md) considers ZF without Power Set, retaining Separation and Replacement and adding Strong Collection. From this theory with Berkeley it attempts to obtain a transitive set model of ZFC with a measurable cardinal. The use of the Dodd–Jensen core model needs further checking. The note also examines a particular construction from I0 in which even proto-Berkeley fails. That obstruction applies only to the specified construction. See the [earlier comparison of Power Set axioms](../2026-12-25/Power-Set.md) for the precise base theories.

## Complete index

| Subject | Series and number of notes |
| --- | --- |
| Iteration and intersections | [Main series · 50](main/README.md) · [Iterations · 149](iterations/README.md) · [Limit models · 130](limit-models/README.md) |
| Local embeddings and proposed contradictions | [Early rank Berkeley · 7](rank-berkeley/README.md) · [Rank embeddings · 66](rank-forks/README.md) · [Rank-into-rank games · 5](rank-into-rank/README.md) · [Reinhardt · 61](reinhardt/README.md) |
| Determinacy and stronger hypotheses | [Determinacy · 151](determinacy/README.md) · [Sampling and extensions · 8](principles/README.md) · [Families of embeddings · 168](stronger-ranks/README.md) · [Incoming maps · 152](incoming/README.md) |
| Supplementary material | [Checks and variants · 10](cross-checks/README.md) · [Weaker Power Set · 1](weaker-power-set.zh-CN.md) |

Numbers are local to each series. The original notes are in English or Chinese. Each series guide points to revisions, counterexamples and outstanding steps. For example, the [bounded game](rank-into-rank/02-bounded-tail-game.md) still lacks its first uniform bound, and the [last short-map argument](incoming/152-short-outer-ladder-proof-sketch.zh-CN.md) is an outline. External manuscripts are cited separately and are not distributed here.
