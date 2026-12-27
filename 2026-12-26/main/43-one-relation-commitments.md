# 43. One-relation commitments and the obstruction to closing them

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Assume ZFR with the data of [36](../reinhardt/36-locally-checked-prefix-tree.md), [37](../reinhardt/37-pruning-and-simultaneous-reflection.md), [40](../reinhardt/40-transporting-the-hod-codes.md) and [41](../reinhardt/41-games-on-compositions.md) in the Reinhardt series. We get pruned trees with local equality for their predecessors. One relation at a time suffices, with one answer for all future input bounds.

## The two systems

Use $A$ for the distinguished embedding, $q=A\cdot A,\ s=A|V_\lambda,\ M=\mathrm{HOD}_{q,s}$, and $H=\mathrm{HOD}_{A}$. Put $a=A|\mu$, and let $U$ be the checked tree of 36. For each $t=(\xi,y)\in U$, write $r_t=\sup_n q^n(y+1)<\mu$. Write

$$
  \mathcal C=\mathcal P(\mu^2)\cap M,\qquad
  D(t,P)=B_t(P)|r_t \qquad(P\in\mathcal C).
$$

This restriction bounds both coordinates. Any sufficiently high witness at $t$ gives the same reading. If $v$ extends $t$, then $D(v,P)|r_t=D(t,P)$. On the actual branch $a$ the reading is $A(P)|r_t$.

Regard $\mu,\mathcal C,U$, the order and evaluation predicates, the prefix test on $U$, $r$, and the reading table $D$ as one set structure $\mathfrak S$. It is in $M$: all relation arguments belong to $M$, and the readings have a uniform ordinal definition relative to $q,s$ by 36. Write $\mathfrak S'=A(\mathfrak S)$ and $\mathfrak S''=A(\mathfrak S')$. These are also in $M$, by expanded-language transport to $q$ and the identity $A^2=q\circ A$. Enlarge the vocabulary by sorts for the shifted structures, including their mutual comparisons, using the whole sequence $A^i(\mathfrak S)$ for $i<\omega$. This sequence belongs to $M$ as well. A shift of the enlarged structure is the corresponding tail.

For an eligibility predicate $E\subseteq\mathcal C\times\mathcal C'$ in $M$, assume

$$
                         E(P,A(P))\qquad(P\in\mathcal C).             \tag{1}
$$

For example one may take agreement on a fixed finite list of formulas of the enlarged set structure, with $P$ as sole free parameter. In the target the formulas are interpreted in the shift. One may also take all first-order formulas of this fixed set structure at once, using external satisfaction.

## The greatest postfixed tree

A tree $Y\subseteq U$ passes if for each $t\in Y$ and $P\in\mathcal C$ there is a **single** $Q\in\mathcal C'$ such that

$$
 E(P,Q),\qquad
 \forall\gamma<\mu\ \exists v\in Y\
  [v\succeq t,\ \text{input}(v)\ge\gamma,\ D(v,P)=Q|r_v].           \tag{2}
$$

The answer $Q$ may depend on the node and the relation, but not on the requested bound. The witnesses $v$ need not be comparable to each other.

The union of all passing trees passes. Write $G_E$ for that union. The calculation in $M$ yields the actual $G_E$: iterate deletion downward on $U$, removing a node if (2) fails at it or a prefix, intersecting at limits and stopping at equality. The individual tests have bounded quantifiers over the displayed set data. The computation in $M$ is therefore the same in the universe up to and including the stopping stage. Every passing external tree survives that computation by induction. In particular the graph of $a$ survives by (1), although it is not in $M$. Also $G_E$ is pruned, since the empty relation can serve as a challenge.

At $t\in G_E$, each awarded $Q$ in (2) gives $D(t,P)=Q|r_t$, by the stability of the readings. Thus

$$
 \text{if }E(P,Q)\Rightarrow Q=A(P),\quad
                 B_t(P)|r_t=A(P)|r_t\quad(t\in G_E).              \tag{3}
