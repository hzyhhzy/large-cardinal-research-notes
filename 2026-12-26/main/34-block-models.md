# Intermediate models from nonlinear Prikry blocks

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Let $\mathcal B=(B_n:n<\omega)$ be nonempty finite odd subsets of $\omega$ with $\max B_n<\min B_{n+1}$. Use the middle-nested term of [31](31-many-factors.md) in the first limit:

$$
 y_n=f_{B_n}(\vec x),\qquad
 \theta_n=\theta_{B_n}=\operatorname{crit}(y_n),\qquad
 M_{\mathcal B}=G[\vec y],\qquad
 b_{\mathcal B}=\bigcup_n B_n,\quad
 a_{\mathcal B}=\{i:\{i\}\in\mathcal B\}.
$$

We identify a block sequence with its ordered family when convenient. For an ordinary subset $A\subseteq\omega$ use $M_A=G[\vec x_A]$, allowing $G$ itself when $A$ is finite. All block schedules belong to $G$ since $V_\lambda\subseteq P$.

**Theorem.** These are forcing intermediate models. We have

$$
 \begin{aligned}
     M_{\mathcal B}\subseteq M_A &\iff b_{\mathcal B}\subseteq^* A,\\
     M_A\subseteq M_{\mathcal B} &\iff A\subseteq^* a_{\mathcal B},\\
     M_{\mathcal B}=M_{\mathcal C} &\iff
                         \mathcal B\triangle\mathcal C\text{ is finite}.
 \end{aligned}
 \tag{1}
$$

The last symmetric difference concerns the families of finite sets, not their unions. In particular, if $\mathcal B$ partitions $\omega$ into consecutive triples, $G\subsetneq M_\mathcal B\subsetneq M$, while no infinite subsequence of the original critical points lies in $M_\mathcal B$.

## 1. Block genericity

Use $R_m^*=\operatorname{ran}\widehat I_m$ as in [极限模型 18](../limit-models/18-projected-generics.md). It is an increasing family with union $G$. For $B\in U\cap R_m^*$ and every $i\ge m$ one has $x_i\in B$. This is the exact tail test of [迭代 03](../iterations/03-prikry-presentation.md). More generally, if $C\subseteq Z^d$ belongs to $R_m^*$, and $m\le i_1<\dots<i_d$, then

$$
             (x_{i_1},\ldots,x_{i_d})\in C
               \iff C\in U^{\otimes d}.
$$

Induct on $d$ by taking the first-coordinate set of large sections. It belongs to the same stage by elementarity. The actual section taken at $x_{i_1}$ lies in $R_{i_1+1}^*$, so induction applies.

The parameter-free term of 31 preserves the measure at the first limit as well, by applying $\widehat I_0$ to the original assertion. In particular $U$ is the image of the original seed measure. Each $y_n$ therefore meets the exact tail test at $m=\min B_n$. Each earlier $y_j$ is in $R_m^*$, and $y_j\prec y_n$ follows by applying the test to the large set of successors of $y_j$. All block sizes are permitted, without a uniform bound.

This proves genericity for the tree Prikry forcing over $G$ by the rank argument of ad 18 §1. For clarity, for each dense set mark the stems supporting a member of the dense set, then close under measure-one predecessors. All stems are marked since otherwise the unmarked extensions form a condition with no marked node. The sets of successors lowering positive ranks are uniformly defined. At each sufficiently late stage $n$ the relevant dense set, parameters and current initial segment are in $R_{\min B_n}^*$, so the block test ensures a rank decrease unless the rank is zero. At rank zero choose a witnessing tree from that same range by elementarity. Every subsequent successor set in this tree lies in the appropriate later range, so the actual sequence passes through the tree. This uses no global selection of witnesses. Thus [33](33-prefix-reading.md) applies.

## 2. A directed restriction from prefix reading

If the sequence of ordinals $\langle\theta_{B_i}:i<\omega\rangle$ belongs to $M_{\mathcal C}$ then for every sufficiently large $i$,

$$
       B_i\subseteq \bigcup\{C_j:\theta_{C_j}\le\theta_{B_i}\}.
       \tag{2}
$$

Indeed the output critical points of the $C_j$ increase to $\lambda$ by 31. Set $n$ to be the first index with $\theta_{C_n}>\theta_{B_i}$. Then $n\to\infty$. By [33](33-prefix-reading.md), with one fixed ground function $F$, for all sufficiently large $i$,

$$
          \theta_{B_i}=F\big(\langle f_{C_j}(\vec x):j<n\rangle,i\big).
$$

The graph of $F$ is coded by a subset of $X_*$, hence belongs to $P$ and is in the range of some $I_m$. All sufficiently late $J_h$ fix $F$ by stabilization. Suppose $b\in B_i$ were not in the union in (2). The two shifts $J_b,J_{b+1}$ act identically on the right: the corresponding increasing injections coincide away from $b$. On the left they differ, since they send the index set $B_i$ to two distinct odd sets, and 31 separates all their critical points. For $i$ sufficiently large this is a contradiction because $b\ge\min B_i\to\infty$.

A consequence stronger than the mere union inclusion is

$$
      \max B_i=\max C_j,\qquad \theta_{B_i}\ge\theta_{C_j}
      \quad\text{for some }j,\quad\text{for all sufficiently large }i .
      \tag{3}
$$

Indeed the block containing $\max B_i$ has maximum at least that large. A strictly larger maximum gives a strictly larger critical point by 31.

If the two models coincide, (3) applied both ways shows that their sets of maxima are equal modulo finitely many indices. At every sufficiently large common maximum the unique corresponding blocks must have equal output critical points, hence be identical by 31. Conversely finite disagreement changes only finitely many ground parameters and leaves the generated models unchanged.

For an infinite $A$, apply (2) with $\mathcal C$ the sequence of singleton blocks from $A$. This proves necessity of $b_\mathcal B\subseteq^* A$ for the first assertion of (1). In the opposite direction, take the singleton blocks as inputs on the left of (3). A singleton has critical point exactly $\kappa_b$, while a nonsingleton with the same maximum has strictly larger critical point. Thus $A\subseteq^* a_\mathcal B$ is necessary. In both cases it already suffices to assume membership of the relevant critical sequence. The converse inclusions in (1) follow by actually evaluating the block terms or selecting singleton outputs, allowing finitely many individual elements of $G$. The finite $A$ case follows also from the regularity of $\lambda$ in $G$ and the cofinality of the two infinite output sequences.

## 3. Application to possible self-embeddings

Suppose a witness $u$ on the original base preserves $X_*,k|\Theta$, so $G[u(\vec x)]=M$. Even if just the **critical points** of $u(x_n)$ agree with those of the blocks above, that alone proves $M_\mathcal B\subseteq M$, which gives no reverse inclusion. If the **codes** themselves agree after finitely many exceptions, then $M_\mathcal B=M$ and (1) forces eventual singleton blocks covering a cofinite set of indices. In particular [29](29-support-of-lifts.md) applies and $u$ cannot belong to $D_A$ for coinfinite $A$.

There is no assertion here that arbitrary generics of the same forcing admit a description by these middle-nested terms.
