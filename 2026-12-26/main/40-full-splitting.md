# Splitting while keeping the whole earlier ordinal graph

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This consequence of the Reinhardt argument is stronger than unboundedness at some single coordinate. Along the true branch, cofinally many coordinates support unbounded direct splitting with the entire open prefix held fixed. There is also a stationary version and a hereditary version. All regularity and stationarity assertions about the cut in this note name their inner model; externally the cut has cofinality $\omega$.

## 1. Inner models and extra parameters

Use the notation of [Reinhardt 33](../reinhardt/33-registering-positive-theories.md):

$$
 A=j,\quad q=A\cdot A,\quad
 s=A|V_\lambda,\quad X=V_{\lambda+1},\quad
 \mu=\Theta_A(X),\quad a=A|\mu .
$$

Allow any set $C$ ordinal-definable with predicate $A$. Put

$$
 H=\mathrm{HOD}_A,\qquad M=\mathrm{HOD}_{q,A(C),s}.
$$

Then $M\subseteq H$, $\mu$ is strongly inaccessible in both and $V_\mu^M=V_\mu^H$, by sandwiching between the models in [14](../reinhardt/14-all-iterates-and-inaccessibility.md). By [13](../reinhardt/13-ordinal-parameters-and-fibres.md) no function in $M$ eventually dominates $a$ on $\mu$. Indeed adding $C$ as a constant in the source changes neither ordinal definability nor the cut.

All parameters recoverable from the indicated ones and ordinals can also be used. For instance a sequence of length $<\mu$ of subsets of $X$ which is $\mathrm{OD}_A$ can be included by adding it to $C$, by the recovery calculation in 33. In an application with an extra arbitrary family $\mathcal W\in\mathrm{OD}_{q,A(C),s}$ of functions, the individual functions need not belong to $M$. We only require the tree of their bounded initial segments to lie in $M$. This follows whenever each prefix is hereditarily definable from the displayed parameters and ordinals. For the root families of 33 it holds by the surjections: $g|\xi$ is determined by $s,\mathcal F,\xi,g(\xi)$ and the bounded domain and range are below $\mu$. Here $\mathcal F$ is definable with $q$.

## 2. A tree lemma

Let $T\in M$ be a tree of sequences of ordinals below $\mu$, of lengths $<\mu$, and suppose $a|\eta\in T$ for every $\eta<\mu$. Say that a node $p$ splits fully if

$$
              \sup\{y<\mu:p{}^\frown\langle y\rangle\in T\}=\mu .
$$

Then the set of $\beta$ at which $a|\beta$ splits fully is unbounded in $\mu$.

Otherwise choose a starting prefix $p_0=a|\xi$ after the last such failure of bounded branching (or strictly past their bound). In $M$ retain only extensions of $p_0$ whose proper prefixes from $p_0$ onward are not full splits. Each level has size $<\mu$ in $M$. At a successor this uses regularity and the bound on each set of successors. At a limit $<\mu$ it uses strong inaccessibility to bound the product of the earlier level sizes. The designated levels through $p_0$ cause no issue. Taking the supremum of the possible coordinate values plus one at each successor level now gives a function in $M$ dominating $a$ on the tail, a contradiction.

For a root family $W$ containing $a$ apply the lemma to the tree of its realized prefixes. Thus there are cofinally many $\beta<\mu$ with

$$
  \boxed{\quad \sup\{g(\beta):g\in W,\ g|\beta=a|\beta\}=\mu .\quad}  \tag{1}
$$

Every alternative in (1) with a new value has **first** disagreement exactly at $\beta$. The common-square argument gives $a[\beta]\subseteq\beta$, and $\operatorname{cf}^V\beta>\omega$. The case of a bounded family of possible initial segments cannot be dismissed by assuming arbitrary choices of the witnessing roots. The tree proof avoids making any such choices.

## 3. Stationary version

