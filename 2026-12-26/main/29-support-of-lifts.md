# Support constraints for maps of the original universe

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use [25](25-mixed-ultrapowers.md) to [28](28-finite-support.md), and write $D_A=L(X,S_A)$ for the intermediate models over the **full** base. A witness on $H=L_\Theta(X)$ in one of these models acts on $M$ by its proper extension. For each $A\subseteq\omega$ let $C_A$ be the set of low codes of such witnesses in $D_A$, with $C=C_\omega$. In particular $C_\emptyset=\emptyset$. All these sets and the indexed family are in $M$ by coding into $\mathcal P(X)$ in $N$.

## 1. A general restriction principle

Let $u$ be a witness in $N$ with low code $a$. Let $\widehat u:N\to T$ be the mixed ultrapower in 25. If $u\in D_A$, then

$$
                   \widehat u(D_A)\subsetneq D_A ,
$$

where the left side denotes the class defined in $T$ from $X,\widehat u(S_A)$. It is the target of an elementary ultrapower computed **inside** $D_A$.

Indeed every function in $N$ from $X$ into $D_A$ already belongs to $D_A$. The proof is as in 25 §3. A sequence $S_A$ can be a fixed parameter, its components are indexed by integers and all their graph entries belong to $P\subseteq M$. Hence all $D_A$-elements have definitions using the parameter, an ordinal and an element of $X$. Least ordinal indices form a function in $M$ by 22 and the binary auxiliary parameter relation is in $M$ too. Thus the internal ultrapower has the same collapse by taking all functions with values in $D_A$. It is internal since the derived measure is in $D_A$. Strictness follows by Suzuki as before.

In particular $u(C_A)\subsetneq C_A$ whenever $a\in C_A$, with $a$ missing from the left side by 25 §2. This holds even when $A$ is infinite and coinfinite.

## 2. No copying an omitted coordinate

Assume $u\in D_A$ and $u(X_*)=X_*$. If $u(x_i)=x_j$ for distinct indices $i,j$, then $j\in A$.

Apply §1 to $D_{A\cup\{i\}}$. Its target contains $\widehat u(v_i)$. This is a lift on $H_*$ with low code $x_j$ and therefore equals $v_j$ by the uniqueness in 26. Thus $j\in A\cup\{i\}$, as required.

In particular, if $u$ sends the root sequence onto a subsequence after finitely many initial exceptions, $A$ is cofinite. Here is the precise condition. Suppose $u(X_*)=X_*$, $u(k|\Theta)=k|\Theta$, and for some $b<\omega$ and strictly increasing $f:[b,\omega)\to\omega$ one has

$$
                             u(x_i)=x_{f(i)}\qquad (i\ge b).
$$

The equality for the $k$ parameter follows already by applying the square operation at a single such index. Since $M=G[\vec x]$ and $u$ is elementary on $M$ preserving the parameters defining $G$, we have $M=G[u(\vec x)]$. The finitely many exceptional entries are in $X_*\subseteq G$. Therefore $M=G[\vec x_{\operatorname{ran}f}]$. By [迭代 04 §2](../iterations/04-intermediate-models.md), the range of $f$ is cofinite.

Furthermore $u(\kappa_i)=\kappa_{f(i)}$ for these $i$, and the critical orbit of $u$ is cofinal in $\lambda$. Every sufficiently large $\kappa_i$ is therefore moved, so $f(i)>i$ eventually. This proves the cofinite conclusion. In particular no $D_A$ with $A$ coinfinite can generate an original-base lift of this special form.

## 3. What remains open

The argument above does not say that every witness preserves $X_*$ or takes the distinguished generic sequence to a subsequence modulo finite terms. Even for a witness preserving the ground and its measure the latter would need a theorem on all generics, whereas the calculation in iterate 04 deals with given subsequences. Arbitrary lifts in $D_A$ for coinfinite $A$ have not been ruled out here.
