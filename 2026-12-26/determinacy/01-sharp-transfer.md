# A countable-cover argument for transferring a rank-into-rank embedding

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is an independent argument conditional on the user-supplied draft *A canonical model of set theory*, Berkeley Inner Model Theory Group, 26 December 2026. The draft's theorems are inputs here. No claim of priority or unconditional consistency is made.

## 1. A general lemma on the first power set

Work in an ambient universe with ordinary set formation for restrictions of all embeddings used below. For an elementary class map, this can be read as a map definable with set parameters or represented in a class theory with replacement for these classes. Suppose

* $N$ is a transitive inner model of ZF containing all ambient countable sequences of its elements,
* $Y\in N$ is a transitive set and $K=L(Y)$, with the base $Y\cup\{Y\}$,
* $Y^\sharp$ exists in the ambient universe,
* $k:K\to K$ is an ambient elementary map, $k(Y)=Y$ and $k\upharpoonright Y\in N$.

Then

$$
 k\upharpoonright\mathcal P^K(Y)\in N.
$$

Use the description of Silver indiscernibles for a transitive base in [Schlutzenberg, Remark 2.4](https://arxiv.org/pdf/2006.01077#page=6). Let $I$ denote these indiscernibles and write $\vec\iota_n$ for their first $n$ elements in increasing order. Every $B\in\mathcal P^K(Y)$ is uniquely definable in $K$ by a formula with parameters $Y,\vec y,\vec\alpha$, where $\vec y\in Y^{<\omega}$ and $\vec\alpha$ is an increasing $n$-tuple from $I$.

Replace $\vec\alpha$ by $\vec\iota_n$. Existence, uniqueness and the assertion that the result is a subset of $Y$ are preserved by indiscernibility. For each $z\in Y$, the membership assertion with the additional parameter $z$ is preserved as well. Thus the result is still exactly $B$.

Consequently there is an **ambient countable list** of maps $f_m\in K$, each from a finite power of $Y$ to $\mathcal P^K(Y)$, with

$$
 \mathcal P^K(Y)=\bigcup_{m<\omega}\operatorname{ran}(f_m).
$$

Take the possible formulas, arities and lengths of tuples of indiscernibles, using the empty set for undefined outputs. The individual maps belong to $K$ by replacement in $K$, since the parameters are ordinals and $Y$. The description can use only $\Sigma_1$ defining formulas by the same remark. Hence forming the ambient sequence requires no truth predicate for a proper class. In general one cannot place the sequence in $K$.

Both $f_m$ and $k(f_m)$ belong to $K\subseteq N$. The list of pairs $\langle(f_m,k(f_m)):m<\omega\rangle$ belongs to $N$ by countable closure. In $N$ the required graph is the set of pairs

$$
 \left(f_m(\vec y),\ k(f_m)((k\upharpoonright Y)\vec y)\right),
 \qquad \vec y\in\operatorname{dom}(f_m).
$$

Elementarity gives equality with the required graph even for arguments having many presentations. No invariance of $I$ under $k$ is needed.

The same proof works for any set $D\in K$ fixed by all changes of indiscernibles, element by element. For example, it works for any fixed finite iterate of the power set over $Y$ inside $K$. For that extension one uses the elementary shift of $I$ sending its initial tuple to the chosen tuple. It fixes each element of $Y$, then each subset of $Y$ in $K$, and so on by induction.

## 2. Recovering an internal embedding at a limit rank

Suppose in addition that $\lambda$ is a limit ordinal, $Y=V_{\lambda+1}^N$, $k(\lambda)=\lambda$, $k[\lambda]$ is cofinal in $\lambda$, and $\operatorname{crit}(k)<\lambda$. We have $V_{\lambda+1}^K=Y$ by transitivity. Put

$$
 a=k\upharpoonright V_\lambda^K.
$$

By hypothesis $a\in N$. Every pair coding its graph has rank below $\lambda$, so $a\in Y\subseteq K$. Cofinality gives, for all $x\in Y$,

$$
 k(x)=\bigcup_{\alpha<\lambda}a(x\cap V_\alpha^K).
$$

Thus $k\upharpoonright Y$ itself is a set in $K$, uniformly recovered from $a,\lambda$. The lemma places the following seed measure in $N$,

$$
 U=\{B\in\mathcal P^K(Y):a\in k(B)\}.
$$

For clarity, one can work without an appeal to a choice-based ultrapower theorem. In the ambient universe consider

$$
 H=\{k(f)(a): f\in K,\ K\models f:Y\to V\}.
$$

Here the notation means a function with domain $Y$ and set range. The class $H$ contains $k[K]$ by constant functions. It contains $a$ by the identity function, and is closed under single-valued definable operations of $K$ on finite tuples from $H$. Apply the operation pointwise before applying $k$, with a default where needed. Since $a,\lambda\in H$, the formula above gives $k\upharpoonright Y\in H$. Its inverse on $k[Y]$ shows $Y\subseteq H$.

In $L(Y)$ each element has a definition from $Y$, a finite tuple of elements of $Y$, and an ordinal code. Uniformly one can use codes for the constructible levels, finitely many formulas and their ordinal parameters. If an existential statement over $K$ with parameters in $H$ has a witness, take the least ordinal code with some finite tuple from $Y$ yielding a witness. The code is in $H$ by definable closure and all the finite tuples are in $H$. The Tarski–Vaught test gives $H\prec K$. This argument does not select witnesses simultaneously over a non-wellorderable domain.

The relation on functions from $Y$ given by

$$
 f\equiv_U g \iff \{x:f(x)=g(x)\}\in U,\qquad
 f\in_U g \iff \{x:f(x)\in g(x)\}\in U
$$

is defined from $U$ in $N$, with the functions restricted to $K$. In the ambient universe the quotient is isomorphic to $H$ under $[f]\mapsto k(f)(a)$. The quotient is set-like. Indeed, if $[g]\in_U[f]$, replace $g$ off the relevant set by $\varnothing$, obtaining an equivalent representative of bounded rank depending only on $f$ and $Y$. Using least-rank representatives as sets of representatives gives an ordinary definable class relation. Each predecessor set and its finite-iteration closure are computed in $N$ by the same definitions. Their external well-foundedness and extensionality give the corresponding internal properties. The pointwise Mostowski collapses therefore exist and agree in $N$ and in the ambient universe.

The ambient collapse of $H$ contains every ordinal, since $k[\mathrm{Ord}]\subseteq H$ has order type $\mathrm{Ord}$. It fixes $Y$ and its transitive closure pointwise and satisfies $V=L(Y)$. Thus it is $K$. The map $k^\circ$ sending $x$ to the collapse of the class of the constant function with value $x$ is definable in $N$ from $U,Y$ and elementary on $K$. It agrees with $k$ on $Y$, since $k[Y]\subseteq Y$. This supplies in $N$ a set-parameter presentation of an I0 embedding, with the original critical sequence. It need not agree with $k$ on all ordinals.

## 3. Application to the supplied model

Assume ZFC with a proper class of extendibles and an I0 embedding

$$
 i:L(X)\to L(X),\qquad X=V_{\lambda+1}^{V},\quad
 \kappa=\operatorname{crit}(i),\qquad
 \lambda=\sup_{n<\omega}\kappa_n,\quad \kappa_n=i^n(\kappa).
$$

Assume **an ambient extendible $\delta<\kappa$**. This placement is explicit. Merely having extendibles above $\lambda$ does not assert it.

Let $N$ be the supplied canonical inner model. Use Proposition 2.4 for external countable closure and Theorem 3.7 for the $\delta$-cover and $\delta$-approximation properties. Write $N_\alpha=V_\alpha^N$. Each $\kappa_n$ is inaccessible in the ambient universe, as follows by the usual derived measure at $\kappa$ and elementarity in the full rank cuts below $\lambda$.

For $i:V_{\kappa_n}\to V_{\kappa_{n+1}}$ use the **argument** of Theorem 3.9. In these inaccessible ranks the predicates for $N_{\kappa_n}$ and $N_{\kappa_{n+1}}$ are uniformly defined from $N\cap H(\delta^+)$ and $\delta$, which are fixed. It follows that

$$
 i\upharpoonright N_{\kappa_n}\in N,\qquad
 i\upharpoonright N_{\kappa_n}:N_{\kappa_n}\longrightarrow N_{\kappa_{n+1}}
 \text{ is elementary}.
$$

The small-set argument for membership in $N$ uses the approximation property. For a small domain fragment $\sigma\in N$, $i[\sigma]=i(\sigma)$. The individual images are recovered inside $N$ by applying $i$ to a surjection from a fixed low rank onto $\sigma$. A small fragment extending outside the graph domain can first be intersected with the domain. All these operations involve sets lying in the two cuts.

In the next larger pair of cuts the very same predicate gives the equality **as an image of a set**

$$
 i(N_{\kappa_n})=N_{\kappa_{n+1}}.
$$

Consequently $i(N_\lambda)=N_\lambda$, since the sequence of cuts is cofinal and its image is cofinal. Countable closure also gives $i\upharpoonright N_\lambda\in N$.

In $L(X)$ the set $Y=N_{\lambda+1}$ is definable from $N_\lambda,\lambda$ by

$$
 A\in Y\iff A\subseteq N_\lambda\ \land\
 \forall\alpha<\lambda\ (A\cap N_\alpha\in N_\lambda).
$$

Indeed $L(X)$ has all ambient subsets of $N_\lambda$. For the reverse implication take the union of the countable sequence of pieces along the cofinal sequence, using countable closure of $N$. Thus $i(Y)=Y$. The same union formula as in Section 2 gives $i\upharpoonright Y\in N$. The class $K=L(Y)$ agrees in the ambient universe, $N$, and $L(X)$. Relativizing formulas gives the elementary self-map $k=i\upharpoonright K$.

A measurable above $\lambda+1$ supplies $Y^\sharp$ by restriction of its ultrapower embedding to $L(Y)$, as in the cited Remark 2.4. Sections 1 and 2 now apply. In particular the supplied theorems imply that this same canonical $N$ satisfies

$$
 \mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}
 +\text{“}\omega_1\text{ is supercompact”}
 +\mathrm{I0}(\lambda)
$$

in the sense of an elementary self-map of $L(V_{\lambda+1}^N)$ definable in $N$ from a set parameter, with critical point $\kappa$. The draft's treatment of higher extendibles in $N$ can be used separately. The proof here does not invoke the draft's blanket wording about all large-cardinal properties in Theorem 3.10.

This construction starts from a **stronger background assumption** than bare ZFC with I0. It leaves open both a bare-I0 upper bound for the full conclusion and a reversal to I0 over ZFC. No comparison with rank Berkeley or Reinhardt follows from this argument alone.
