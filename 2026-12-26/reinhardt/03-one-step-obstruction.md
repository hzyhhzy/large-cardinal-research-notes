# 3. It suffices to recover a single square root

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

The direct limit model of [note 2](02-square-root-comparison.md) can be dispensed with for the obstruction below. The comparison lemma of that note can be applied in the original universe.

## Setup

Let $A=j$ and $q=j\cdot j$. Let $\rho=\kappa_\omega(j)$, $X=V_{\rho+1}$, $u=A\restriction V_\rho$, and $\mu=\Theta_A(X)$. We have

$$
   \Theta_q(X)=A(\mu)=\mu .
$$

Indeed the first equality follows by expanded-language elementarity, the middle ordinal is at least $\mu$, and every ordinal definition using $q$ is an ordinal definition using $A$. Write $H=\mathrm{HOD}_A$ and $K=\mathrm{HOD}_q$. Then $K\subseteq H$ and $A:H\to K$ is elementary.

**Obstruction.** $a=A\restriction\mu$ cannot be ordinal-definable over $(V,q)$ using even one extra parameter $x\in X$. Arbitrarily many *finite* ordinal parameters are allowed.

Indeed $a$ is a set of pairs of ordinals. If it had such a definition, it would belong to $\mathrm{HOD}_{q,x}$. In $H$ take a partition $S$ of the ordinals of cofinality $\omega$ below $\mu$ into $\mu$ stationary pieces. Its image $T=A(S)$ is such a partition in $K$. The set $T_{\operatorname{crit}(A)}$ remains stationary in $\mathrm{HOD}_{q,x}$ by the club argument of [note 1](01-iterated-cut.md). Let $\delta$ be a member closed under $a$. It has cofinality $\omega$ in $K$, hence also in $H$ and in $V$. Thus $A(\delta)=\delta$. Since $\delta\in S_\xi$ for some $\xi$, this gives $\delta\in T_{A(\xi)}$, an impossibility. This reasoning does not require $A$ to preserve $H$ as a single class.

## Consequences for a family of candidates

Use the definition of $W$ from note 2 with $Q=M_\omega$. The true $A$ preserves $Q$. One may require a witness to fix the whole canonical sequence $\langle F_b:b<\mu\rangle$ of $\mathrm{OD}_Q$ partial surjections, since $\Theta_Q(X)=\mu$ by note 1. This is convenient but not essential. All the data, apart from $u$ and ordinal parameters, are definable from $q$: in particular $Q$ is the first limit model of the tail starting with $q$.

For an arbitrary finite tuple of ordinals $b$, further require $B(b)=A(b)$ and $B(A(b))=q(A(b))$ in the witnesses. Use self-application on the entire domain so that the second identity follows from the first. The resulting family $W_b$ is still $\mathrm{OD}_{q,u}$, where the entries of $b$ and $A(b)$ are allowed ordinal parameters. For the comparison $B(W_b)\subseteq A(W_b)$, the parameter list in the definition need only contain $b,A(b)$. Thus all its images are correct.

Each $W_b$ has unboundedly many disagreement inputs in $\mu$. Otherwise $a$ can be recovered from agreement at arbitrarily large points. Indeed agreement at any $\xi$ forces agreement below it by the canonical surjections. More strongly, there is no unbounded $\mathrm{OD}_{q,u}$ subset of $\mu$ on which the true values are uniformly $\mathrm{OD}_{q,u}$, even allowing additional ordinal parameters. Their initial segments would recover $a$.

## A monotonicity test

For simplicity write $W=W_b$, and put

$$
 E=\{\xi<\mu:\ A(\xi)\le g(\xi)\text{ for all }g\in W\}.
$$

On $E$ the true value is the minimum candidate value. Thus $E$ has no unbounded $\mathrm{OD}_{q,u}$ subset. By the square-root inequality of note 2 and the identity $A(A(\xi))=q(A(\xi))$, it contains the unbounded set $A[\mu]$.

Let $d_W$ enumerate in increasing order the larger disagreement outputs

$$
 D(W)=\{g(\beta): f,g\in W,\ f(\beta)<g(\beta)\}.
$$

This set has order type $\mu$ internally in $\mathrm{HOD}_{q,u}$, since it is unbounded and that model sees $\mu$ as a regular cardinal. If $\xi\in E$, then for each sufficiently high witness $B$ for $g\in W$,

$$
 A(d_W(\xi))=d_{A(W)}(A(\xi))
       \ \le\ d_{B(W)}(g(\xi))=g(d_W(\xi)).
$$

Indeed $D(B(W))\subseteq D(A(W))$ and $A(\xi)\le g(\xi)$. Consequently $d_W(\xi)\in E$. Taking a candidate $h$ which realizes $d_W(\xi)$ in its range gives the stronger equality

$$
       A(d_W(\xi))=q(d_W(\xi)).
$$

The same closure of $E$ holds for any appropriate ordinal-valued operation which is increasing in its ordinal arguments and whose outputs do not decrease upon shrinking the family. At any output guaranteed to be in the range of some member of $W$ it also gives equality with $q$.

For example, if $\delta\notin E$, the least $x$ with $h(x)\ge A(\delta)$ for some $h\in W$ belongs to $E$, by applying such an operation to $A(\delta)$. Hence $x<\delta$. Thus each failure of pointwise minimality forces an earlier candidate to jump at least to $A(\delta)$.

The open case is an uncountable regular limit at which the previously recovered checkpoints remain bounded below the limit at every earlier stage. The test does not automatically identify the value there. A club computed using the true $A$ belongs to $H$, but it need not belong to $K$ or to $\mathrm{HOD}_{q,u}$.
