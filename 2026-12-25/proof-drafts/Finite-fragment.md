# A finite fragment suffices for the Berkeley obstruction

> Historical draft. See the [current paper](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md) and [Lean verification](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/lean/README.md) for the main result.

*Technical draft for review. This is a mathematical companion to the proof of uniqueness. The last three sections give a version of the argument using finite lists of set-sized tables.*

All constructions take place in ZF. An embedding used in this note is a set, and every test for well-foundedness quantifies over sets in the same universe. This distinction is important when interpreting the argument in a model whose ordinals are externally ill-founded.

The main idea is to use a table of least moved ordinals in place of a truth definition for elementary self-embeddings. Its row at $a$ refers only to rows at $x<a$. Two other changes shorten the argument. The local Ketonen order uses ranks on functions directly, and its irreflexivity also gives the fixed-point conclusion for the second embedding.

## 1. Four formulas

Call $j:M\to M$ a map of the required kind if $M$ is transitive and the following hold.

1. $j$ is injective.
2. For $x,y\in M$, we have $x\in y$ if and only if $j(x)\in j(y)$.
3. If $x\in M$ belongs to no member of $M$, then $j(x)$ has the same property.
4. Whenever $\{x,y\}\in M$, we have $j(\{x,y\})=\{j(x),j(y)\}$.

The tests come from the formulas for equality, membership, belonging to no member of the domain, and being the unordered pair of two given arguments. Transitivity lets us read the last formula as an external equality of sets. Every elementary self-embedding of $M$ satisfies these four tests. The last test implies preservation of the Kuratowski pair whenever that pair belongs to $M$.

