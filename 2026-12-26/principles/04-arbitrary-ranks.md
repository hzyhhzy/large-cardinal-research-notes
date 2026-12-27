# Sampling at arbitrary ranks

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

We now use one rule for a whole rank segment rather than separate requirements for its finite levels. The notation $\mathsf B(\theta)$ is local to these notes. It has no connection with ordinary Berkeley cardinals.

## Axiom under investigation

Work in ZF. Let $\theta$ be uncountable and closed as in [the first note](01-sampling.md). For every $A\subseteq V_\theta$ require some infinite $\kappa<\theta$ such that the following holds for each $\kappa<\alpha<\theta$ and each limit $\gamma>\theta+\omega$.

There is an ultrafilter on samples $M\subseteq V_\gamma$ satisfying rules 1, 2, 4 of the first note. Require in addition that almost always

$$
 \sigma_M=\operatorname{otp}(M\cap\gamma)<\theta,\qquad
 \forall\xi\in M\cap\gamma\quad\forall Z\subseteq M\cap V_\xi\
 \exists z\in M\quad Z=M\cap z.
$$

The right-hand representation can be required with $z\subseteq V_\xi$, by intersecting with $V_\xi$ inside the sample. No family of ultrafilters as the outside parameters vary is requested.

The quantifier over $\gamma$ is genuinely unbounded. In contrast, the tests for fixed $\theta,A,\kappa,\alpha,\gamma$ are correctly evaluated inside any limit $V_\delta$ containing all parameters, with $\gamma<\delta$. All quantification, including that over the ultrafilter and tests for its normality, occurs within finitely many additional power sets and tuple codes above $V_\gamma$. The order-type tests can be expressed using order isomorphisms to ordinals at most $\gamma$. The recursive labels take values of rank bounded by that of their inputs. In particular the graphs of all the labels used for one sample are subsets of $V_\gamma$.

## Consequences

By the normality, fineness and collapse proof of the first note, the inverse collapse is almost always elementary

$$
 e_M:V_{\sigma_M}\longrightarrow V_\gamma,\qquad
 e_M(\rho_M)=\theta,
$$

with $\rho_M=\operatorname{otp}(M\cap\theta)<\theta$. To check surjectivity of the collapse onto the claimed domain, each $V_\xi$ for $\xi\in M\cap\gamma$ is in $M$ by elementarity. The displayed trace condition supplies all subsets at each successor step in the collapsed rank hierarchy. At a limit step use the union over the earlier levels. This calculation uses ordinary ranks between set structures and does not assume that $V_\gamma$ satisfies all of ZF.

Projection gives $S_\omega(\theta)$ and all the conclusions of notes 01–03. Here $\theta+\omega\in M$ almost always, and the sample has the correct trace on each fixed finite level $\theta+n$. The ultrafilter is $\kappa$-complete. Indeed each fixed $\xi<\kappa$ is a subset of $M$ almost always, and a list of $\xi$ large events with nonlarge intersection would have a least failed index, constant on a large event by rule 1. For every set $Y$, projection from a sufficiently high $V_\gamma$ onto $Y$ gives a fine multivalued-normal $\kappa$-complete ultrafilter whose samples inject into some $V_\sigma$, $\sigma<\theta$, via the collapse. This holds for arbitrarily large $\kappa<\theta$ by the next paragraph.

For any $\xi<\theta$ use $A=\{\xi\}$. All the resulting self-maps $j$ on $V_\theta$ fix $\xi$. Since the common $\kappa$ can be moved above an arbitrary $\alpha<\theta$ we must have $\kappa>\xi$. By note 03, $\beta=\operatorname{crit}(e_M)=M\cap\kappa$ and $e_M(\beta)=\kappa$. The lower bound $\beta>\xi$ holds almost always, using fineness at $\xi$. Thus given any finite tuple $\vec a$ of parameters in $V_\theta$, any $x\in V_\gamma$, we can realize

$$
 \sigma<\theta,\quad e:V_\sigma\to V_\gamma,\quad
 e\text{ elementary},\quad e(\vec a)=\vec a,\quad
 x\in\operatorname{ran}(e),\quad \operatorname{crit}(e)>\max_i\operatorname{rank}(a_i).
