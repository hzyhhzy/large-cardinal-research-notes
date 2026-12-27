# How much Power Set can the conditional model retain?

[Overview](README.md) · [Base theory and model construction](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/Restricted-Power-Set.md) · [Chinese guide](README.zh-CN.md)

The full ZF proof uses sets of subsets. Which of these sets have to exist for the proof to go through? Two extensions of the [restricted Power Set result](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/Restricted-Power-Set.md) narrow the gap. This page summarizes paper arguments. The linked numbered notes contain the detailed derivations.

## 1. The theories being compared

Start with ZF without Power Set, keeping full Separation and Replacement and adding Strong Collection. Write $T_L$ for this base with Power Set required inside the constructible universe $L$. Write $T_{\mathrm{ord}}$ for the same base with Power Set required for every ordinal in the ambient universe. The latter requirement is equivalent to Power Set for every well-orderable set, by transporting subsets along a well-order.

For a set $Y$, write $\Theta(Y)$ for the least ordinal onto which no subset of $Y$ maps. In the absence of full Power Set, the existence of this ordinal is a separate assertion. The word *internal* below refers to the subsets and functions belonging to the model in question.

| Assumptions | Conclusion in these notes |
| --- | --- |
| Full ZF | [No proto-Berkeley cardinal](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md). |
| $T_{\mathrm{ord}}$ and existence of $\Theta(\mathcal P(\alpha))$ for every ordinal $\alpha$ | [No proto-Berkeley cardinal](main/94-ordinal-tests.zh-CN.md). |
| $T_{\mathrm{ord}}$ alone or $T_L$ alone | The exclusion is open here. The [conditional construction](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/Restricted-Power-Set.md) yields a model of both theories with a club Berkeley cardinal under additional assumptions. |

### Arithmetic and proof-theoretic strength

All three base theories $T_L$, $T_{\mathrm{ord}}$ and ZF prove exactly the same first-order arithmetic sentences. They also prove well-foundedness for the same recursive well-orders, so they have the same proof-theoretic ordinal under the convention of taking the supremum of the order types of provably well-founded recursive orders.

