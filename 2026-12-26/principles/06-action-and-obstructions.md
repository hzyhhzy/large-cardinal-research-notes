# The common action of the lifted maps

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

We keep the notation of [note 05](05-field-lifts.md). In this note the base theory is ZF. The theorem about lifting individual maps does not require a family of choices.

## A shorter form of the rule

The gap quantifiers in note 05 admit a useful reformulation. For a given $A\subseteq V_\theta$ and any $f:\theta\to\theta$, request successful samples at cofinally many $\gamma$. Omit the explicit $\kappa,\alpha$ clauses. Keep both club tests for $\rho,\sigma$ separately. Almost always the set $M\cap\theta$ must have a gap. Let $b$ be its least missing ordinal, and let $k$ be its first member above $b$. Require

$$
    \operatorname{otp}(M\cap(f(k)+1))\le k.
$$

This is enough to recover the old quantifier order. Namely $k\in M$ makes $k$ almost surely constant by multivalued normality. Write $k=\kappa$ on that event. For every $\xi<\kappa$, fineness gives $\xi<b$ almost always. Thus $j$ fixes each $\xi<\kappa$ and $e_M(b)=\kappa$. Since $\kappa\in M$, $j(\kappa)=e_M(\kappa)>\kappa$ almost always. The new gap inequality gives $j(\kappa)>f(\kappa)$. Conversely the old requirements supply this inequality on taking $\alpha>\max(\kappa,f(\kappa))$, using note 03 to identify $b,k$.

If there were no single $\kappa$ working cofinally often for each requested $\alpha$, for each $\kappa<\theta$ with $\kappa$ eligible take the least $\alpha$ for which successful targets are bounded and use it for $f(\kappa)$. Use $0$ elsewhere. The height bounds for all the failing instances are jointly bounded by Replacement. A successful target for this $f$ beyond their bound gives a contradiction. This uses only least ordinal bounds, without choosing any ultrafilter for varying $\kappa$.

## One ultrafilter transports all elementary self-maps

Let $t:V_\theta\to V_\theta$ be elementary. Regard its graph as a predicate. The same fixed $U$ at $\gamma$ gives an elementary self-map $\widehat t$ of $V_\gamma$ and

$$
 \widehat t\restriction V_\theta=j\cdot t.
$$

For each formula the statement that a predicate is a total function preserving that formula is first order in the predicate. Use the club tests to restrict the source to $V_\sigma$, where the graph of $t$ restricted to $V_\sigma$ is total, then transport with $e_M$ in the expanded language. The result on the low rank is (2) of note 05. The operation preserves compositions and application. For application one expresses

$$
 x\in u^+(B)\quad\Longleftrightarrow\quad
       \exists \xi\in\mathrm{Ord}\ (x\in u(B\cap V_\xi))
$$

in the language of the two graphs or predicates. The same reasoning works for any fixed finite tuple and any first-order statement, with the action $x\mapsto j(x)$ on low parameters. Injectivity follows because $j^+$ reflects equality by testing at actual image points $j(x)$.

Consequently, for fixed $A,\kappa,\alpha$ as in note 05 one can fix one $j$ for an unbounded class of targets. Otherwise the least bounds for each of the set of graphs on $V_\theta$ would bound all the targets. At each such target there is a single action transporting the entire family of elementary self-maps of $V_\theta$ together, and the part of this action on $V_\theta$ is independent of the target. There is no assertion that the full actions on two larger ranks are jointly coherent.

## One family of high tests

For $\xi<\gamma$, set

$$
 W_\xi=\{X\subseteq\theta:\xi\in\widehat X\}.
$$

This is the pushforward of $U$ by $M\mapsto c_M(\xi)$ on the large event $\xi\in M$. In particular $W_\theta$ is the club-extending pushforward at $\rho$. Given the sample map $e=e_M$ and an ordinal $b<\theta$, form the derived ultrafilter

$$
 D_b^M=\{X\subseteq\rho:b\in e(X)\}.
$$

Whenever $\xi<\gamma$ and $c_M(\xi)<\theta$, the following identity holds almost always, provided there is enough rank in $V_\sigma$ for the indicated filter. It suffices that $\gamma>\theta+\omega$.

$$
 e(D^M_{c_M(\xi)})=W_\xi.
 \tag{1}
$$

Indeed the left side belongs to $M$, so is almost surely constant. For each fixed $X\subseteq\theta$, on the event $X\in M$ membership in that constant is equivalent to $c_M(\xi)\in X$. This determines the ultrafilter. No simultaneous intersection over all $X$ is used.

For instance take any ordinal-valued operation $r(a,D)$ on ultrafilters which is correctly computed in the given ranks and uniformly bounded by an ordinal $H(a)<\theta$ whenever $a<\theta$. Assume $H(\theta)<\gamma$. A local Ketonen rank defined with sufficient rank padding is an intended example. Then the recurrence

$$
 b_0=\rho,\qquad b_{n+1}=r(\rho,D_{b_n}^M)
$$

is transported by $e$ to the fixed recurrence

$$
 \xi_0=\theta,\qquad \xi_{n+1}=r(\theta,W_{\xi_n}).
$$

Here (1) is used at each step, the club test for $\sigma$ supplies $\sigma>H(\rho)$, and the simultaneous calculation over $n$ uses countable completeness.

For an elementary $t$ the assertion $\widehat t(\xi)=\xi$ is equivalent to $\operatorname{Fix}(t)\in W_\xi$, where the fixed points are ordinals. The shifts of any one lifted self-map eventually fix each individual ordinal. A common shift fixing an arbitrary countable list is a stronger requirement. An $\omega$-sequence of critical points of the shifts themselves illustrates the problem. The identities above do not prove that the whole displayed recurrence is fixed by any one shift. In particular one must not infer that $\widehat t(\xi)=\xi$ implies $\widehat t(W_\xi)=W_\xi$. The induced action on the underlying rank is $j\cdot t$, whereas the rule testing $W_\xi$ uses $t$.

## Partial elementarity of the small root

There is an additional conclusion already at depth $d$ in note 01. Take $A$ to code the complete theory of $(V_{\theta+d},\in,\theta)$ with parameters from $V_\theta$, using a relation on formula codes and finite tuples represented inside $V_\theta$. On a large event $p=e\restriction V_\rho$ is elementary for the predicate $A\cap V_\rho$, by the reflection and agreement in notes 01 and 03. For every tuple $\vec x\in V_\rho$,

$$
 V_{\rho+d}\models\varphi(\rho,\vec x)
 \ \Longleftrightarrow\
 V_{\theta+d}\models\varphi(\theta,p(\vec x))
 \ \Longleftrightarrow\
 V_{\theta+d}\models\varphi(\theta,\vec x).
$$

The second equivalence also follows directly from the colour rule using $p(\vec x)\in M$ and the absolute tuple coding. Thus $p$ preserves all formulas on those parameters in $V_{\rho+d}$ with $\rho$ held fixed. It acts on the definable closure of $V_\rho\cup\{\rho\}$ in that structure by replacing parameters. The same low trace extends via $e$ to a genuine map moving $\rho$ to $\theta$. The fixed-height action need not be defined on a particular ultrafilter of rank $\rho+2$, and the definable closure has not been shown elementary as a substructure. This is the issue in trying to apply a two-map obstruction.
