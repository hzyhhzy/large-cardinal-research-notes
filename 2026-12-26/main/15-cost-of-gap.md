# The cost of a strict gap for the determinacy base

> Working draft · [Series index](README.md) · [Results and scope](../README.md)
>
> The model input from *A canonical model of set theory* is conditional. See [the separate check](../cross-checks/i0/01-audit.md).

Keep [10](10-canonical-transfer.md), [12](12-determinacy-with-i0.md) and [14](14-base-gap.md). This note uses the forward direction of 12. Write

$$
 M=L(X),\quad H=J_\Theta(X),\quad K_0=L(B),\quad D=K_0[k].
$$

As in those notes, $X=V_{\lambda+1}$, $B=V_{\lambda+1}^{K_0}=V_{\lambda+1}^D$, $\Theta=\Theta_X^M$. All theorems involving this base use the manuscript on the canonical model as an input.

**Conditional conclusion.** If $\theta_B=\Theta_B^{K_0}<\Theta$, then $V_\Theta^D$ is a transitive set model of $\mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}$ with an elementary self-map of its $V_{\lambda+2}$ of critical point below $\lambda$. The model belongs to $M$. In fact there is a transitive set model of the displayed theory with the rank self-map **in $V_\lambda$ of the original universe**. Thus replacing the weak inequality by a strict one has a substantial consistency cost. No strict gap is assumed elsewhere.

## 1. Locating the extra parameter

The relevant embedding of $K_0$ is $J|K_0$. Its proper part agrees with it through $J_{\theta_B}(B)$ by [Schlutzenberg, Proposition 3.5](https://arxiv.org/pdf/2006.01077#page=10). This includes every element of $T=\mathcal P^{K_0}(B)$ by Proposition 3.1 in the same paper. Since finite tuples in $B$ are coded in $B$, the gap implies $T$ is small in $M$ by note 14. Its transitive closure is small as well. Hence $T\in H$ and $k=J|T$ belongs to $M$ by the bounded restriction argument in [01](01-escape-and-stationarity.md). In particular $D\subseteq M$ is a definable inner model with set parameters. By note 12,

$$
                      \mathcal P^D(B)=T .
$$

## 2. Bounding the ranks in $D$

Every set of $D$ has a definition from ordinal indices and a finite tuple of $B$-parameters using a fixed predicate, as in note 12. Fix a uniform scheme using relative constructible levels and satisfaction, and a canonical well-order of ordinal definition codes. For each $y\in D$ let $c(y)$ be the first code admitting *some* tuple from $B$ which yields $y$. No tuple has to be chosen. For $Z\in D$ the order type of $\{c(y):y\in Z\}$ is below $\Theta$ whenever $Z$ is small in $M$. Conversely, a bound below $\Theta$ on this order type gives a partial surjection in $D$ from $B\times\beta$ onto $Z$, for some $\beta<\Theta$, using the increasing enumeration of the codes. In particular $Z$ is then small in $M$.

If $Z$ is small, this surjection injects $\mathcal P^D(Z)$ into $\mathcal P^D(B\times\beta)$ by inverse images. A subset of $B\times\beta$ in $D$ determines a $\beta$-sequence in $T$. By the Coding Lemma calculation of [02](02-one-test.md) **all** such sequences in $M$ form a small set in $M$. Hence $\mathcal P^D(Z)$ is small there too.

By induction $V_\xi^D$ is small in $M$ for every $\xi<\Theta$. At a limit, take the sequence of order types of the first codes for the earlier ranks. By regularity of $\Theta$ in $M$, their supremum stays below $\Theta$. Index any code in the union by its first stage and its position there. This gives a well-ordered set of size below $\Theta$ and hence order type below $\Theta$, without picking a sequence of surjections.

## 3. Reflection

Set $R=V_\Theta^D$. The elementary set axioms including Power Set hold in this limit rank. Separation follows by set satisfaction in $D$. For Collection the least ranks of witnesses over any set in $R$ are bounded in $\Theta$ by smallness and [Schlutzenberg, Proposition 3.1(3)](https://arxiv.org/pdf/2006.01077#page=8) in $M$. The bound supplies a collecting rank in $D$. DC descends to $R$ because the sequence chosen in $D$ over any fixed domain has bounded rank. The game and rank-map assertions hold by agreement at the indicated low ranks.

In $M$, find $a$ between $\lambda+\omega$ and $\Theta$ with $V_a^D\prec R$. Starting with a bounded rank, take a larger rank bounding the least witness ranks for every formula with parameters from the current rank. This is possible by the same smallness argument applied also to formula numbers and finite tuples. Taking the supremum after countably many steps gives the assertion by the Tarski–Vaught criterion. In particular $V_a^D$, with its set satisfaction relation, belongs to $H$. No global truth predicate has been used.

Now express existence of a transitive **set** model of the stated theory with its truth record in a sufficiently high good $J_\alpha(X)$, $\alpha<\Theta$. The axiom schemes are checked on formula codes, with the standard natural numbers. By [Cramer, Theorem 3.7](https://sites.math.rutgers.edu/~ssc127/papers/i0reflection.pdf#page=20) this statement holds also in a bounded structure inside the original $V_\lambda$. The statement with its record is absolute for transitive sets. This proves the conditional conclusion.

The use of a rank self-map here avoids any convention for expressing a class version of I0 over a set model. In particular, no upward transfer from the transitive set to an embedding of the full universe is used. This does not prove that a given $M$ realizes or excludes the gap.