$$

For each $\nu>\theta$ one may take $\gamma$ much larger than $\nu$ and include $\nu$ and a desired element of $V_\nu$ in the range, then restrict the map to the preimage of $V_\nu$. This yields almost supercompactness in [Goldberg, *Measurable cardinals and choiceless axioms*, Section 2.2](https://arxiv.org/pdf/2106.05916#page=6), here with the added lower bound on the critical point. We do not identify this with Woodin's supercompactness in ZF.

The range argument gives $\Sigma_1$ correctness of $V_\theta$ by upward absoluteness from $V_\sigma$ for bounded existential statements with small parameters. It also gives the following useful fact for formulas of arbitrary finite complexity. For every tuple $\vec a\in V_\theta$ and every formula $\psi$, the least ordinal $\nu$ for which $V_\nu\models\psi(\vec a)$, if any, is below $\theta$. Apply the range argument at a higher rank and include this $\nu$ in the range. Its preimage is a witnessing height below $\theta$. The same argument works with $\nu$ required to be a limit ordinal. We do not infer full $\Sigma_2$ correctness from this calculation. An arbitrary unbounded universal assertion in $V_\sigma$ need not hold in $V_\theta$.

## What does reflect to the ambient universe

The property “$\lambda$ is rank Berkeley” calls for a specified elementary self-map at every target rank, with a critical point in a given interval below $\lambda$. If it fails in the universe, its failure for a particular target rank $\nu$ is verifiable in a limit rank $V_\gamma$ above $\nu+\omega$. The failure statement quantifies over candidates whose graphs are subsets of $V_\nu\times V_\nu$. Satisfaction for the relevant set structure is correctly computed there. By the preceding least-height argument, with $\lambda$ and the lower critical-point bound fixed, such a failure occurs already below $\theta$ whenever $\lambda<\theta$. Conversely any failure below $\theta$ is genuine.

Likewise $\mathsf B(\rho)$ for $\rho<\theta$ is absolute between $V_\theta$ and $V$. The downward direction uses locality for each limit target. For the upward direction suppose it fails in $V$. Fix one offending $A\subseteq V_\rho$. For each possible $\kappa<\rho$ take the least bad target height for some $\alpha<\rho$, using the rank-local test at that target. Replacement bounds them all. Thus a single limit $V_\gamma$ can witness the failure for $A$ and all $\kappa$. By the least-height argument a limit witness occurs below $\theta$. This argument uses no choice among different colourings. The target property is absolute at each specified height.

Combining this with note 02 gives a stationary subset of $\theta$ consisting of genuine rank Berkeley cardinals in the universe. We also have a transitive set model $V_\theta$ of ZF with a proper class of heights satisfying every finite $S_n$ and a proper class of totally Reinhardt heights. No claim of relative consistency goes in the converse direction.

## An obstruction to enlarging the samples

Let $\theta$ be the least height satisfying $\mathsf B$. There can be no elementary

$$
 e:V_\sigma\to V_\gamma,\qquad
 e(\rho)=\theta,\qquad \rho<\theta\le\sigma,
$$

where $\gamma>\theta+\omega$ and $\sigma,\gamma$ are limit ordinals. Indeed $V_\gamma\models\mathsf B(\theta)$ by locality and downward restriction of the targets. It follows that $V_\sigma\models\mathsf B(\rho)$. Restrict again to $V_\theta$, then use the absoluteness argument for $\mathsf B(\rho)$ to get the same fact in the universe, a contradiction.

For an arbitrary height satisfying $\mathsf B$, a single such wide map already proves the existence of a smaller height satisfying $\mathsf B$. A normal sampler concentrating on such maps with $\rho=\rho_M$ and the original low-rank and fineness requirements would put a stationary set of genuine smaller $\mathsf B$ heights below $\theta$. This last proposal is a strengthening to be audited separately. The obstruction at the least $\mathsf B$ does not refute this stronger proposal, since the least strengthened height need not be the least height satisfying $\mathsf B$.
