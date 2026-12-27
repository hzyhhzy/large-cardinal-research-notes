# Lifting whole families of classes

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is a further candidate and a strength calculation. The full combinatorial axiom occupies the first section. The remaining sections record conditional theorems, with several possible strengthenings still under audit.

## Two simultaneous tests for a random subset

Take the [arbitrary-rank rule](04-arbitrary-ranks.md) with one change. For each colour $A\subseteq V_\theta$ some $\kappa<\theta$ must work for every $\kappa<\alpha<\theta$ at **arbitrarily high** limit target ranks $\gamma$. At each such rank use a single ultrafilter as before. Additionally require

$$
 \text{for each club }C\subseteq\theta,\qquad
 \sigma_M=\operatorname{otp}(M\cap\gamma)\in C\quad\text{almost always}.
 \tag{1}
$$

Write $\mathsf L(\theta)$ for this proposal. There is no intersection over all clubs inside a single measure-one event. The smaller ordinal $\rho_M=\operatorname{otp}(M\cap\theta)$ already satisfies the same test as a theorem. All multiplicity requirements concern individual parameters. No selected sequence of samples is required.

Projection from a higher target to any desired intermediate limit target above $\theta+\omega$ preserves the original rules without (1). In particular $\mathsf L(\theta)$ implies $\mathsf B(\theta)$. The smallness of $\sigma_M$ is preserved, since an initial segment of the increasing enumeration gives the new order type. Traces of subsets are represented by intersecting the former representative with the appropriate rank inside $M$.

## The lift

Fix one witness $U$ at $\gamma$ and write $e=e_M$, $\rho=\rho_M$, $\sigma=\sigma_M$. For **every** $B\subseteq V_\theta$ define

$$
 \widehat B=\{y\in V_\gamma:\text{almost always }y\in M
                         \text{ and }c_M(y)\in B\}.
$$

The collapse maps into $V_\sigma\subset V_\theta$, so this tests $B$ on its stated domain. For each fixed $B$, the equivalence

$$
 y\in\widehat B\quad\Longleftrightarrow\quad c_M(y)\in B
$$

holds simultaneously for every $y\in M$, on a measure-one event. Any counterexample could be made constant by multivalued normality. Fineness and the ultrafilter law show that the operation preserves finite Boolean combinations. In fact it preserves intersections indexed by ordinals below $\kappa$.

For a fixed finite tuple of these predicates, both $\rho$ and $\sigma$ reflect every first-order formula over $V_\theta$ with those predicates almost always. This follows from the two club tests, the witness-rank bound of note 01 and countable completeness. Thus on a single large event

$$
 (V_\rho,\in,B_i\cap V_\rho)_{i<m}
  \prec (V_\sigma,\in,B_i\cap V_\sigma)_{i<m}.
$$

The collapse $e$ is elementary from the latter structure to $(V_\gamma,\in,\widehat B_i)_{i<m}$. This uses the arbitrary-predicate elementarity of $M$ on the target and the simultaneous agreement proved above. Since $e(\rho)=\theta$, transport the truth comparison for each formula through $e$. The initial restrictions are $j^+(B_i)$ by note 03, and one obtains

$$
 (V_\theta,\in,j^+(B_i))_{i<m}\prec
 (V_\gamma,\in,\widehat B_i)_{i<m}.
 \tag{2}
$$

For the designated colour $A$ the original collapse rule gives $\widehat A\cap V_\theta=A$, hence $j^+(A)=A$. In particular every predicate has elementary end extensions on arbitrarily high natural ranks, and the same witness produces a super Reinhardt instance for that predicate on $V_\theta$. For arbitrary $B_i$ one has also the elementary map

$$
 j:(V_\theta,\in,B_i)_{i<m}\longrightarrow
            (V_\theta,\in,j^+(B_i))_{i<m}
$$

by the bounded restrictions and almost sure values in note 03. This does not assert elementary preservation of second-order quantifiers by $j^+$.

## A whole stationary set of the previous axiom

For every fixed function $f:\theta\to\theta$, closure points for $f$ form a club. Since $\rho<\sigma$, (1) gives $\sigma>f(\rho)$ almost always. This is enough to turn a bounded reflection into an unbounded assertion.

If $\lambda<\theta$ fails $\mathsf B$, note 04 gives a limit $f(\lambda)<\theta$ high enough that the failure is already witnessed there and persists at every larger limit height. Use the least such bound, and put $f(\lambda)=0$ at all other points. The persistent failure follows by retaining one offending colour and a common bound on bad targets for all the possible critical points. Choosing the ordinal bound does not require choosing a colour for every $\lambda$.

Now $V_\gamma\models\mathsf B(\theta)$ by downward restriction of targets, so $V_\sigma\models\mathsf B(\rho)$. Almost always $\sigma>f(\rho)$, hence $\mathsf B(\rho)$ really holds in the universe. Thus

$$
      \{\lambda<\theta:\mathsf B(\lambda)\}\text{ is stationary in }\theta.
$$

A single successful witness at one target already suffices for this conclusion if $\mathsf B(\theta)$ is known separately. There is a transitive model $V_\theta$ of ZF with a proper class of heights satisfying $\mathsf B$. Since $\mathsf B$ itself supplies the true lower bounds of note 04, this gives an iterated model consequence without adding a consistency sentence to the axiom.

## Correctness and limits

With targets cofinal in the ordinals, (2) implies $V_\theta\prec_{\Sigma_2}V$. First, bounded existential truths with parameters in $V_\theta$ have a witness in some target and hence in $V_\theta$. For a true $\exists x\,\forall y\,\varphi(x,y,\vec a)$ with $\varphi$ bounded, take a target above the rank of a witness. By elementarity $V_\theta$ has a witness to the same assertion there. By the preceding $\Sigma_1$ correctness its universal property is true in $V$. The converse uses the same correctness. We have not inferred correctness at all finite levels.

There is a sharp difference between (1) and requiring actual wide samples as in the last section of note 04. Here both sampled order types are below $\theta$. The condition $\sigma>f(\rho)$ holds separately for each fixed $f$, even though no single pair can satisfy it for every $f$ at once. One cannot transfer the new axiom itself by the preceding proof. Failure of arbitrarily high successful targets for a smaller $\lambda$ may only occur beyond the height where its local reflection was checked.

## More information at a closed upper height

Suppose in addition the target $\gamma$ of the particular witness is closed in the sense of note 01. Then there are club many intermediate target cuts $\eta<\gamma$, $\eta>\theta+\omega$, where (1) survives projection. For each club $C\subseteq\theta$, (2) and the closure of the original rank show that $\widehat C$ is a club in $\gamma$. Its unboundedness and order closure are first-order in the predicate. Intersect these clubs over the set of club subsets of $\theta$. The intersection is club, since that index set has bounded rank in $V_\gamma$ and $\gamma$ is closed. For unboundedness, repeatedly take the supremum of the least point in each club beyond the current bound, increasing strictly, and take the limit at $\omega$. This requires no choice. At every such cut $\eta$ we have $c_M(\eta)\in C$ almost always for each fixed club $C$, precisely the required test for the projected sampler.

This argument does not show the projected cuts are themselves closed heights. It also does not authorize simultaneous selection of samples for all colourings at one such $\gamma$.
