# Indiscernible cuts and the limit of an extension sequence

> Working draft · [Series index](README.md) · [Results and scope](../README.md)
>
> See also [the two equations](../stronger-ranks/07-stationary-equations.md) for the later version of the proposal.

This is the last strengthening considered before changing focus. As of this note no relative consistency proof exists. A barrier to extending the sequence at the least witness is recorded below.

Assume a closed $\theta$ and a single increasing sequence

$$
 \theta=\theta_0<\theta_1<\cdots,\qquad \Gamma=\sup_{n<\omega}\theta_n
$$

of limit heights, spaced by more than $\omega$. For every colour $A\subseteq V_\theta$ require some $\kappa<\theta$ such that for each $\kappa<\alpha<\theta$ there is a normal sampler on $V_\Gamma$ as in [04](04-arbitrary-ranks.md). Also require for

$$
  \rho_i(M)=\operatorname{otp}(M\cap\theta_i)
$$

that the distribution of every finite increasing tuple $(\rho_{i_0},\ldots,\rho_{i_m})$ be independent of the increasing list of indices. Distributions mean equality of pushforward ultrafilters. There is no assignment of ultrafilters indexed simultaneously by all the external colour parameters. The height sequence is common to all these requests.

Each $\rho_i$ has the same club test as $\rho_0$, by the earlier argument and equality of distributions. Their supremum $\sigma=\operatorname{otp}(M\cap\Gamma)$ therefore has the same club test. Countable completeness is enough. Thus $V_\theta\prec V_\Gamma$ and the consequences of one sample of [05](05-field-lifts.md) hold. Each projection to target $\theta_i$ for $i>0$ satisfies the additional club test. These projections are actual sets of rank below $\Gamma$. Consequently

$$
 V_\Gamma\models\mathrm{ZF}+\mathsf L(\theta).
$$

Here $\Gamma$ need not be externally regular. The ZF schemes hold by elementarity from $V_\theta$. The unbounded target quantifier for $\mathsf L$ inside $V_\Gamma$ is witnessed by the cofinal cuts. In particular $V_\theta$ is itself a transitive model of ZF with a height satisfying $\mathsf L$.

The $\theta_i$ are order indiscernible over $V_\Gamma$ with any fixed finite list of lifted predicates and parameters from $j[V_\theta]$. Indeed evaluate a formula at such a tuple of ordinals by collapsing to $V_\sigma$. There one sees the corresponding $\rho_i$ and the original predicates restricted to $V_\sigma$. This is an elementary cut of $V_\theta$ for those predicates almost always. The truth value is thus evaluated by membership of the finite tuple of $\rho_i$ in a fixed set of tuples in the ambient universe. Equality of distributions gives the result.

The common sequence must not simply be replaced by a longer one with many countable initial limits internal to the top height. To see the obstruction, suppose some strengthening obtains an increasing list of length at least $\omega\cdot 2$ with the same joint requirements, and that the whole sample construction gives $V_\theta\prec V_\Gamma$. For instance one can keep the club test on $\sigma$. Put $\tau=\sup_{i<\omega}\theta_i<\Gamma$ with sufficient finite padding above $\tau$. Project each sampler to $V_\tau$. The first $\omega$ cuts are preserved, and $\operatorname{otp}(M\cap\tau)<\theta$ almost always by countable completeness. Thus $V_\Gamma$ sees the original countable version at $\theta$, and by elementarity $V_\theta$ sees some instance of that version below $\theta$. This instance is absolute to the ambient universe because its witnesses and all the tests for its fixed final rank have bounded rank. In particular the least countable-version height cannot be an example of this longer version. This rules out the naive *claim of free prolongation at every such height*. It does not, by itself, refute a longer version at a different height.

No derivation of the original countable version from its successive finite projections has been found. In particular the coherent selection of ultrafilters and the universal tests over all subsets of the final rank segment cannot be recovered by asserting that each finite projection has a separate witness.
