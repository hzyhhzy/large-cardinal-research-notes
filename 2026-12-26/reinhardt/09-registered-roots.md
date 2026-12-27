# 9. Square roots with prescribed agreement in ZFR

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is a consequence of ZFR and a reduction to a combinatorial obstruction. The attempted contradiction in §4 is invalid. The rank of a label must include the rank of the values in its graph.

By ZFR I mean ZF in the language with a class function $j$ permitted in Separation and Replacement, with $j:V\to V$ nontrivial and elementary in the pure membership language. The ambient choice and dependent choice axioms are not assumed.

## 1. A root lemma

For $a:V_\eta\to V_\eta$ elementary at a limit height, write

$$
   a\cdot a=\bigcup_{\xi<\eta}a(a\restriction V_\xi).
$$

The graphs acted on are sets of rank below $\eta$. The images form a coherent system on the ranks $V_{a(\xi)}$, cofinal in $V_\eta$. For a class embedding use the same definition over all ordinals. In particular $(a\cdot a)(a(x))=a(a(x))$ and $\operatorname{crit}(a\cdot a)=a(\operatorname{crit}a)$.

Put $Q=j\cdot j$. Then

$$
 j:(V,\in,j)\longrightarrow(V,\in,Q)
$$

is elementary, the first successor step of [Schlutzenberg, Lemma 3.3](https://arxiv.org/pdf/2002.01215#page=6). Here is the finite reflection argument. For a fixed finite list of formulas closed under subformulas there is a club class of $\beta$ reflecting that list for $(V,j)$. For each such $\beta$ take the structure $(V_{j(\beta)},j(j\restriction V_\beta))$, which is $(V_{j(\beta)},Q\restriction V_{j(\beta)})$. For any two increasing such $\beta,\gamma$, elementarity for the finite list between their source structures by inclusion is a pure set statement with the two structures as parameters. Applying $j$ gives the corresponding finite-list elementarity of the target structures by inclusion. They have union $(V,Q)$, so induction on subformulas shows they correctly compute the list there. Applying $j$ to satisfaction in one source rank now proves the asserted class-language elementarity for that list.

For a class predicate $a$ let $R(a,z)$ mean that there are arbitrarily high limit $\xi$ and nontrivial elementary $g:V_\xi\to V_\xi$, with $z\in V_\xi$, such that

$$
            g\cdot g=a\restriction V_\xi,\qquad g(z)=a(z).
$$

This is a single first-order formula of the predicate language. For every $y$, $R(Q,j(y))$ holds, witnessed by $g=j\restriction V_\xi$ at arbitrarily high fixed limit heights $\xi$. The restrictions are elementary by applying $j$ to satisfaction in the rank, and the fixed heights exist by countable iteration. Consequently $R(j,y)$ holds for every $y$ by the displayed elementary map. This uses no assertion that $j$ fixes $y$.

For a nontrivial elementary self-map $A$ of a limit rank $V_\eta$, write $H(A)$ for the following set property:

$$
  \forall z\in V_\eta\ \exists g:V_\eta\to V_\eta\text{ nontrivial elementary}\quad
      g\cdot g=A,\qquad g(z)=A(z).
$$

Every $A=j\restriction V_\eta$ with $\eta$ a sufficiently high fixed limit height has $H(A)$. Apply $R(j,\langle\eta,z\rangle)$ at a higher height. The root fixes $\eta$, so its restriction to $V_\eta$ is elementary and self-application restricts as required. One may code together any finite list of parameters.

## 2. Support and preimages

If $g\cdot g=A$ and $g(z)=A(z)$, then $z\in\operatorname{ran}g$. Indeed $g(z)=g(g\restriction V_\xi)(z)$ for sufficiently large $\xi<\eta$. The graph and value are in the elementary range, which must therefore contain their unique inverse image.

Write $\rho=\operatorname{crit}A$, $d=\operatorname{crit}g$, so $g(d)=\rho$. The measures

$$
     U_g=\{X\subseteq d:d\in g(X)\},\qquad
     U_A=\{X\subseteq\rho:\rho\in A(X)\}
$$

satisfy $g(U_g)=U_A$, by applying $g$ to the bounded graph used to define $U_g$. With any fixed marker $z$ one can get the possible $d$'s on a set of full $U_A$-measure. Indeed if $T\in U_A$, include $T$ in the marker. Then $T=g(Y)$ and $Y\in U_g$, so $d\in T$. This rules out a measure-one complement.

If $F$ is a set of ordinals fixed pointwise by $A$, include $F$ in the marker. Write $F=g(F')$. For every $x\in F'$,

$$
            g(g(x))=A(g(x))=g(x),
$$

so $g(x)=x$, and $F'\subseteq F$. If $F$ has order type $\rho$, then $F'$ has order type $d$ and is the initial segment of length $d$ of $F$. The equality of initial segments follows because $g$ fixes every index below $d$.

## 3. Hereditary agreement

Let $H^*(A)$ require $H(A)$ and $H(A\restriction V_\theta)$ at every limit ordinal $\theta<\eta$ fixed by $A$ above an agreed base $\lambda$ fixed by $A$, where $\rho<\lambda$. Genuine fixed-rank restrictions of $j$ satisfy this for $\lambda=\kappa_\omega(j)$.

Suppose $g$ is an $H(A)$-root fixing $\lambda$. If $g$ fixes a limit height $\lambda<\theta<\eta$, then $A(\theta)=\theta$ and

$$
      g(g\restriction V_\theta)=A\restriction V_\theta.
$$

Hence $H(g\restriction V_\theta)$ by elementarity. This also applies to every lower fixed height of $g$, proving $H^*(g\restriction V_\theta)$. To check absoluteness of this use of $H$, use the recursively defined set satisfaction relation on finite tuples with a rank margin. For example one can require the admissible heights to be infinite initial ordinals, taking restrictions only at proper earlier such cardinals, so there is ample room. Equivalently, for limit ordinal heights, unboundedly many finite tuples of elements of $V_\theta$ lie in $V_\theta$, hence the full satisfaction relation is of rank at most $\theta+O(1)$, below any higher limit.

An obstruction is that this argument loses the top height. If $F$ is the set of available fixed coordinates below the domain height, one can demand a root that fixes a given finite subset and use its largest point as a new domain, keeping the other points. This does not yet give the same support at a smaller critical point.

## 4. A failed minimal-label argument

Use the [finite cutoff tests](../rank-berkeley/04-finite-games.md) below a regular $\Lambda$ sufficiently large and fixed by $j$. Existence of arbitrarily large regular cardinals follows from [Goldberg, Theorem 2.20](https://arxiv.org/pdf/2106.05916#page=10) and its Reinhardt consequence [in the introduction](https://arxiv.org/pdf/2106.05916#page=2). Take witnesses $A$ with $H(A)$ fixing $\lambda=\kappa_\omega(j)$, with critical point below $\lambda$. Choose one label $T=(\rho,A\restriction V_{\rho+1})$ with minimal $\rho$ passing every finite test. Since the actual restrictions of $j$ have a common label, one exists. Given any finite test number $n$, one can choose $A$ and its root $g$ with $g(S_n)=S_n$ and $g(T)=A(T)$ by requiring agreement on $T$, $\lambda$, and the finitely many cutoffs in the test.

A tempting first-failure function is $f:V_\rho\to\omega$ taking a label to its least failed test. It is coded in $V_{\rho+1}$, so $A(f)$ is determined by $T$. However **$A(f)(T)$ is undefined**. Indeed $T$ contains a graph with output $A(\rho)$, so $T\notin V_{A(\rho)}$. Equally, its unique preimage under $g$ contains a graph having value $g(d)=\rho$, and is not in $V_\rho$. Replacing $T$ with an output-bounded cut makes evaluation well-defined while losing information about $A(f)$. The graph rank obstruction is genuine.