Call an ordinal $\nu$ weakly proto-Berkeley if, for every transitive set $M$ with $\nu\in M$, such a map $j$ exists with critical point below $\nu$. Its critical point is the least ordinal moved by $j$. Call a nonzero ordinal $\nu$ weakly Berkeley if for every such $M$ and every $\eta<\nu$ one can arrange $\eta<\operatorname{crit}(j)<\nu$. These conditions use the critical point requirements of the usual definitions. See Bagaria, Koellner and Woodin, [*Large Cardinals Beyond Choice*, Definition 3.2](https://par.nsf.gov/servlets/purl/10149501#page=11) and [Definition 3.4](https://par.nsf.gov/servlets/purl/10149501#page=14).

**Claim.** There cannot be ordinals $\delta<\theta$ such that $\delta$ has the weak proto-Berkeley property and $\theta$ has the weak Berkeley property.

**A fixed parameter.** Either property allows us to require that the map fix a prescribed set $b$. Given the ordinal $\nu$ under consideration, take a transitive set $A$ containing $\nu$ and $\{b\}$ as elements. Let

$$
B=A\setminus\{b\},\qquad N=A\cup\{B\}.
$$

We have $\{b\}\in B$, so $B\ne b$ by Foundation. Also $B\notin A$, since otherwise $B\in B$. The set $N$ is transitive. Its unique element belonging to no member of $N$ is $B$. Indeed, $b$ belongs to $\{b\}$, every other element of $A$ belongs to $B$, and each member of $N$ is a subset of $A$. Therefore a map on $N$ of the required kind fixes $B$. It fixes $b$ as well, by injectivity and reflection of membership, since $b$ is the only other element of $N$ omitted by $B$.

**Finitely many tables.** An ordered pair can package two fixed parameters. This works for any fixed finite list. In particular we may fix the graph of a function $F$ on a set $S$. For $x\in S$, preservation of membership and pairs gives

$$
\langle j(x),j(F(x))\rangle\in F,
\qquad j(F(x))=F(j(x)).
$$

Iterated function graphs give the corresponding rule for several variables. A predicate can be encoded by a function taking the two fixed values $0$ and $1$. These observations let us require preservation of any prescribed finite list of operations and predicates on set domains. The operations may be complex as long as their tables exist as sets. Each table below is obtained by ordinary first-order definitions and set recursion.

## 2. Ranks on functions

Fix an ordinal $a$. We write $\operatorname{Thin}(a)$ for the assertion that for every $b<a$ there is no surjection onto $a$ from a subset of $\mathcal P^2(b)$. The exponent on $\mathcal P$ denotes iteration.

For $b\le a$ and an ultrafilter $D$ on $b$, compare functions $f,g:b\to a$ by

$$
\ell_b(f,g)=\{x<b:f(x)\in g(x)\},\qquad
f<_{D}g\quad\Longleftrightarrow\quad \ell_b(f,g)\in D.
$$

When this relation is well-founded on the set of functions, write $r_D(f)$ for the rank of $f$ under it. Let $\mathcal W_b^a$ consist of those ultrafilters with well-founded function comparison, with one extra condition when $b<a$. In that case require $r_D(f)<a$ for every $f:b\to a$. Write $\mathcal W(a)=\mathcal W_a^a$.

A definable map from the function set to the ordinals that strictly increases along $<_{D}$ proves well-foundedness. On any nonempty subset, its image is a set of ordinals and has a least element. Well-founded induction shows that the canonical rank is pointwise at most the given map. This is the only fact needed to check the extra condition.

For $E\in\mathcal W_b^a$ and a family $w$ whose coordinates satisfy $w_x\in\mathcal W_x^a$ on a member of $E$, set

$$
A\in\Sigma_E w
\quad\Longleftrightarrow\quad
\{x<b:A\cap x\in w_x\}\in E
\qquad (A\subseteq b).
$$

Write $D\triangleleft_b^a E$ if $D=\Sigma_E w$ for such a family. Each sum uses a single witnessing family. Arbitrary values off the set of valid coordinates have no effect. One can even let $w$ be an arbitrary set, conventionally reading $w_x=\varnothing$ if evaluation at $x$ fails to have a unique value.

**Closure under sums.** The ultrafilter laws follow coordinate by coordinate on the valid set. For $f:b\to a$ form the function $\widehat f:b\to a$ taking the value $r_{w_x}(f\upharpoonright x)$ at a valid $x$ and an arbitrary value below $a$ elsewhere, for example $x$. The values are below $a$ by the extra condition at $x<a$. If $f<_{\Sigma_E w}g$, then on an $E$-large set of valid coordinates we have $f\upharpoonright x<_{w_x} g\upharpoonright x$. Thus $\widehat f<_E\widehat g$. The map $f\mapsto r_E(\widehat f)$ is a strictly increasing ordinal measure, bounded by $a$ in the sense of taking values strictly below $a$ when $b<a$. This proves $\Sigma_E w\in\mathcal W_b^a$.

**Well-foundedness.** Assume $\operatorname{Thin}(a)$. Induct on $b\le a$ and denote the rank of $\triangleleft_x^a$ at every lower level $x<b$ by $\rho_x^a$. These ranks take values below $a$. In fact, their ranges are downward closed, by induction on the corresponding well-founded relations. If a rank reached $a$, restricting the rank function to arguments of rank below $a$ would give a partial surjection from $\mathcal P^2(x)$ onto $a$.

Let $Y$ be a nonempty subset of $\mathcal W_b^a$ and take $E\in Y$. We may suppose there is a predecessor of $E$ in $Y$. For every representation $D=\Sigma_E w$ of such a predecessor, consider the function $s_w:b\to a$ with

$$
s_w(x)=\rho_x^a(w_x)
$$

at the valid coordinates. At invalid coordinates we may use any value below $a$, for example $x$. The set of all these functions exists by Separation on the functions $b\to a$. Choose a $<_E$-minimal member of this set and take one witnessing family $w$ for it.

If $C=\Sigma_D v$ is a predecessor of $D$ in $Y$, the validity set for $v$ belongs to $D$. For $E$-almost all $x$, the family $v\upharpoonright x$ is therefore valid $w_x$-almost everywhere. Set $u_x=\Sigma_{w_x}(v\upharpoonright x)$ on these coordinates. Closure under sums gives $u_x\triangleleft_x^a w_x$ there. Also $C=\Sigma_E u$, since for every $A\subseteq b$, testing $A\cap x$ in $u_x$ amounts to testing

$$
\{y<b:A\cap y\in v_y\}\cap x
$$

in $w_x$. It follows that $s_u<_E s_w$, a contradiction. Hence $D$ is minimal in $Y$.

We write $\rho_a$ for the rank of $\triangleleft_a^a$ on $\mathcal W(a)$. If $a<L$ and $\operatorname{Thin}(L)$, then $\rho_a$ takes values below $L$ by the same downward closure argument. In any table that mentions a rank for which the underlying relation is not well-founded, use a fixed default. Only ranks for well-founded relations enter into comparisons.

This argument modifies the methods in Gabriel Goldberg's [*Measurable cardinals and choiceless axioms*, Theorem 4.2](https://arxiv.org/pdf/2106.05916#page=17) and [Lemma 4.6](https://arxiv.org/pdf/2106.05916#page=18). It avoids the need to take a quotient, to choose representatives, or to infer well-foundedness from a condition on countable sequences.

## 3. Traces and fixed ultrafilters

For $b\le a$, let $T(j,a,b)$ abbreviate the following finite requirements on $j$, with all displayed applications defined.

- $j(a)$ is an ordinal.
- On subsets of $b$, the map $j$ preserves binary intersections and sends $b\setminus A$ to $j(b)\setminus j(A)$.
- For functions $f,g:b\to a$, their images are functions $j(b)\to j(a)$ and $j(\ell_b(f,g))=\ell_{j(b)}(j(f),j(g))$.

If $T(j,a,b)$ and $\xi\in j(b)$, the trace

$$
D=\{A\subseteq b:\xi\in j(A)\}
$$

is an ultrafilter on $b$. The map $f\mapsto j(f)(\xi)$ strictly increases along $<_D$. Consequently $D\in\mathcal W_b^a$ whenever $b=a$ or $j(a)=a$.

For $D\in\mathcal W(a)$, let $M(p,a,D)$ mean that the following requirements hold.

- $p(a)=a$ and $x\le p(x)$ whenever $x<a$.
- If $A\subseteq a$, then $p(A)\subseteq a$, and $x\in A$ if and only if $p(x)\in p(A)$ for $x<a$.
- For $x<a$ we have $T(p,a,x)$, and for $A\subseteq a$ we have $p(A\cap x)=p(A)\cap p(x)$.
- For $A\subseteq a$, membership of $A$ in $D$ is equivalent to membership of $p(A)$ in $p(D)$.

Suppose $\operatorname{Thin}(a)$, $M(p,a,D)$ and $p(D)\in\mathcal W(a)$. Put $B=\{x<a:x<p(x)\}$. If $B\in p(D)$, the family

$$
w_x=\{A\subseteq x:x\in p(A)\}\qquad(x\in B)
$$

gives a representation of $D$ below $p(D)$. Indeed, the trace calculation gives $w_x\in\mathcal W_x^a$, and $A\cap x\in w_x$ precisely when $x\in p(A)$ at each $x\in B$. Hence $\rho_a(D)<\rho_a(p(D))$.

If $B\notin p(D)$, then each $A\subseteq a$ agrees with $p(A)$ on a member of $p(D)$, namely the fixed points below $a$. The last clause of $M$ yields $p(D)=D$. Thus we have both implications

$$
\begin{aligned}
\rho_a(D)=\rho_a(p(D)) &\ \Longrightarrow\ p(D)=D,\\
p(D)=D &\ \Longrightarrow\ \operatorname{Fix}_a(p)\in D,
\end{aligned}
$$

where $\operatorname{Fix}_a(p)=\{x<a:p(x)=x\}$. In the second implication, if $B$ were large then the strict inequality above would contradict $p(D)=D$. This also proves the fixed-point conclusion of Lemma 10 of the main proof in the case needed here.

## 4. A recursive table of least moved ordinals

Fix $X=\mathcal P^5(\theta\cup\omega)$. For $a<\theta$, let $\mathcal S_a$ be the set of all functions $\omega\to\mathcal P^2(a)$. The set $X$ contains every subset of $a$, every ultrafilter on $a$, every graph of a function between ordinals at most $a$, and all members of $\mathcal S_a$. This follows by using Kuratowski pairs and the transitivity of $\theta\cup\omega$. We use the same $X$ at all levels.

Define a table $m(a,S)$ for $a<\theta$ and $S\in X$ by recursion on $a$. To construct the row at $a$, call $t:X\to X$ admissible at $a$ if $t[a]\subseteq a$, $t(\xi)\ge\xi$ for every $\xi<a$, and, for every $x<a$ with $t(x)=x$, the following two clauses hold.

1. For $D\in\mathcal W(x)$, we have $M(t,x,D)$ and $t(D)\in\mathcal W(x)$. If $\rho_x(D)<\theta$, then $t(\rho_x(D))=\rho_x(t(D))$.
2. For $R\in\mathcal S_x$, if $t(R(n))=R(n)$ for every $n<\omega$, then $t(R)=R$. For every $R\in X$, if $t(R)=R$ and $m(x,R)<x$, then $t(m(x,R))=m(x,R)$.

Write $B_a(t)=\{x<a:x<t(x)\}$ when $t$ maps $a$ into itself. For $S\in X$, take $m(a,S)$ to be the least ordinal $\xi<a$ for which there exists a map $t$ admissible at $a$ satisfying

$$
t(\xi)\ne\xi,\qquad
B_a(t)\notin S(n)\quad(n<\omega).
$$

Use $m(a,S)=0$ if there is no such $\xi$, with the usual empty-set default on undefined values of $S(n)$. For sequences of ultrafilters these conditions are exactly the fixed-point tests, since admissible maps never decrease ordinals.

The second clause in admissibility refers to $m(x,R)$ only when $x<a$. By construction $m(x,R)\le x$ and hence it belongs to $X$. The other arguments in the two clauses are also in $X$. In particular $R$ and all its values $R(n)$ lie in $X$.

Each row is obtained by Separation and Replacement using the preceding rows. This is ordinary set recursion on $\theta$. It produces a set table and a first-order predicate for admissibility at $a<\theta$. Impose a fixed default on the other arguments of any operation before taking its graph.

## 5. The two maps supplied by the hypotheses

Assume $\delta<\theta$ as in the claim. All the following requests refer to the fixed-parameter construction of Section 1. For both maps require preservation of these finite tables, where $u,v$ are ordinals as appropriate.

- The power set operation, ordinal successor, intersection, difference and the subset relation.
- The function space $(u,v)\mapsto{}^u v$ and the comparison set $(u,f,g)\mapsto\ell_u(f,g)$.
- The operations $u\mapsto\mathcal W(u)$, $(u,D)\mapsto\rho_u(D)$, $u\mapsto\mathcal S_u$, $(u,t)\mapsto B_u(t)$ and $(u,R)\mapsto m(u,R)$.
- The predicates $\operatorname{Thin}(u)$, “$g$ maps $s$ onto $u$”, and “$t$ is admissible at $u$”.

Also require that $\theta$, $X$, $\omega$, $0$ and $1$ be fixed. For instance, take all operation and predicate inputs from the set $B=\mathcal P^8(\theta\cup\omega)$ and add $B$ to the fixed parameters. To check the size of this domain, its successive power set levels are nested. A function between subsets of $\mathcal P^k(\theta\cup\omega)$ belongs to $\mathcal P^{k+3}(\theta\cup\omega)$. Indeed, each ordered pair of arguments and values is in the second power set of that level. In particular a candidate $t$ at $a<\theta$ belongs to the eighth level, and a sequence in $\mathcal S_a$ belongs to the fifth level. An operation table may itself be of higher rank. Its presence among the fixed parameters ensures that its outputs are available by transitivity.

**The first map.** All the preceding tables are available before the critical point of the first map is known. Use the weak Berkeley property of $\theta$ with lower bound $\delta$. Let $e$ be the resulting map and put $h=\operatorname{crit}(e)$ and $L=e(h)$. Then $\delta<h<L<\theta$, since $e$ fixes $\theta$ and every ordinal below $h$, preserves membership, and moves $h$.

For every $b<h$, the ordinal $b$ is fixed both as a set and pointwise. The same holds for $\mathcal P(b)$ and $\mathcal P^2(b)$. Indeed, each power set is fixed by the controlled operation, and membership of every point in a subset of the preceding level is unchanged. This also gives $e(s)=s$ for $s\subseteq\mathcal P^2(b)$, since $e(s)\subseteq\mathcal P^2(b)$ and every point there is fixed.

Now $\operatorname{Thin}(h)$ holds. An alleged surjection $g:s\to h$ for $s\subseteq\mathcal P^2(b)$ and $b<h$ would give a surjection $e(g):s\to L$ by the controlled predicate. Both the domain and its members are fixed. For each $x\in s$, preservation of the pair $\langle x,g(x)\rangle$ gives $e(g)(x)=g(x)<h$, a contradiction. The controlled predicate $\operatorname{Thin}$ gives $\operatorname{Thin}(L)$ as well.

Since $T(e,h,h)$ holds by the controlled operations, for every $\beta<L$ the trace

$$
D_\beta=\{A\subseteq h:\beta\in e(A)\}
$$

belongs to $\mathcal W(h)$. The rank bounds in Section 2 justify the recursion

$$
\beta_0=h,\qquad \beta_{n+1}=\rho_h(D_{\beta_n}),\qquad
S(n)=D_{\beta_n}\qquad(n<\omega).
$$

Every $\beta_n$ is below $L$ and $S\in\mathcal S_h$. All of this is set recursion, also when interpreted in a nonstandard model.

**The second map.** Apply the weak proto-Berkeley property of $\delta$, with the same controls and with $h,S$ as additional fixed parameters. Let $q$ be the resulting map with critical point $c<\delta$. It fixes all $n<\omega$ by induction, using the successor table and the fixed value $0$. Since $q$ fixes $S$, preservation of the pairs in its graph gives $q(S(n))=S(n)$ for every $n$.

We record what the controls imply at any ordinal $x\le h$ fixed by $q$.

- The map takes $x$ into itself and is strictly increasing on its ordinals by preservation of membership. Thus $q(y)\ge y$ for $y<x$ by ordinal induction.
- Subsets of $x$ are taken to subsets of $x$, since $q$ preserves the power set operation. For $y<x$, the conditions $T(q,x,y)$ follow from the function spaces, intersections, differences and comparison sets. Together with the membership tests and preservation of intersections, this gives $M(q,x,D)$ for $D\in\mathcal W(x)$.
- We have $q(D)\in\mathcal W(x)$ and $q(\rho_x(D))=\rho_x(q(D))$ by the controlled tables. For $R\in\mathcal S_x$, we have $q(R)\in\mathcal S_x$. If $q$ fixes $R(n)$ for every $n<\omega$, then $q(R)=R$ by evaluation of the graph on the same domain. More generally, if $R\in X$ and $q(R)=R$, then the table for $m$ gives $q(m(x,R))=m(x,R)$.

For $x=h$ these conclusions and Section 3 give $\operatorname{Fix}_h(q)\in S(n)$ for every $n$. Also $q(X)=X$. Therefore $t_0=q\upharpoonright X$ is a candidate at $h$ satisfying the fixed-point tests. It is admissible because at each fixed $x<h$ the preceding conclusions apply, and every argument to $t_0$ in the two clauses of admissibility belongs to its domain. Finally $t_0(c)\ne c$. It follows that $m(h,S)<h$.

## 6. The contradiction

Put $\xi=m(h,S)$ and take an admissible $t$ witnessing this value. Thus $t(\xi)\ne\xi$ and $B_h(t)\notin S(n)$ for every $n$. The control for admissibility gives an admissible map $p=e(t)$ at $L$. The control for moved points gives

$$
e(B_h(t))=B_L(p).
$$

By the definition of $S$, each $\beta_n$ is outside $B_L(p)$. Since $p$ is admissible, this means that $p$ fixes each $\beta_n$, including $\beta_0=h$. For every $n$, apply the first clause of admissibility at the lower level $h$ to $D=S(n)$. Since $\rho_h(D)=\beta_{n+1}<L<\theta$, the clause gives all the hypotheses of Section 3 and

$$
\rho_h(p(D))=p(\rho_h(D))=\rho_h(D).
$$

It follows that $p(D)=D$. As $S\in\mathcal S_h$, the second clause gives $p(S)=S$. Since $m(h,S)<h$, the same clause yields $p(m(h,S))=m(h,S)$.

Both $\xi$ and $t(\xi)$ lie below $h$, so $e$ fixes them. The image of the pair $\langle\xi,t(\xi)\rangle\in t$ gives $p(\xi)=t(\xi)\ne\xi$. This is impossible.

The proof only tests the four formulas at the start, with maps internal to the given set universe. In particular, the finite-fragment statement avoids a separate claim of correctness of an internal truth predicate for nonstandard formulas. It applies to the usual Berkeley property because full elementarity supplies those four tests.

## 7. Reading the formal definitions

The local comparison is developed in `KetonenBase.lean` and `Ketonen.lean`. In the notation there, $D\in\mathcal W_b^a$ is `D ∈ KW a b`, the sum is `kSum`, and the rank at the top level is `kRank a a`. The statements `trace_mem_KW`, `kSum_mem_KW` and `kWF` implement the trace argument, closure and well-foundedness. The comparison `movedSet_KRel` is used twice. It rules out a moved ultrafilter of unchanged rank and rules out a large set of moved points for a fixed ultrafilter. The two applications are available as `fixed_of_rank_eq` and `large_of_fixed`.

There is a distinction between the model's sets and the ambient language of the proof assistant. A model's ordinal may be ill-founded from the outside. Its induction and recursion principles are used only with predicates that have first-order definitions. In particular, an embedding considered by the four tests has an internal graph.

The definability judgments `DP` and `DT` in `FirstOrder.lean` describe predicates and operations on assignments to a context. Their rules have the usual first-order interpretation, by induction on derivations. A predicate uses finitely many coordinates of its context and parameters from the model. An operation has such a definition of its graph. Parameters and variable projections give the base terms. For a unique description the defining predicate already gives the graph. For an atomic test on terms, existentially bind their values using their graphs. The Boolean rules combine formulas. Under a binder each coordinate of the enlarged context is the new variable or an old coordinate, so quantifying over the new variable produces an ordinary first-order formula. In particular, specializing a unary definability judgment to a single fresh variable recovers a first-order definition with parameters. This explains the role of the hypotheses on every use of Separation and Replacement.

Ordinary reasoning in the metatheory, including selecting an object whose existence and uniqueness have been proved, is separate from any choice principle in the set universe. No internal well-order of the ultrafilters, simultaneous choice of representatives or external induction along the model's ordinal relation is used.
