# 40. Exact transport of sets of ordinal definitions and stationary pruning

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work under ZFR with [33](33-registering-positive-theories.md) and [36](36-locally-checked-prefix-tree.md). Put $A=j,\ q=A\cdot A,\ q'=q\cdot q$, and retain $\mu,s,\mathcal F,W,T,U$ from 36. Write $M=\mathrm{HOD}_{q,s}$ and $H=\mathrm{HOD}_A$. We use the actual high witnesses $B$ of 36. For each fixed set of tests below, their heights can be required to exceed one common bound.

## Transport of all the possible codes

For $k$ a positive integer put $\mathcal C_k=\mathcal P(\mu^k)\cap M$, with the finite Cartesian power indicated. Then

$$
                   B(\mathcal C_k)=A(\mathcal C_k).
$$

The same is true of the canonical wellordering of this family by least ordinal definitions with the indicated predicates. One can use the sequence for all finite $k$.

To see this, write $\mathcal C'_k$ for the analogous collection with $q',A(s)$. We have $\mathcal C'_k=A(\mathcal C_k)$ by expanded-language transport. For each of the two definitions there is a rank $\rho$ by which the least definition codes for every member have already appeared. Use definitions over ranks with the restricted predicate, ordering their codes by rank first and breaking ties by a fixed absolute wellordering of formulas and finite ordinal tuples. Take one bound covering both collections and all the desired finite powers. Such bounds exist by Collection in the expanded language.

Computing the family and its order below this bound is a calculation on sets, using $q\restriction V_\rho$ on the source side. A sufficiently high witness $B$ sends this restricted predicate to $q'\restriction V_{B(\rho)}$ by the common square and left distributivity, and sends $s$ to $A(s)$. Use a margin for the image calculation, for instance by requiring the source height to be above $\rho+\omega$ and all the other parameters. Since $B(\rho)\ge\rho$, the computation at the transported bound gives exactly $\mathcal C'_k$ and its canonical wellordering. No individual definition rank is being assumed fixed.

In particular this transports the structure of subsets of $\mu$ in $M$ together with all relations on finite powers. Clubs and stationarity **in this model** are first-order tests with these set parameters. It does not follow that $B(Z)=A(Z)$ for every individual $Z\in\mathcal C_k$. The ordinal position of $Z$ in the common enumeration can have different images.

As an illustration, $(\mu^+)^M=(\mu^+)^H$. Indeed $A:H\to\mathrm{HOD}_q$ is elementary, fixes $\mu$, and the latter model is included in $M\subseteq H$. Monotonicity of $A$ on ordinals and of the successor-cardinal calculation under inclusions of these ZFC models give equality. The same sandwich with $A:M\to\mathrm{HOD}_{q',A(s)}\subseteq M$ shows the target successor is again the same. This ordinal is the supremum of the order types of wellorderings of subsets of $\mu$ coded in $\mathcal C_2$. Hence each sufficiently high $B$ fixes it as well.

## The stationary pruning of the original tree

For a subtree $Y$ of $T$ define

$$
  \mathcal S(Y)=\{t\in Y:\{\rho<\mu:(\rho,\rho)\in Y
               \text{ extends }t\}\text{ meets every club in }\mathcal C_1\}.
$$

Take the largest postfixed subtree $S\subseteq T$, equivalently the result of iterating this operation down from $T$ with intersections at limits. The operation is monotone. The recursion is absolute between $M$ and the universe with the same set of candidate clubs, by checking each stage and the first stabilization. In particular $S\in M$.

Every true node belongs to $S$. In $H$ the fixed points of $a=A|\mu$ contain the points of countable cofinality of the club of closure points of $a$. These meet every club in $M$ above each prescribed input, by regularity in $H$. Thus the true branch itself is a postfixed subtree in the universe. This proof does not assume that $a\in M$.

For each $g\in W$ and sufficiently high witnessing $B$, we have

$$
                        B(S)\subseteq A(S).
$$

Indeed $B(T)\subseteq A(T)$ by 33. The sets of clubs used in the two target operations coincide by the first section. The test of extension uses the common images of the prefix parameters. The assertion of postfixedness of the set $S$ is a bounded set assertion at sufficiently high ranks, and its image therefore makes $B(S)$ a postfixed subtree of $A(T)$.

One can require $\operatorname{cf}^M(\rho)=\omega$ in this pruning since the true fixed points used above have this property if chosen from countable sequences of ordinals below $\mu$ in $H$. Each such sequence is in $M$ by the agreement below $\mu$ of [14](14-all-iterates-and-inaccessibility.md).

## The remaining distinction between the trees

For $T$ the transported stationary pruning has the displayed forward inclusion. Applying the same pruning to $U$ instead retains every true node and gives nodes with fixed continuations meeting any two prescribed clubs in $M$, in particular $C$ and $A(C)$ in [37](37-pruning-and-simultaneous-reflection.md). For such a node the comparison of the ordinary final pruning $L(U)$ in 37 is an equality locally. This use of 37 is legitimate since the stationary pruning of $U$ is a subtree of $L(U)$.

The forward inclusion proved for $S$ used the **global** inclusion $B(T)\subseteq A(T)$. The local equality for the checked tree $U$ in 36 does not give that global inclusion for $U$. Thus the two conclusions have not been combined on the same stationary pruning.
