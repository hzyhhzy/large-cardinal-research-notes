# 04. A common image up to one power set

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

*Experimental strengthening over ZF. There is a sharp forbidden modification at the next parameter level. The displayed hypothesis itself has no consistency proof.*

## The rule

Put $W_\alpha=V_{\alpha+\omega\cdot2}$. Take an elementary embedding

$$
 p:W_\lambda\longrightarrow W_H,\qquad
 \operatorname{crit}(p)=\lambda,\quad p(\lambda)=H,
 \qquad U=\{X\subseteq\lambda:\lambda\in p(X)\}.
$$

Require that for every $\gamma<H$ there is an elementary $r:V_{H+\omega}\to V_{H+\omega}$ with

$$
 \operatorname{crit}(r)=\lambda,\quad r(\lambda)>\gamma,\quad r(H)=H,
 \qquad
 \boxed{\ r\circ p\restriction V_{\lambda+1}=p\restriction V_{\lambda+1},\qquad
 \{\xi<H:r(\xi)=\xi\}\in p(U).\ } \tag{I}
$$

In the boxed identity the restriction is on the input. Thus $r$ must fix every $p(X)$ for $X\subseteq V_\lambda$, all at once. Both $\lambda$ and $H$ are closed. The extra $\omega$-blocks leave room to quantify over the indicated graphs and their elementarity without using a satisfaction predicate for the ambient universe.

## A simultaneous lower consequence

The principle $J(\lambda)$ of [03](03-joint-lifts.md) follows, with the extra condition that **every lower and every upper witness used at $\lambda$ has its fixed-point set in the same $U$**.

First fix $A\subseteq V_\lambda$. In $W_H$, the maps $r$ give a common critical point below $H$, with cofinal first jumps, for maps of $V_{H+\omega}$ fixing $H,p(A)$ whose fixed-point sets are in $p(U)$. The point is existentially quantified. Pulling this statement back by $p$, and then restricting to $V_\lambda$, gives (S) from [01](01-common-support.md) for $A$. This works for every such $A$.

To prove the stronger conclusion, keep $A$ fixed. In $W_H$ consider the collection of maps $p(t)$ on $V_H$ for all nonidentity elementary $t:V_\lambda\to V_\lambda$ with $t^+A=A$ and $F_t\in U$. The collection is a set of low enough rank. Each $p(t)$ preserves $p(A)$ as a predicate by transfer, fixes $\lambda$, and has its fixed-point set in $p(U)$. For a prescribed $B\subseteq V_\lambda$, use (S) on the tagged pair $A,B$. This gives the required common critical point and cofinal jumps below $\lambda$, with $p(t)(B)=B$.

Every $r\restriction V_H$ serves as an upper witness. It preserves $p(A)$, has its fixed-point set in $p(U)$, and

$$
 (r\restriction V_H)\cdot p(t)=p(t)
$$

because the full graph $p(t)$ is fixed by $r$. Thus the two lines of the joint response at the upper height $H$ hold for the predicate $p(A)$, with the existential intermediate height witnessed by $\lambda$. The entire statement pulls back to $W_\lambda$. This proves the claim for every $A$.

In particular $V_\lambda$ is a transitive model of ZF with unboundedly many cardinals satisfying [02](02-cofinal-extensions.md). Even more, **stationarily many $\alpha<\lambda$ satisfy $J(\alpha)$**. The actual $J(\lambda)$ is computed correctly by $V_H$, since all the quantifiers in its definition are over sets of rank below $H$. For every club $C\subseteq\lambda$, use $\lambda\in p(C)$ and pull existence back by $p$. This is a transitive-model lower bound over the proposed axiom “there is a height satisfying $J$.”

## Some structural restrictions

Write $D_\beta=\{X\subseteq\lambda:\beta\in p(X)\}$, for $\beta<H$. Every witness satisfies

$$
 D_{r(\beta)}=D_\beta,\qquad
 r(X)=p(X)\cap V_{r(\lambda)}\quad(X\subseteq V_\lambda).
$$

The first equation follows by preserving the sets $p(X)$. The second follows by applying $r$ to $p(X)\cap V_\lambda=X$. Hence $U=D_\lambda$ is already the measure derived from each $r$ at $\lambda$, and its fiber $\{\beta<H:D_\beta=U\}$ is unbounded in $H$.

In fact this fiber belongs to $p(U)$. The measure $U$ is closed under intersections of $U$-large sets indexed by any member of $V_\lambda$, since $p$ fixes such an index set pointwise. By elementarity $p(U)$ has the corresponding closure below $H$. The actual family $(p(X):X\in U)$ is such a family, as $U\in V_H$; its intersection is exactly the fiber. Thus each $r$ fixes a $p(U)$-large set of seeds with the same induced measure. It has not been shown that $r$ fixes $p(U)$ as an object.

There is also an indiscernibility restriction. Take one witness $r$ and $\lambda_n=r^n(\lambda)$. The $\lambda_n$ are order indiscernibles for $V_H$ in the language with a predicate for **each** $p(X)$, $X\subseteq V_\lambda$, with any fixed finite list used in each formula. Indeed $r^m(r\restriction V_H)$ fixes $\lambda_i$ for $i<m$ and sends $\lambda_i$ to $\lambda_{i+1}$ for $i\ge m$. Each of these maps preserves all the named predicates by applying $r^m$ to the bounded-section identities. Finite compositions of these tail shifts carry the first $n$ terms to any increasing $n$-tuple of terms. This does not give a quantifier over the set of predicate names.

## Falsification checks

* Replacing $V_{\lambda+1}$ by all of $V_{\lambda+2}$ in the boxed identity is impossible. The countable test ultrafilters from [63](../../2026-12-25/main/63-countable-test.zh-CN.md) can be coded by one subset of $V_{\lambda+1}$, using tagged subsets of $V_\lambda$. For its code $x$, fixing $p(x)$ and $H$ by an $r$ pulls back to a nontrivial map of $V_{\lambda+\omega}$ fixing $\lambda,x$ with critical point below $\lambda$, contrary to that test.
* Requiring $r$ also to fix the range $p[V_{\lambda+1}]$ **as a set** is impossible. The transitive collapse of this well-founded extensional structure would be fixed, so $r$ would fix its top ordinal $\lambda$.
* A witness has no reason to preserve a countable sequence of arbitrary subsets of $V_{\lambda+1}$. Even though $r$ preserves every individual $p(X)$ at the allowed level, its image of the whole collection may have new members. The two levels cannot be silently interchanged.
* The bare predicate condition and the final single-measure condition have different functions. The proof above uses the latter to obtain common first jumps supported by one seed. Dropping it and applying tails may change the critical point at each jump.

These checks do not exclude a subtler contradiction at the stated level.