Use the closure points of [19](../reinhardt/19-coherent-clubs-of-roots.md): $C_g=\{\alpha<\mu:\alpha\text{ is a nonzero limit},\ g[\alpha]\subseteq\alpha\}$. At every $\alpha$ lying in some $C_g$ the open prefix $u_\alpha=g|\alpha$ is independent of the choice of witness. Indeed for countable cofinality both witnesses fix $\alpha$; for larger cofinality they have cofinal common fixed points below it by simultaneous iteration. Agreement follows from $\mathcal F$. The table belongs to $M$.

Take any $S\in M$ stationary in $\mu$ in $H$. Retain a prefix $p$ of length $\xi$ exactly if

$$
    \{\alpha\in S:\xi<\alpha,\ u_\alpha\text{ exists and extends }p\}
$$

is stationary in $M$. This gives a tree in $M$. Every true prefix qualifies: in $H$ the displayed set for it contains a tail of $S\cap C_a$, which is stationary there, and every club of $M$ is still a club in $H$. Applying the lemma, at cofinally many **individual first split points** $\beta$ the set in (1) stays unbounded even if each value $y$ must have its own stationary continuation in $M$ through $a|\beta{}^\frown\langle y\rangle$. Every such continuation with $y\ne a(\beta)$ is nonstationary in $H$, being disjoint from $C_a$ above $\beta$. This does not say those $\beta$ form a stationary set.

## 4. Hereditary version and transport

For a family of increasing functions $W$ define $P(W)$ to consist of the $g\in W$ for which, at every $\xi<\mu$, there exists $\beta\ge\xi$ at which $g|\beta$ splits fully in the realized tree of $W$. This is monotone under inclusion. Iterate $P$ downwards from $W$, intersecting at limit stages, until constant. This set recursion stabilizes by Hartogs applied to $\mathcal P(W)$. Denote the largest surviving family by $W^\sharp$. There is no need for dependent choice for this construction.

For the families of 33, every stage is ordinal-definable from $q,A(C),s$ and ordinals, and so is its realized tree. The proof in §2 applies at each stage at which $a$ remains. Consequently $a\in W^\sharp$. For every $g\in W^\sharp$ and every length there is a later full split along $g$ with all competitors still in $W^\sharp$. One can additionally require at each such node a competitor having arbitrarily large output there with all the preceding values fixed. This restates unboundedness and does not assert the existence of an infinite sequence of independently chosen witnesses.

The operation $W\mapsto W^\sharp$ is monotone by the largest postfixed family characterization. The entire set computation, including certificates of postfixedness, is absolute to sufficiently large ranks. Thus whenever $B(W)\subseteq A(W)$ for high witnesses, one also has $B(W^\sharp)\subseteq A(W^\sharp)$. In 33 the chosen positive operation can be applied to $W^\sharp$ from the outset, to achieve the analogous equality on its prescribed low truth set. The stationary version of §3 is not needed in this transport argument.

## 5. A further simultaneous pruning

One can select an entire family of pointed conditions. For each $p$ let $\mathcal N_p\subseteq\mathcal P(W)$ be a set of neighbourhoods of $p$, all containing $p$. Suppose the relation is ordinal-definable from $q,A(C),s$ and ordinals, and every neighbourhood of $a$ individually is definable from those parameters and ordinals. Require the full splitting in the definition of $P$ separately in each neighbourhood of $g$, intersected with the current surviving family. The same proof keeps $a$. This includes fibres of ordinal-valued maps on $W$ definable from the displayed parameters, using the ordinal value at $a$ as a parameter. One can combine many such maps given together by one uniform set definition. One needs the individual definability condition: being a member of an ordinal-definable unordered family alone would not suffice. Transport of this variant also requires checking the neighbourhood relation as an extra parameter, with the appropriate inclusion direction.

These facts place strong constraints on alternatives to the true ordinal action, but do not force agreement or rule out ZFR.
