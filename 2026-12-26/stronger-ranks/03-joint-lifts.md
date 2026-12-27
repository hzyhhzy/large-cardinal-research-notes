# 03. Simultaneous preservation of lower embeddings

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

*Candidate over ZF. Its implications and some prohibited variants are proved here. Neither consistency nor a relative consistency upper bound is established.*

## A three-line rule

Take a closed height $\Theta$ as in [01](01-common-support.md). For $A\subseteq V_\Theta$, write $E_A$ for the elementary selfmaps of $(V_\Theta,\in,A)$. For selfmaps $k,j$, write $k\cdot j=\bigcup_{\alpha<\Theta}k(j\restriction V_\alpha)$.

The proposed assertion $J(\Theta)$ is

$$
\begin{aligned}
 &\forall A\subseteq V_\Theta\quad \exists\lambda<\Theta\quad \exists\mathcal J\subseteq E_A,\\
 &\forall B\subseteq V_\lambda\quad\exists\kappa<\lambda\quad
 \forall\xi<\lambda\quad\exists j\in\mathcal J\quad
  \operatorname{crit}(j)=\kappa,\quad j(\kappa)>\xi,\quad j(\lambda)=\lambda,\quad j(B)=B,\\
 &\forall\gamma<\Theta\quad\exists k\in E_A\quad
  \operatorname{crit}(k)=\lambda,\quad k(\lambda)>\gamma,\quad
  k\cdot j=j\quad(j\in\mathcal J).
\end{aligned}
$$

The first two lines are understood with $\lambda$ infinite and $\mathcal J$ consisting only of maps fixing $\lambda$ with critical point below $\lambda$. This costs nothing by discarding irrelevant members. The third line is a simultaneous requirement on the **same** $k$ for the whole family. It does not put the family into the language as a sort quantified over by the embeddings.

The last line means $k(j\restriction V_\alpha)=j\restriction V_{k(\alpha)}$ for each $\alpha<\Theta$. In particular $k\circ j=j\circ k$. A map preserving bounded pieces of finitely many graph predicates in this manner is elementary in their joint expansion. Indeed for any finite list of formulas take arbitrarily high reflecting ranks for that expansion. They contain a closed unbounded set by bounding the least ranks of existential witnesses on each $V_\xi$ and taking closure points. Closure of $\Theta$ suffices. Intersect with the fixed ranks of the map by alternating upward and taking an $\omega$-supremum. On each of the resulting ranks the predicates are preserved as sets and the map is elementary by relativization. This also works for a fixed set-indexed family coded by one graph relation, when its index set and the indexed relation are preserved.

## What the simultaneous requirement actually does

Let $J_\ell=j\restriction V_\lambda$ for $j\in\mathcal J$. For every high witness $k$,

$$
 k(J_\ell)=j\restriction V_{k(\lambda)}. \tag{1}
$$

Two members of $\mathcal J$ that agree below $\lambda$ agree everywhere. This uses the arbitrarily large values of $k(\lambda)$.

More importantly, **every already given sequence of fewer than $\lambda$ lower maps can be treated as additional predicates by a fresh lower response**, while keeping all the original high witnesses. Precisely, given $(j_i:i<\tau)$ from $\mathcal J$, $\tau<\lambda$, and any $B\subseteq V_\lambda$, the second line can be witnessed with $\kappa>\tau$ and the additional requirements

$$
 j\cdot j_i=j_i\quad(i<\tau).
$$

Code $B,\tau$ and the indexed family of low graphs $j_i\restriction V_\lambda$ as a single subset of $V_\lambda$, using tagged finite tuples. The cofinal jumps of maps fixing the marker $\tau$ force $\kappa>\tau$. Hence $j$ fixes each low graph as an object. Its restriction $t$ to $V_\lambda$ therefore preserves every such graph as a predicate. Applying $k$ to these bounded identities and using (1) shows that $j$ preserves the graph of $j_i$ up to $k(\lambda)$. This proves the equation since the cuts are cofinal. The subfamily preserving the given predicates still has all the responses for every $B$, and the original high maps preserve this subfamily member by member. No selection of a sequence of future witnesses has been made.

This feedback is the reason for quantifying over a shared family. Having a different high map for each individually specified $j$ does not give (1) simultaneously for $j$ and $j_i$.

## Transitive-model lower bounds

The high witnesses give $\mathrm{TR}(\Theta)$ outright. For fixed $A,\lambda$, the height $\lambda$ is closed by the critical-point argument in 01. Also

$$
 (V_\lambda,\in,A\cap V_\lambda)\prec(V_\Theta,\in,A).
$$

For parameters in $V_\lambda$ and an existential witness in $V_\Theta$, choose $k$ with $k(\lambda)$ above its rank. The assertion that there is a witness belonging to $V_{k(\lambda)}$ pulls back to $V_\lambda$. The same argument works with any already given family of fewer than $\lambda$ of the lower maps as additional predicates.

Inside $V_\Theta$, the family $T=\{j\restriction V_\lambda:j\in\mathcal J\}$ witnesses $P(\lambda)$ from [02](02-cofinal-extensions.md). Indeed $T$ is a set of rank at most $\lambda+1$ up to the usual fixed coding allowance. For any $\gamma\in(\lambda,\Theta)$, restrict $k$ to $V_\gamma$ and apply (1). Therefore $V_\Theta$ regards $\lambda$ as simultaneously extendible, totally Reinhardt and rank Berkeley. It sees stationarily many rank Berkeley cardinals below $\lambda$ for each prescribed low parameter in the sense of 02.

The possible $\lambda$'s meet every club of $\Theta$ in the ambient universe. Include the club as part of $A$, then use elementarity and closure. It follows that

$$
 V_\Theta\models\mathrm{ZF}+\text{“there are unboundedly many }\lambda\text{ satisfying } P(\lambda)\text{”}.
$$

Every chosen $V_\lambda$ satisfies that same sentence by elementarity. The global quantifier over rank heights in these model conclusions ranges over the indicated model. We have not proved that each such $\lambda$ is rank Berkeley in the ambient universe.

## Three boundaries where plausible strengthenings fail

1. **Do not reverse the preservation.** If a high $k$ and a lower $j$ also satisfy that $j\cdot k$ commutes with $j$, then

$$
   j\circ k=(j\cdot k)\circ j=j\circ(j\cdot k).
$$

   Cancellation gives $j\cdot k=k$. Since $j(\lambda)=\lambda$, the map $j$ fixes the entire graph $k\restriction V_{\lambda+1}$. The [countable obstruction](../../2026-12-25/main/63-countable-test.zh-CN.md) for this graph is definable from it and $\lambda$, hence fixed by $j$. This contradicts $\operatorname{crit}(j)<\lambda$. Thus high witnesses cannot be closed under application by lower responses.
2. **Do not allow quantification over the family with all its indices fixed.** In such a language the supremum of the lower critical points is definable. It is $\lambda$ by the cofinal jumps and markers in the second line. The high map must move $\lambda$.
3. **Do not replace the high witnesses by all outer maps.** In $V_\Theta$ there is an extendible above $\lambda$. The argument of 02 prevents any nonidentity lower map from having its fixed set in all cofinally occurring measures at $\lambda$.

A related false shortcut would identify a high response by minimizing a rank among measures obtained with an extendible target. Extendibility is a $\Pi_3$ condition, so adding an existential target involves a further quantifier level. Ordinary $\Sigma_3$-correctness cannot be used for that minimization. See the complexity computation in [Bagaria and Goldberg, page 5](https://diposit.ub.edu/server/api/core/bitstreams/fcb2e906-a8f4-473d-af5f-aa2834058744/content#page=5).
