# At most one Berkeley cardinal in ZF

> Historical draft. See the [current paper](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md) and [Lean verification](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/lean/README.md) for the main result.

*Independent proof draft for review. No claim of priority is made.*

We give an argument in ZF that there is at most one Berkeley cardinal. In particular, there is no limit club Berkeley cardinal. This argument alone does not address a single Berkeley cardinal. See the [subsequent proof](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md) for that case.

The key observation concerns an elementary embedding of rank segments with critical point $h$. From this embedding we obtain a sequence of ultrafilters on $h$. Every nontrivial elementary self-embedding of $V_h$ moves a set of ordinals large for at least one of these ultrafilters. A self-embedding of $V_{h+\omega}$ that fixes $h$ and the sequence must fix almost every ordinal below $h$ for each of the ultrafilters. A proto-Berkeley cardinal at or below $h$ would supply such an embedding with critical point below $h$.

The proof uses neither the Axiom of Choice nor Dependent Choice. In particular, we prove well-foundedness by finding minimal elements in arbitrary nonempty subsets and work with quotient orders without selecting systems of representatives.

## 1. Statement and consequences

All elementary embeddings here are between sets equipped with the membership relation. Elementarity refers to the full first-order language of membership. The critical point $\operatorname{crit}(j)$ is the least ordinal moved by $j$, whenever such an ordinal exists. We use the usual cumulative hierarchy $V_\alpha$.