$$

The point is to force this for selected $P$ without using the predicate $A$ in the definition of $E$.

## Two successive comparisons move the first smaller value

Let $X\supseteq Y\supseteq Z$ be pruned subtrees of $U$ in $M$ containing the true nodes. Suppose

$$
  B_t(X)|r_t=A(X)|r_t\quad(t\in Y),\qquad
  B_t(Y)|r_t=A(Y)|r_t\quad(t\in Z).                               \tag{4}
$$

Let $\delta_R$ be the first input with an output in $R$ strictly below the true output. It exists for each of the three trees by [03](../reinhardt/03-one-step-obstruction.md): otherwise the true action would be recovered in $M$ by taking minima. Then

$$
                          \delta_X<\delta_Z.                       \tag{5}
$$

Put $\delta=\delta_X,\ m=A(\delta)$. In $A(X)$ no output below $q$ occurs before $m$, and one occurs at $m$. If two choices occur in $Y$ at the same input, with upper output $y$, a witness through the upper node sends them to two choices at $y$ with upper output $q(y)$. They are visible below $r(y)$. By (4) they are in $A(X)$, so $y\ge m$.

Suppose some prefix in $Y$ disagrees with the true branch before $\delta$. Its first disagreement must be an upward one, at an input $\xi<\delta$, with output $y>A(\xi)$. We have $y\ge m$. Equality is impossible since then $B_t(m)=q(m)=A(m)$, forcing agreement through $m$ by prefix reconstruction. In fact $y>q(m)$: otherwise the two orbits from $y,m$ under $q$ have the same supremum, fixed by both $B_t$ and $A$, as in 36. Now $a$ is minimal in $X$ below $\xi$. Its transported graph agrees with $q$ below $y$, since $B_t|\mu$ and $a$ agree below $\xi$ and $B_t(B_t|\mu)=q|\mu$. Thus $B_t(X)$ has no output below $q$ at $m$. This contradicts (4) because $m<q(m)<y$. Consequently **$Y$ has no disagreement at any input below $\delta_X$**.

If $Z$ has an output $k<m$ at $\delta$, extend this node in $Z$ to input at least $m$. The associated witness carries the two choices at $\delta$ into $A(Y)$ at $k$, since both transported outputs are below the bound of the extension. But $A(Y)$ has no disagreement before $m$. This proves (5).

## What is obtained without a circular truth requirement

For any $E$ as in (1), form the strengthened test

$$
   E^+(P,Q)\quad\Longleftrightarrow\quad E(P,Q)\ \land\
   (P=G_E\ \longleftrightarrow\ Q=A(G_E)).
$$

It belongs to $M$ since $G_E\in M\subseteq H$ and $A(G_E)\in\mathrm{HOD}_q$. By (3) and (5) we obtain

$$
               \delta_{G_E}<\delta_{G_{(E^+)^+}}.
$$

Even one step must strictly shrink $G_E$, since if $G_{E^+}=G_E$ then (4) holds with three copies of the same tree. In fact at some node of $G_E$ there is **no** answer $A(G_E)$ to the challenge $G_E$ satisfying (2), regardless of the answers to other challenges. Otherwise (3)'s conclusion for this one challenge would follow everywhere.

If $E$ is defined by agreement on finitely many fixed formulas, then the formula saying that $P$ is the greatest passing tree is first order on the enlarged structure. Indeed the quantification over other candidate trees is over $\mathcal C$, and we already know that the actual greatest tree belongs to that sort. Thus the construction can continue by a uniform finite syntactic step. For agreement on all first-order formulas at once this last observation does not apply internally to the original structure. External satisfaction produces $E$ as a set and $G_E$ as a tree, but it has not shown that its own maximality test belongs to its vocabulary. The same obstruction applies after adding any one fixed list of truth predicates. It is the uniform closure at a sufficiently long limit that remains open.
