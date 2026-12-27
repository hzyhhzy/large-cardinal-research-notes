# Exact reading from Prikry prefixes without a choice of deciding trees

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

Use [迭代 03](../iterations/03-prikry-presentation.md) and [极限模型 18](../limit-models/18-projected-generics.md). In $G=P[k]$ the measure $U$ on $Z\subseteq X_*$ has the seed $i_*=k|V_{\lambda_*}^P$. Let $\vec y$ be generic for the tree version of the forcing (arbitrary finite stems) or the single-tail version of iterate 03 (pairwise legal stems). In the tree version assume $y_j\prec y_i$ for $j<i$ when using the diagonal-intersection step. Write

$$
          \theta_i=\operatorname{crit}(y_i),\qquad
          R_n(\vec y)=\bigcap_{i\ge n}\operatorname{ran} y_i^+
                            \subseteq X_* .
$$

All functions on codes and ranks can be written in the flat coding of the earlier notes.

**Theorem.** For any $\vec z\in G[\vec y]$ with $z_j\in X_*$ there is a partial $F:Z^{<\omega}\times\omega\rightharpoonup X_*$ in $G$ such that, for all sufficiently large $n$ simultaneously for every $j<\omega$,

$$
        F(\vec y\restriction n,j)\text{ is defined}
                  \iff z_j\in R_n(\vec y),
        \qquad F(\vec y\restriction n,j)=z_j\text{ when defined}.
        \tag{1}
$$

When $z_j$ are ordinals below $\lambda$, the right hand side is exactly $z_j<\theta_n$. The assertion includes the case where $z_j$ and the input needed to produce it depend on arbitrarily late coordinates of the generic.

## 1. Labels

Fix a name $\tau$ with the actual value $\vec z$. For each $j$ and $b\in X_*$ initially label a stem $s$ by $b$ at coordinate $j$ if some condition with exactly that stem forces $\tau(j)=\check b$ (use the formula asserting the indicated value). Same-stem compatibility ensures uniqueness. Close the labeling under the rule

$$
       \{x:s^\frown x\text{ has label }b\text{ at }j\}\in U
             \quad\Longrightarrow\quad s\text{ has label }b\text{ at }j .
$$

Use the least such closure by transfinite iteration on a set. The legal successors form a measure-one set. If a stem has an initial label then measure-one many successors carry that label initially, by the condition witnessing it. At a later stage a label is added only for measure-one many agreeing successors. This proves uniqueness at every stage by induction and finite intersections. The final partial table $F(s,j)$ is in $G$. The equivalence between a label at $s$ and the measure-one successor test holds for each $s,j,b$ at closure. Nothing here asserts a pure condition making a decision at every labeled stem.

## 2. Reading backwards

For each $s$ consider the set of legal successors $x$ for which simultaneously

$$
   \forall j<\omega\ \forall b\in\operatorname{ran}x^+
     \quad\big(F(s,j)=b\ \longleftrightarrow\ F(s^\frown x,j)=b\big).
     \tag{2}
$$

An equation with an undefined side is false. This is a $U$-large set. In the image under $k$ at $i_*$ the tested values are precisely $k(b)$ for $b\in X_*$, because $i_*^+=k|X_*$. For each such $b$ the test is exactly the closure equivalence above. The entire table is coded by a subset of $X_*$ and so belongs to $P$, as do these successor sets.

Apply the diagonal intersection of iterate 03 §2 to these sets and use eventual membership in every measure-one set. We obtain (2) along the actual branch for every sufficiently large $n$ with $s=\vec y|n$ and $x=y_n$. If $z_j\in R_n(\vec y)$ then the equivalence with $b=z_j$ persists at every later step. A condition in the generic forces the actual value, by the truth lemma, and every sufficiently long actual stem therefore has the initial label $z_j$. The equivalences propagate the correct label back to $n$.

For the forward implication, strengthen each successor set to require also

$$
      \forall j<\omega\quad
       F(s,j)\text{ defined }\Longrightarrow F(s,j)\in\operatorname{ran}x^+ .
$$

This is large by the same seed test. Now a label on a sufficiently late actual stem persists and belongs to every subsequent range. The same eventual initial labeling identifies it with the true value. This proves (1). For ordinals, $\operatorname{ran}y_i^+\cap\lambda=\theta_i$ because $y_i$ fixes everything below $\theta_i$ and sends $\theta_i$ to $\lambda$. The $\theta_i$ increase.

In the tree version eventual membership follows by pruning every successor set above the stem to the measure-one set. In the single-tail version shrink the tail. In either case no simultaneous choice of deciding conditions for different stems is used.

## 3. A matching converse for arbitrary ground functions

If $E:Z^{<\omega}\times\omega\rightharpoonup X_*$ is any fixed ground function, then for all large $n$, for every $j$, every defined $E(\vec y|n,j)$ belongs to $R_n(\vec y)$. Indeed take successor sets requiring all defined outputs on *all prefixes* of the stem to be in $\operatorname{ran}x^+$. They are large by the same test. The diagonal intersection proves the assertion. This also shows why mere definability from the generic, without control of prefix length, does not immediately imply membership in the ranges.

## 4. The original branch and exact agreement

For the original sequence $\vec x$,

$$
                         R_n(\vec x)=I_n[X].
$$

Inclusion from right to left follows by $I_i=v_i\circ I_{i+1}$. For the converse take $z\in R_n(\vec x)$, and choose $r\ge n$ with $z\in I_r[X]$. The finite-intersection identity of [30](30-ordinal-support.md), valid on $H_*$ by [迭代 23 §1](../iterations/23-iterated-root-support.md), gives $z=g_{[n,r)}(b)$ for some $b\in X_*$. Each of the finitely many $x_j$ for $n\le j<r$ belongs to $I_r[X]$. Hence $b$, the unique iterated preimage of $z$ under their low-code actions, belongs to $I_r[X]$ by elementarity. Thus $z\in I_n[X]$. In particular, (1) reads **every** countable list of ground codes in $M$ at its precise stage of membership, after a finite initial error.
