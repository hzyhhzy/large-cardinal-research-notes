# 47. What the paired-seed table argument can and cannot do

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

A check of [the paired-seed construction](../reinhardt/49-paired-seeds-and-true-tables.md). The following obstacle is elementary. No inconsistency is asserted.

## A shorter genuine prefix, with all first-order data

Suppose we have a high regular cardinal C such that no partial map from the power set of η to C is cofinal, and

$$
 H:V_C\longrightarrow\mathcal P(\eta).
$$

Assume that equality of values preserves the ordinary properties of a parameter expressed in some given first-order language with constants, including each of the following tests, one per ξ below η. Is the parameter a table on some rank with entries subsets of η, and does its ξ-th bit agree **throughout its domain** with the ξ-th bit of H? These tests must be separate; uniform access to their truth sequence is not assumed.

Let ρ be least such that the range on $V_\rho$ is the whole range. The first rank realizing each value is bounded by hypothesis, so $A=H|V_\rho$ belongs to $V_C$. Since $H(A)$ is in the range of A, some $b\in V_\rho$ has $H(b)=H(A)$. All the tests transfer, so $b=H|V_\delta$ for $\delta<\rho$. Its range is strictly smaller. It also meets every first-order test that A meets in the given language.

If a set of such functions is a constant available for the tests of **every one of them**, one gets an immediate contradiction. Minimize ρ among the functions. Ask if the given table extends to one of the named functions with precisely the same range as the table. This holds of A and then of b, impossible. This proof also works if each one has access to an individually chosen subfamily containing it.

## A test model for the missing step

In ZFC one can satisfy all of the above hypotheses *before* the common-constant assumption, with an arbitrary prescribed set z available as a constant. Take η to be ω and C any sufficiently large regular cardinal above the continuum. For each z pick a sufficiently large rank $V_\theta$ containing z and $V_{C+\omega}$. For $a\in V_C$, put

$$
 H_z(a)=\{n\in\omega:V_\theta\models\varphi_n(z,a,C)\},
$$

where the formulas range over all first-order formulas with the indicated parameters. For each n separately the test about a table's n-th bit is itself such a formula; substitute the fixed formula in the test. Every specified first-order property with z as a constant is tested. The rank initial segments, truth of individual formulas, and proper range bounds have the required meanings. The collection of these H's is a set by separation on the set of functions, even when z ranges over the universe. None of the labels has to encode truth in the presence of the collection itself. The choice of θ can be uniform in z and can include any fixed finite further parameters, by treating them as part of z.

Thus the freedom to prescribe **any** z before choosing a function gives no general way to get the common constant or an exact self-description. This applies also to a tuple of arbitrarily many earlier guesses treated as one z. A successful diagonal argument must exploit some feature outside this model. In [49](../reinhardt/49-paired-seeds-and-true-tables.md), examples worth distinguishing are the direct images of additional parameters, closure under applications with the actual lower maps, and a uniform filter comparison on the full ground set. The toy construction claims none of these.

## Two traps in approximating a common constant

If rows of a predicted list code all earlier acceptable functions, their minimum coverage ranks can be made nondecreasing. The first time a minimum does not change, one would like to be able to recognize that the current function predicted the row whose information is being used. Keeping only functions and omitting their predictions omits that check. Keeping a complete next prediction inside that very row is circular. If only finite approximations are kept, a short table can change with the approximation. Even for one fixed A the value $H(A)$ can vary between witnesses since A only records the action on its **domain**. Adding this value to the invariant makes the shorter table stable, but its own next value is then absent unless separately forced.

One can instead try approximations through all ordinals below a regular ν above C. Any fixed family of fewer than ν shorter prefixes admits the cofinal pigeonhole step. A new problem is that equality of types need not preserve the test at an arbitrary approximation stage. Naming every such ordinal below ν in the type destroys the original smallness bound. Even when the approximation height itself is fixed by an embedding, a prefix of precisely that length need not include the entry at that length. These observations are checks on proposed arguments and do not preclude the use of the genuine witnesses.