We follow Joan Bagaria, Peter Koellner and W. Hugh Woodin, [*Large Cardinals Beyond Choice*](https://doi.org/10.1017/bsl.2019.28), *Bulletin of Symbolic Logic* **25** (2019), 283–318. References to their definition and theorem numbers use the preprint.

- An ordinal $\delta$ is **proto-Berkeley** if every transitive set $M$ with $\delta\in M$ admits an elementary $j:M\to M$ with $\operatorname{crit}(j)<\delta$. [Definition 3.2, p. 11](https://par.nsf.gov/servlets/purl/10149501#page=11)
- A **Berkeley cardinal** is a nonzero cardinal $\delta$ such that for each such $M$ and every $\eta<\delta$, one can arrange $\eta<\operatorname{crit}(j)<\delta$. [Definition 3.4, p. 14](https://par.nsf.gov/servlets/purl/10149501#page=14)
- A **club Berkeley cardinal** is a regular uncountable cardinal $\delta$ such that, for each such $M$ and every closed unbounded $C\subseteq\delta$, one can arrange $\operatorname{crit}(j)\in C$. A **limit club Berkeley cardinal** is a club Berkeley cardinal that is a limit of Berkeley cardinals. [Definition 3.8, p. 18](https://par.nsf.gov/servlets/purl/10149501#page=18) and [Definition 3.9, p. 20](https://par.nsf.gov/servlets/purl/10149501#page=20)

Every club Berkeley cardinal is Berkeley, by taking final segments for $C$. Every Berkeley cardinal is proto-Berkeley.

**Theorem 1.** Suppose there is an elementary embedding

$$
e:V_{h+\omega}\longrightarrow V_{L+\omega},
\qquad \operatorname{crit}(e)=h,\qquad e(h)=L.
$$

Then no ordinal $\delta\le h$ is proto-Berkeley.

**Corollary 2.** There is at most one Berkeley cardinal. Hence there is no limit club Berkeley cardinal.

*Proof.* Suppose $\delta<\theta$ are Berkeley cardinals. Put $\Gamma=\theta+\omega\cdot 2$. Apply the Berkeley property of $\theta$ to $V_\Gamma$, with lower bound $\delta$, to obtain an elementary $j:V_\Gamma\to V_\Gamma$ with

$$
\delta<h=\operatorname{crit}(j)<\theta.
$$

Set $L=j(h)$. The action of $j$ on ordinals is strictly increasing, so $j(\xi)\ge\xi$ for each ordinal $\xi$ in its domain. Since $j$ moves $h$, we have $L>h$. The set $V_{h+\omega}$ belongs to $V_\Gamma$. Its image is $V_{L+\omega}$. Indeed, $V_\Gamma$ computes the hierarchy at each of its ordinal indices correctly, and the sequence $\langle h+n:n<\omega\rangle$ with its supremum is available there. Its image has terms $L+n$ and supremum $L+\omega$.

Relativizing formulas to $V_{h+\omega}$ shows that $e=j\upharpoonright V_{h+\omega}$ meets the hypotheses of Theorem 1. This contradicts the proto-Berkeley property of $\delta$. A limit club Berkeley cardinal would give a Berkeley cardinal with a smaller Berkeley cardinal below it. $\square$

The paper of Bagaria, Koellner and Woodin also gives a conditional reflection theorem under the limit club Berkeley hypothesis, [Theorem 3.9, p. 20](https://par.nsf.gov/servlets/purl/10149501#page=20). Corollary 2 concerns the hypothesis of that implication.

Sections 2–6 prove Theorem 1. The appendix lowers the required domain of $e$ to $V_{h+1}$. Corollary 2 uses only the displayed version of Theorem 1.

## 2. Two bounds on ranks

Fix $e,h,L$ as in Theorem 1. We will use two facts for both $c=h$ and $c=L$.

**Lemma 3.** Each $c$ is a limit ordinal above $\omega$ and has the following boundedness property.

$$
\tag{1}
\text{If }\gamma<c,\ X\subseteq V_\gamma,\ f:X\to c,
\text{ then }\sup f[X]<c.
$$

*Proof.* The critical point $h$ cannot be finite, $\omega$, or a successor ordinal. The finite ordinals are fixed, as is $\omega$ whenever present, since it is the least nonzero limit ordinal. Also, the successor of any fixed ordinal is fixed whenever it belongs to the domain. By elementarity, $L$ is also a limit ordinal above $\omega$.

The embedding $e$ fixes every member of $V_h$. To see this, first note that $e(V_\gamma)=V_\gamma$ for $\gamma<h$, since $e(\gamma)=\gamma$ and both rank segments compute these levels correctly. If $V_\gamma$ is fixed pointwise, then for $x\subseteq V_\gamma$ we have $e(x)\subseteq V_\gamma$ and $y\in e(x)$ exactly when $y\in x$ for all $y\in V_\gamma$. This gives the assertion by induction.

Suppose $f:X\to h$ as in (1) is cofinal. Its graph is a subset of $V_h$, since $h$ is a limit ordinal and we use Kuratowski ordered pairs. Thus $e(f)$ is defined. Its domain is $e(X)=X$, and for $x\in X$,

$$
e(f)(x)=e(f)(e(x))=e(f(x))=f(x).
$$

Thus $e(f)$ has range contained in $h$, although by elementarity it must be cofinal in $L>h$.

Property (1) for $c$ is absolute between $V_{c+\omega}$ and the universe. For $\gamma<c$, the level $V_\gamma$ and every subset $X$ of that level belong to $V_c$. All candidate function graphs belong to $V_{c+1}$, and the bound on the range is a statement about the ordinals below $c$. Hence elementarity transfers (1) from $h$ to $L$. $\square$

Here and below, a relation $R$ on a set $X$ is well-founded if every nonempty subset of $X$ has an $R$-minimal element. Its rank function is given by well-founded recursion,

$$
r(x)=\sup\{r(y)+1:y\mathrel{R}x\}.
$$

**Lemma 4.** Suppose $c$ satisfies Lemma 3, $\gamma<c$, and $X\subseteq V_\gamma$. If $R$ is a well-founded relation on $X$, then $r[X]$ is bounded in $c$, and $r\in V_c$.

*Proof.* The set $r[X]$ is downward closed. Indeed, if $\beta<r(x)$, there is a predecessor $y$ with $r(y)\ge\beta$. If the inequality is strict, apply the induction hypothesis at $y$ to see that $\beta$ is attained. Thus if any rank were at least $c$, the restriction of $r$ to the points with rank below $c$ would map a subset of $V_\gamma$ onto $c$, contrary to (1). Now apply (1) to $r:X\to c$ itself. The ranks of the coordinates of its graph have a common upper bound strictly below $c$, so $r\in V_c$. $\square$

## 3. A local form of the Ketonen order

We adapt the comparison argument of Gabriel Goldberg, [*Measurable cardinals and choiceless axioms*, Theorem 4.2](https://arxiv.org/pdf/2106.05916#page=17) and [Lemma 4.6](https://arxiv.org/pdf/2106.05916#page=18). Only functions with values in $h$ enter the comparison. We give the proofs for this restricted relation, so that all ranks used below can be computed from sets in $V_L$.

For $\alpha\le h$ and an ultrafilter $U$ on $\alpha$, let

$$
Q_\alpha(U)={}^{\alpha}h/{U}.
$$

All ultrafilters are proper, and principal ultrafilters are allowed. Functions are equivalent when they agree on a member of $U$. On their equivalence classes put

$$
[f]_U<_U[g]_U
\quad\Longleftrightarrow\quad
\{\xi<\alpha:f(\xi)<g(\xi)\}\in U.
$$

This is a strict linear order. Let $\mathcal W_\alpha$ consist of exactly those $U$ for which it is a well-order. For $U\in\mathcal W_\alpha$, write $\iota_U(f)$ for the order type of the strict initial segment below $[f]_U$. We require well-orderedness directly and make no inference from countable completeness to well-foundedness.

**Lemma 5.** If $\alpha<h$, $U\in\mathcal W_\alpha$ and $f:\alpha\to h$, then $\iota_U(f)<h$.

*Proof.* By (1), take $0<\zeta<h$ strictly above every value of $f$. Every class below $[f]_U$ has a representative with values below $\zeta$. For any given representative $g$ of such a class, change its values to $0$ wherever they are at least $\zeta$. The resulting function agrees with $g$ on the $U$-large set where $g<f$.

For some $\gamma<h$ all functions from $\alpha$ into $\zeta$ belong to $V_\gamma$, since $\alpha,\zeta<h$ and $h$ is a limit. If the initial segment had order type at least $h$, mapping bounded representatives to their positions, restricted to positions below $h$, would give a surjection from a subset of $V_\gamma$ onto $h$. This contradicts (1). $\square$

For $E\in\mathcal W_\alpha$, consider sequences $w=\langle w_\xi:\xi<\alpha\rangle$ with

$$
B_w=\{\xi<\alpha:w_\xi\in\mathcal W_\xi\}\in E.
$$

We put $w_\xi=\varnothing$ off $B_w$. In particular $\mathcal W_0$ is empty. Define the sum $\Sigma_E w$ by

$$
\tag{2}
A\in\Sigma_E w
\quad\Longleftrightarrow\quad
\{\xi<\alpha:A\cap\xi\in w_\xi\}\in E
\qquad (A\subseteq\alpha).
$$

For $D,E\in\mathcal W_\alpha$, put $D\triangleleft_\alpha E$ if $D=\Sigma_E w$ for some such $w$.

**Lemma 6.** The sum in (2) belongs to $\mathcal W_\alpha$.

*Proof.* On $B_w$ the ultrafilter laws hold coordinatewise. Taking the $E$-large sets of coordinates gives the ultrafilter laws for $D=\Sigma_E w$. For $f:\alpha\to h$ define

$$
\widehat f(\xi)=
\begin{cases}
\iota_{w_\xi}(f\upharpoonright\xi) & \xi\in B_w,\\
0 & \xi\notin B_w.
\end{cases}
$$

All these values are below $h$ by Lemma 5. On $B_w$, comparing $\widehat f(\xi)$ and $\widehat g(\xi)$ amounts to comparing $f$ and $g$ modulo $w_\xi$ on $\xi$. By (2) this gives

$$
[f]_D<[g]_D\ \Longleftrightarrow\ [\widehat f]_E<[\widehat g]_E,
\qquad
[f]_D=[g]_D\ \Longleftrightarrow\ [\widehat f]_E=[\widehat g]_E.
$$

Thus $Q_\alpha(D)$ embeds into the well-order $Q_\alpha(E)$. $\square$

**Lemma 7.** For every $\alpha\le h$, the relation $\triangleleft_\alpha$ is well-founded on $\mathcal W_\alpha$.

*Proof.* Proceed by induction on $\alpha$. Let $\rho_\xi$ be the rank function already obtained for $\xi<\alpha$. Its values are below $h$ by Lemma 4 with $c=h$, since $\mathcal W_\xi\subseteq V_{\xi+2}$ and $\xi+2<h$.

Fix $E\in\mathcal W_\alpha$. For each representation $D=\Sigma_E w$, put

$$
a_w(\xi)=
\begin{cases}
\rho_\xi(w_\xi)&\xi\in B_w,\\
0&\xi\notin B_w.
\end{cases}
$$

For $D\triangleleft_\alpha E$ set

$$
s_E(D)=\min\{\iota_E(a_w):D=\Sigma_E w\}.
$$

The minimum is over a nonempty set of ordinals. We claim that

$$
\tag{3}
C\triangleleft_\alpha D\triangleleft_\alpha E
\quad\Longrightarrow\quad
C\triangleleft_\alpha E\ \text{ and }\ s_E(C)<s_E(D).
$$

Take one $w$ attaining the minimum for $D$ and any representation $C=\Sigma_D v$. Since $B_v\in D$, by (2) we have

$$
B=\{\xi\in B_w:B_v\cap\xi\in w_\xi\}\in E.
$$

For $\xi\in B$ put $u_\xi=\Sigma_{w_\xi}(v\upharpoonright\xi)$, and put $u_\xi=\varnothing$ elsewhere. Lemma 6 gives $u_\xi\in\mathcal W_\xi$ on $B$, and the definition gives $u_\xi\triangleleft_\xi w_\xi$. To check the sum, for $A\subseteq\alpha$ write $T_A=\{\eta<\alpha:A\cap\eta\in v_\eta\}$. For each $\xi\in B$ we have

$$
A\cap\xi\in u_\xi
\quad\Longleftrightarrow\quad
T_A\cap\xi\in w_\xi.
$$

Consequently $A\in\Sigma_E u$ if and only if $T_A\in D$, equivalently $A\in C$. Also $a_u(\xi)<a_w(\xi)$ on $B$. Hence

$$
s_E(C)\le\iota_E(a_u)<\iota_E(a_w)=s_E(D),
$$

as claimed.

For any nonempty $Y\subseteq\mathcal W_\alpha$, take $E\in Y$. If it has a predecessor in $Y$, take one with least $s_E$ among those predecessors. By (3) this member is minimal in $Y$. Otherwise $E$ itself is minimal. This proves well-foundedness without selecting a descending sequence. $\square$

Let $\rho=\rho_h$ be the resulting rank function on $\mathcal W_h$. Lemma 4 with $c=L$ applies because $\mathcal W_h\subseteq V_{h+2}$ and $h+2<L$. Thus $\rho\in V_L$ and all its values are below $L$.

We will need the fact that **$\rho$ is definable in $V_L$ from $h$ alone**. The definition of $\mathcal W_\alpha$ for $\alpha\le h$ uses all subsets of $\alpha$, all functions $\alpha\to h$, their equivalence classes and all subsets of the quotient. These sets have rank below $h+\omega\le L$, as do the witnessing sequences in (2). Therefore $V_L$ computes the same $\mathcal W_\alpha$ and the same relation $\triangleleft_\alpha$. The rank recursion for $\rho$ quantifies over the predecessors in this set relation and over ordinals in the indicated suprema. It is absolute for the given function. The function exists in $V_L$ by the rank bound and is unique by external well-founded induction. This proves definability.

## 4. Fixing the rank forces the ultrafilter to be fixed

**Lemma 8.** Suppose $p:V_L\to V_L$ is elementary and $p(h)=h$. If $D\in\mathcal W_h$ and $p(D)\ne D$, then

$$
D\triangleleft_h p(D)
\qquad\text{and}\qquad
\rho(D)<p(\rho(D)).
$$

*Proof.* We have $p(\mathcal W_h)=\mathcal W_h$ and $p(\rho)=\rho$ by definability. Put

$$
M=\{\xi<h:\xi<p(\xi)\}.
$$

We claim $M\in p(D)$. Otherwise the set of fixed ordinals below $h$ belongs to $p(D)$. On this set, $A$ and $p(A)$ agree for every $A\subseteq h$, by elementarity of $p$. Thus

$$
A\in D\quad\Longleftrightarrow\quad p(A)\in p(D)
\quad\Longleftrightarrow\quad A\in p(D),
$$

contradicting $p(D)\ne D$.

For $\xi\in M$ put

$$
w_\xi=\{A\subseteq\xi:\xi\in p(A)\}.
$$

Set $w_\xi=\varnothing$ off $M$. Since $\xi<p(\xi)$, evaluation at $\xi$ gives an ultrafilter on $\xi$ in the displayed formula. For functions $f:\xi\to h$, the rule $[f]_{w_\xi}\mapsto p(f)(\xi)$ is an order embedding into $h$. Indeed, $p(h)=h$, and $p$ carries the agreement and strict comparison sets of any two functions to those of their images. Hence $w_\xi\in\mathcal W_\xi$.

For $\xi\in M$ and $A\subseteq h$,

$$
A\cap\xi\in w_\xi
\quad\Longleftrightarrow\quad
\xi\in p(A)\cap p(\xi)
\quad\Longleftrightarrow\quad
\xi\in p(A).
$$

Since $M\in p(D)$, formula (2) gives $D=\Sigma_{p(D)}w$. The rank inequality follows from $\rho(D)<\rho(p(D))=p(\rho(D))$. $\square$

## 5. A countable family of tests

For each $\beta<L$ define the ultrafilter on $h$ derived from $e$ at $\beta$ by

$$
D_\beta=\{A\subseteq h:\beta\in e(A)\}.
$$

The ultrafilter laws follow from $e(h)=L$ and preservation of intersections and relative complements. For $f:h\to h$, evaluation $[f]_{D_\beta}\mapsto e(f)(\beta)$ embeds $Q_h(D_\beta)$ into $L$ by the same comparison of agreement and strict comparison sets used in Lemma 8. Thus $D_\beta\in\mathcal W_h$.

Define by recursion

$$
\tag{4}
\beta_0=h,\qquad
\beta_{n+1}=\rho(D_{\beta_n}),\qquad
\vec D=\langle D_{\beta_n}:n<\omega\rangle.
$$

Each $\beta_n$ is below $L$, so the recursion is defined at every step. The sequence $\vec D$ belongs both to $V_{h+\omega}$ and to $V_L$. Indeed, each entry is a subset of $\mathcal P(h)$, so the graph of the sequence has rank at most $h+4$. We will use $\vec D$ together with $h$ as parameters.

For an elementary $t:V_a\to V_a$ write $\operatorname{Fix}_a(t)=\{\xi<a:t(\xi)=\xi\}$.

**Lemma 9.** For every nontrivial elementary $t:V_h\to V_h$ there is an $n<\omega$ with

$$
\operatorname{Fix}_h(t)\notin D_{\beta_n}.
$$

*Proof.* Let $Z$ be the set of all nontrivial elementary $t:V_h\to V_h$ satisfying $\operatorname{Fix}_h(t)\in D_{\beta_n}$ for every $n<\omega$.

The set $Z$ belongs to $V_L$ and is definable there from $h$ and $\vec D$. Every possible graph $t$ is a subset of $V_h$, since $V_h$ is closed under ordered pairs. Also, satisfaction for the set structure $(V_h,\in)$ is computed correctly in $V_L$. For example, code a finite assignment as a finite function into $V_h$. Such assignments, codes of formulas, and their ordered pairs are in $V_h$. The satisfaction relation is a subset of $V_h$, and the usual recursion clauses are absolute because all formula codes, assignments and possible values of quantified variables are present. Thus the definition of $Z$ uses only satisfaction for a set structure inside $V_L$.

For $t\in Z$, let $p=e(t)$. Then

$$
p:V_L\longrightarrow V_L
\quad\text{is elementary},\qquad
p\upharpoonright V_h=t.
$$

Indeed, $t\in V_{h+1}$ and $e(V_h)=V_L$. For each formula $\varphi$ with $m$ free variables, write $\varphi^{V_h}$ for its relativization to $V_h$. The domain of $e$ satisfies the following assertion with parameters $t,V_h$.

$$
\forall \vec x,\vec y\in V_h^m\quad
\left(
  \bigwedge_{i<m}\langle x_i,y_i\rangle\in t
  \quad\Longrightarrow\quad
  \bigl(\varphi^{V_h}(\vec x)\leftrightarrow\varphi^{V_h}(\vec y)\bigr)
\right).
$$

The tuple quantifiers abbreviate $2m$ individual quantifiers over $V_h$. Elementarity of $e$ gives the corresponding assertion for $p$ on $V_L$. This works uniformly by induction on formula codes. For $x\in V_h$, pointwise fixation of $V_h$ by $e$ gives $p(x)=e(t)(e(x))=e(t(x))=t(x)$.

We also have

$$
e(\operatorname{Fix}_h(t))=\operatorname{Fix}_L(p).
$$

By the definition of $D_{\beta_n}$, membership of $t$ in $Z$ therefore means that $p$ fixes every $\beta_n$. In particular $p(h)=h$. For each $n$, the next fixed ordinal $\beta_{n+1}$ is $\rho(D_{\beta_n})$. Lemma 8 implies that $p$ fixes $D_{\beta_n}$. It follows that $p(\vec D)=\vec D$, because the domain $\omega$ of the sequence is fixed pointwise. By the definability just proved, $p(Z)=Z$.

Every nontrivial elementary self-embedding of $V_h$ moves an ordinal. Otherwise the induction on levels in Lemma 3 would show that it fixes every member of $V_h$. If $Z$ is nonempty, let

$$
\kappa=\min\{\operatorname{crit}(t):t\in Z\}
$$

and take $t\in Z$ attaining this minimum. The ordinal $\kappa$ is definable in $V_L$ from $Z$ and $h$. Hence $p=e(t)$ fixes $\kappa$. But $p(\kappa)=t(\kappa)>\kappa$. This contradiction proves $Z=\varnothing$. $\square$

## 6. A parameter that cannot be fixed

**Lemma 10.** Suppose $q:V_{h+\omega}\to V_{h+\omega}$ is elementary, $q(h)=h$, and $D$ is an ultrafilter on $h$ with $q(D)=D$. Then

$$
\{\xi<h:q(\xi)=\xi\}\in D.
$$

*Proof.* Use transfinite recursion in the ambient universe to form $A\subseteq h$ by the rule

$$
\tag{5}
\xi\in A\quad\Longleftrightarrow\quad
\xi\notin q(A\cap\xi).
$$

The right-hand side depends only on earlier decisions. Whenever $\xi<q(\xi)$, the equality $q(A\cap\xi)=q(A)\cap q(\xi)$ makes (5) equivalent to $\xi\in A\ \Longleftrightarrow\ \xi\notin q(A)$. If the set of moved ordinals below $h$ belonged to $D$, then exactly one of $A$ and $q(A)$ would belong to $D$. This contradicts $A\in D\ \Longleftrightarrow\ q(A)\in D$, since $q(D)=D$. The fixed ordinals therefore form a member of $D$. $\square$

*Proof of Theorem 1.* Put $W=V_{h+\omega}$ and $b=\langle h,\vec D\rangle\in W$. Suppose some $\delta\le h$ is proto-Berkeley. We use a parameter-coding argument of the kind in [Bagaria, Koellner and Woodin, Lemma 3.2, p. 12](https://par.nsf.gov/servlets/purl/10149501#page=12). In this case one extra set suffices. Let

$$
B=W\setminus\{b\},
\qquad
N=W\cup\{B\}.
$$

The set $N$ is transitive and contains $\delta$ as an element. The rank of $B$ is $h+\omega$, since removing a single element leaves members of arbitrarily high rank below $h+\omega$. Thus $B\notin W$. In $N$, the set $B$ is the unique object belonging to no member of $N$. Indeed, every $x\in W$ belongs to its singleton in $W$. Therefore $B$ is definable without parameters in $N$, the domain $W$ is definable by $x\ne B$, and $b$ is the unique member of that domain omitted by $B$.

Take an elementary $j:N\to N$ with $\operatorname{crit}(j)<\delta$. By relativization to the definable domain $W$, the restriction $q=j\upharpoonright W$ is elementary from $W$ to itself. Its critical point is below $h$. Since $j(b)=b$, we have $q(h)=h$ and $q(\vec D)=\vec D$. The latter implies $q(D_{\beta_n})=D_{\beta_n}$ for each $n$, because $q(n)=n$.

Now $q(V_h)=V_h$, so $t=q\upharpoonright V_h$ is a nontrivial elementary self-embedding of $V_h$. Lemma 10 gives $\operatorname{Fix}_h(t)\in D_{\beta_n}$ for every $n$. This contradicts Lemma 9 and completes the proof. $\square$

## Appendix. Lowering the domain of the first embedding

Theorem 1 also holds under the weaker assumption that

$$
e:V_{h+1}\longrightarrow V_{L+1}
\quad\text{is elementary with }\operatorname{crit}(e)=h.
$$

Here $e(h)=L$ automatically, since $h$ and $L$ are the largest ordinals of their respective structures. Both are limit ordinals above $\omega$ as in Lemma 3. The following checks account for every use of $e$.

1. For $c=h,L$, the hierarchy up to any $\gamma<c$ is computed correctly in $V_{c+1}$. The recursion sequence through $\gamma$ has rank below $c$, since $c$ is a limit, and every required power set at those levels is available. Thus $e$ fixes $V_h$ pointwise by the same induction. Statement (1) remains absolute since each individual candidate graph is in $V_{c+1}$. The cofinal-function argument and its transfer still give (1) for both heights.
2. We have $e(V_h)=V_L$. In $V_{c+1}$, the set $V_c$ is the unique element $z$ satisfying $\forall x\,(x\in z\leftrightarrow\exists y\,x\in y)$. Every $x\in V_c$ belongs to its singleton, and every element of any $y\in V_{c+1}$ is in $V_c$.
3. Every subset of $h$, every graph of a function $h\to h$, and every graph of a function $V_h\to V_h$ belongs to $V_{h+1}$. Thus all evaluations used to obtain $D_\beta$, the comparison of functions, and $p=e(t)$ are legitimate. For each formula, the statement that $t$ preserves it on $V_h$ can still be written by relativizing quantifiers to $V_h$ and using the graph $t$. This proves elementarity of $p$ on $V_L$ as in Lemma 9.

The definition of $\rho$ and the argument involving $Z$ take place in $V_L$ or in the ambient universe. Neither $\rho$ nor $\vec D$ needs to belong to the domain of $e$. The second embedding $q$ in Section 6 still has domain $V_{h+\omega}$, supplied by the proto-Berkeley hypothesis.