Here are the two arguments. ZF proves the axioms of $T_{\mathrm{ord}}$. In $T_{\mathrm{ord}}$ one can collect the constructible subsets of an ordinal, bound their first levels of appearance by Replacement and recover the collection at a later constructible level. The canonical well-order of $L$ then gives Power Set in $L$. This proves the axioms of $T_L$. In turn, $T_L$ proves every relativized ZF axiom in $L$. Arithmetic statements agree between $L$ and the ambient universe. For a recursive well-order the ordinal ranking obtained in $L$ still certifies well-foundedness in the ambient universe. See [the argument for $L$](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/Restricted-Power-Set.md#1-what-the-base-theory-proves) and [the extension to $L[A]$](main/99-powers-of-ordinals.zh-CN.md).

**Equal proof-theoretic ordinals alone would not imply arithmetic equivalence.** For example, adding the true arithmetic sentence $\operatorname{Con}(\mathsf{ACA}_0)$ to $\mathsf{ACA}_0$ preserves this ordinal by [Kreisel’s theorem, as stated in Walsh, Theorem 1.2](https://arxiv.org/pdf/2209.09765#page=2). The consistency sentence is new by Gödel’s second incompleteness theorem. Here the interpretation in $L$ proves arithmetic equivalence independently.

These comparisons concern the base theories. Already $T_L$ **with** a proto-Berkeley cardinal proves that $L$ has an inaccessible cardinal, hence that there is a transitive set model of ZFC. See the [last part of the model paper](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/Restricted-Power-Set.md).

## 2. A sufficient extra bound for the obstruction

Suppose $T_{\mathrm{ord}}$ holds and every $\mathcal P(\alpha)$ has a $\Theta$ bound. The proof in [note 94](main/94-ordinal-tests.zh-CN.md) uses the recursion

$$
P_i=\prod_{\xi<i}\theta_\xi,\qquad \theta_i=\Theta(P_i).
$$

Each product element can be coded by a subset of an ordinal, which gives the required bound at each stage. For an ultrafilter $D$ on $i$ such that the quotient is well-ordered, assign the value

$$
R_i(D)=\operatorname{otp}(P_i/D)<\theta_i .
$$

The [product comparison](main/93-product-rank.zh-CN.md) makes this value increase strictly when a suitable embedding fixing $i$ moves $D$. In particular, preserving a value forces preservation of the corresponding ultrafilter. This argument does not require that distinct ultrafilters always have distinct values.

The key set-existence issue is how to test a countable list of values without forming the set of all ultrafilters. For a proposed list $F$ and each pair $(S,n)\in\mathcal P(i)\times\omega$, ask whether some ultrafilter omits $S$ and has value $F(n)$. Strong Collection gathers a set containing a witness for every affirmative case. A map preserving this record and the list must fix each relevant witness by strict increase. Applying the test to the fixed points of the map gives the required local witnesses. Sections 4–5 of [note 94](main/94-ordinal-tests.zh-CN.md) then use two increasing maps and one countable list to contradict the definition of a least critical point.

Thus, in **any** model of $T_{\mathrm{ord}}$ with a proto-Berkeley cardinal, some ordinal $\alpha$ must have the following property. For each ordinal $\gamma$ in the model there is a partial surjection from $\mathcal P(\alpha)$ onto $\gamma$ in that model.

## 3. The model and its exact threshold

For a sufficient starting hypothesis, work in ZF and assume a totally Reinhardt $\lambda$ together with an elementary embedding

$$
p:V_{\lambda+1}\longrightarrow V_{H+1},\qquad
\operatorname{crit}(p)=\lambda,\qquad p(\lambda)=H.
$$

The [paper](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/Restricted-Power-Set.md) gives the precise hypothesis and a weaker sufficient variant. Their consistency is unsettled here. In the transitive set model $N$ constructed there, $\lambda$ is the unique Berkeley cardinal and is club Berkeley. Two further conclusions concern this **particular** $N$.

1. For every ordinal $\eta$ of $N$, the set of all its internal subsets belongs to $N$.
2. The first ordinal $\alpha$ for which $\Theta(\mathcal P(\alpha))$ fails to exist in $N$ is exactly $\lambda$.

In symbols,

$$
 N\models\quad
 \forall\alpha\in\mathrm{Ord}\quad
 \bigl(\Theta(\mathcal P(\alpha))\text{ exists}\ \longleftrightarrow\ \alpha<\lambda\bigr).
$$

In particular, for each ordinal $\gamma$ of $N$ there is a partial surjection from $\mathcal P(\lambda)$ onto $\gamma$ in $N$. These are separate existence assertions. They do not give a single function enumerating all ordinals. A second power set at $\lambda$ would collect codes for every prewellordering on a subset of $\mathcal P(\lambda)$, giving a uniform bound by Replacement. Thus $\mathcal P(\mathcal P(\lambda))$ fails to exist there.

### Where the extra information comes from

[Note 95](main/95-ordinal-powers.zh-CN.md) proves the first claim. Put $X=V_{\lambda+1}$. Work in the ambient rank segment used for the construction. At a supposed first failure $\eta$, every shorter initial segment of every internal subset of $\eta$ has a name using a member of $X$ in one common coding table. From the restriction of an embedding to $V_\lambda$ one can recover its action on these names. Taking the union of the transported initial segments recovers its action on the whole subset. A recursion of length $\lambda$ then chooses successive nonempty families avoiding all images of earlier families. An embedding fixing the recursion sends a member at its critical point to a later family, contrary to that avoidance requirement.

[Note 128](extensions/128-first-theta-exact.zh-CN.md) proves the second claim. The coding tables give an internal set of possible restrictions of the external maps at each specified ordinal. Assuming a bound at $\lambda$, the proof constructs a sequence of products in which each stage accommodates the preceding quotient order types. The action on the smaller ordinals determines the action up to the proposed bound. A covering argument then produces a partial surjection onto that very bound. Below $\lambda$ the opposite conclusion follows by taking a critical point above the smaller ordinal and fixing a proposed surjection onto $\lambda$.

The general argument of Section 2 gives *some* failure of the bound. Locating the first failure at $\lambda$ uses the coding available in the conditional model. [Notes 129–137](extensions/README.md) explain the limits of the current generalizations.
