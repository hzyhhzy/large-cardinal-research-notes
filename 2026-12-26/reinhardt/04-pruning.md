# 4. Iterated pruning and its exact failure at a critical point

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

**Status.** Necessary consequence of ZFR. The proof locates the unresolved case at a regular critical point. No contradiction at that point is claimed.

## A fork and an ordered test set

Work with $A=j$, $q=j\cdot j$, $\lambda=\kappa_\omega$. Suppose $d,e$ are sufficiently high elementary maps agreeing on ordinals below $\lambda$, fixing $\lambda$, and

$$
  h\le d(h)=k<e(h)=L .
$$

Take $h,k,L$ to be limit heights well above $\lambda$, closed under the width recursion of [the product-rank note](../../2026-12-25/main/93-product-rank.zh-CN.md), with $L$ sufficiently closed for all the tests over $k$ below. Such forks follow from [note 3](03-one-step-obstruction.md). Choose a witness whose ordinal action below $\mu$ differs from $j$, interchange the maps if necessary, and replace the disagreement argument and its images by their values under the same purely definable strictly increasing enumeration of suitable closed heights. The candidate height can be chosen above the rank needed to compute this enumeration for all arguments below $\mu$, since the low graph has arbitrarily high extensions.

The width recursion is $P_i=\prod_{b<i}\theta_b$, $\theta_i=\Theta(P_i)$. For each ultrafilter $D$ on $h$ with well-ordered quotient $P_h/D$, set $R_h(D)=\operatorname{otp}(P_h/D)$. The facts from the product-rank note are as follows.

* If $u$ is a sufficiently high elementary self-map fixing $h$, and $u(D)\ne D$, then $u(R_h(D))>R_h(D)$.
* If $u(D)=D$, the fixed ordinals of $u$ below $h$ form a member of $D$. Indeed, recursively let $i\in Y$ mean $i\notin u(Y\cap i)$. Then $Y$ and $u(Y)$ disagree wherever $i$ is moved. Their agreement belongs to $D$.
* Every ultrafilter derived from an elementary map at a seed below the image of $h$ has a well-ordered quotient by evaluation at that seed.

To keep all formulas needed later inside low ranks use the ordered set $\mathcal C_h$ of nonempty equivalence classes of such ultrafilters, under equality of $R_h$, ordered by $R_h$. Computing these classes and their order requires comparisons of well-orders, not the ordinals representing their order types. All maps, comparisons, and classes fit inside $V_{h+\omega}$. The same holds with $h$ replaced by $k$. Each class is definable in $V$ using its rank and $h$.

Let $Z_h$ consist of elementary self-maps of $V_h$ fixing $\lambda$ with critical point below $\lambda$. For $t\in Z_h$ say that $t$ passes $C\in\mathcal C_h$ if

$$
   \operatorname{Fix}_h(t)\in D\qquad(D\in C).
$$

A sequence is passed if each of its entries is passed.

Every sequence $b\in\mathcal C_h^\omega$ ordinal-definable in the pure membership universe can be passed. Take a sufficiently late self-application shift $j_m$ fixing $h,\lambda$ and the finite list of defining ordinal parameters. This uses eventual stability as in [Schlutzenberg, Lemma 3.4](https://arxiv.org/pdf/2002.01215). It fixes every $b(i)$. Thus for every $D\in b(i)$ its image is in the same rank class, so $j_m(D)=D$ by strict movement of the rank. Restricting $j_m$ to $V_h$ gives the required witness. This is a statement about ordinal-definable sequences. The same reasoning does not cover arbitrary sequences.

## The actual branch

Set $b=(C_i)_{i<\omega}$ by the deterministic recursion

$$
 \beta_0=k,\qquad
 D_i=\{Y\subseteq h:\beta_i\in e(Y)\},\qquad
 C_i=[D_i]_{\mathcal C_h},\qquad
 \beta_{i+1}=R_k(d(D_i)).
$$

All $\beta_i<L$, by the choice of the high closed heights. If $t$ passes $b\restriction(n+1)$, then $r=e(t)$ fixes $k$, and fixes all $d(C_i)$ for $i<n$. Indeed $e(\operatorname{Fix}_h(t))=\operatorname{Fix}_L(r)$ contains $\beta_0,\ldots,\beta_n$. Therefore $r$ fixes the ranks of the classes $d(C_i)$ for $i<n$, which suffices to fix the classes as objects. We do not infer fixation of the last class $d(C_n)$.

Here is a useful consequence. Let $m(s)$ be a function of the finite test sequence $s$, with values at most $\lambda$, computed uniformly over $V_{h+\omega}$ using $\lambda,h$, the sequence $s$, and an optional ordinal parameter $\xi<\lambda$. Take $s=b\restriction n$. If $t$ passes $b\restriction(n+1)$, has critical point $c$, and $\xi<c$ when used, then

$$
 m(s)\ne c .
$$

Otherwise $r$ in $V_L$ fixes $d(\xi)=e(\xi)$, $d(s)$, $\lambda,k$, and the corresponding structure $V_{k+\omega}$. It fixes the computed value $d(m(s))=d(c)=e(c)=\operatorname{crit}(r)$, a contradiction.

## Iterated pruning

Let $T_0=\mathcal C_h^\omega$. Given $T_\xi$, let $m_\xi(s)$ be the least critical point of a single $t\in Z_h$ passing some branch of $T_\xi$ extending $s$, using $\lambda$ if there is no witness. Let

$$
 T_{\xi+1}=\{z\in T_\xi:\forall n<\omega,\
 m_\xi(z\restriction n)<m_\xi(z\restriction(n+1))\}.
$$

At limits intersect. All computations through stage $\lambda$ take place in $V_{h+\omega}$, uniformly from $h,\lambda$ and the stage when needed, since all predicates about embeddings, sequences, and stages only require bounded finite rank above $h$. At each stage $T_\xi$ is closed in the topology of finite initial segments.

If $s$ has an extension in $T_\xi$, then $m_\xi(s)<\lambda$. In fact taking successively the least next rank class that admits a full extension gives a branch by closedness. This branch is ordinal-definable from $h,\lambda,\xi$ and the finitely many ranks naming $s$. The simultaneous test observation therefore applies. No choice for the whole tree is needed.

For each $s$ one has $m_\xi(s)\ge\xi$ for $\xi\le\lambda$. Monotonicity in the stage gives the limit step. At a successor, any witnessing branch includes the next stage of the prefix and the witnessing critical point is at least the previous value there, strictly above the previous value at $s$. Consequently $T_\lambda$ is empty.

Let $\xi+1$ be the first stage at which the actual branch $b$ is removed. Take a failed comparison at $s=b\restriction n$, $s'=b\restriction(n+1)$. Since $m_\xi$ is nondecreasing under extension, there is equality

$$
     m_\xi(s)=m_\xi(s')=c<\lambda .
$$

A witness for $s'$ passes the actual first $n+1$ tests. The previous consequence rules out $\xi<c$, while the stage bound gives $\xi\le c$. Thus

$$
 \boxed{\quad \xi=c=\operatorname{crit}(t)
          =m_c(b\restriction n)=m_c(b\restriction(n+1)).\quad}
$$

This entails that the first failure index is an uncountable regular cardinal, since a nontrivial elementary self-embedding of a rank well above its critical point cannot have a singular critical point. In the singular case a cofinal sequence of smaller length and its image give an immediate contradiction.

The missing step is essential. At equality the map $r=e(t)$ fixes the old test prefix but moves $d(\xi)$. It is therefore invalid to claim that it fixes $d(m_\xi(s))$ by the same computation. The subsequent test is not among the fixed parameters either.
