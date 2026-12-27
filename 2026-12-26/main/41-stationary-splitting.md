# Full splitting meets every true club and escapes any prediction

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work under ZFR with [40](40-full-splitting.md). Write $H=\mathrm{HOD}_A$, $K=\mathrm{HOD}_q$, $M=\mathrm{HOD}_{q,s}$, $a=A|\mu$. All three models satisfy ZFC and see $\mu$ as strongly inaccessible. For every $C\in H$, $A(C)\in K$. All proper restrictions of $a$ belong to $M$, but no function in $M$ eventually dominates $a$. Stationary here means stationary **in $H$** unless the model is displayed. In the ambient universe $\mu$ has cofinality $\omega$.

## 1. Simultaneous stationarity and escape

Let $T\in M$ be any tree as in 40 with all proper restrictions of $a$. We may restrict to increasing nodes. Put

$$
   S_T=\{\beta<\mu:a|\beta\text{ has unboundedly many immediate successors in }T\}.
$$

If $f\in M$ assigns a bound $f(p)<\mu$ to each node in $T$, then

$$
            \boxed{\{\beta\in S_T:a(\beta)>f(a|\beta)\}
                  \text{ is stationary in }H.}                     \tag{1}
$$

The bound can depend just on the length $\beta$. Applied to the tree of realized prefixes of $W$, this gives actual alternatives with the full earlier graph fixed. Applied to the stationary-support tree in 40 §3 it gives stationary support in $M$ for each of the unboundedly many distinct immediate alternatives, simultaneously at stationarily many coordinates.

**Proof.** Suppose a club $C\in H$ avoids the set in (1). Put $D=A(C)\in K$ and let $n_D$ denote the strict next-point function of $D$. Define a subtree of $T$ in $M$ by the following tests on a node $u$ of length $\rho$.

* Whenever $i<\rho$ and $n_D(u(i))<u(k)$ for some $k<\rho$, the value $n_D(u(i))$ must occur in $u$.
* The set of indices $i<\rho$ with $u(i)\in D$ is closed relative to $\rho$.
* If $i<\rho$, $u(i)\in D$, and $u|i$ splits fully in the **original** tree $T$, then $u(i)\le f(u|i)$.

All three tests are hereditary along increasing prefixes. Every proper prefix of $a$ survives. Indeed $n_D(a(i))=a(n_C(i))$, the inverse image of $D$ under $a$ is $C$, and the last test is the supposed bound. By 40 §2 the new tree has a full split on $a$ at some nonzero $\beta$.

For each $i<\beta$, take an immediate successor above $n_D(a(i))$. The first test forces $n_D(a(i))$ already into $a[\beta]$, hence $n_C(i)<\beta$. This rules out a successor $\beta$. Thus $\beta$ is a limit point of $C$. For **every** surviving successor $a|\beta{}^\frown\langle y\rangle$, the second test gives $y\in D$. The third test requires $y\le f(a|\beta)$ since the original node split fully. This contradicts the new full split. $\square$

Omitting the last test gives a subtree with all positive full split coordinates on the true branch in the limit points of $C$. At every positive full split even off the true branch, all surviving successors lie in $D$ by the same argument with the inverse image of $D$ under the common prefix. This pruning alone need not make every full split beat $f$.

## 2. Simultaneous local data at the next point

Suppose a rule in $M$ labels each possible successor of $p\in T$ by an element of a set $L_p$ of $M$-size $<\mu$. The sets and the rule may depend on $p$. For stationarily many $\beta\in S_T$, the label of $a(\beta)$ occurs on unboundedly many immediate successors of $a|\beta$.

In $M$, take the supremum of all values plus one in **bounded** label fibres at each node. Regularity in $M$ makes this a permissible bound. Apply (1). One may also beat any preassigned bound from (1) at the same time.

For example, let $\langle P_i:i<\mu\rangle\in H$ be a sequence of subsets of $\mu$. Label the next value $y$ after $p$ of length $\beta$ by

$$
                 \{i<\beta:y\in A(\vec P)_{p(i)}\}.
$$

This is a label from $\mathcal P^M(\beta)$ of size $<\mu$ in $M$, defined uniformly from an element of $K$. Thus, at stationarily many such $\beta$, there are unboundedly many alternatives $y$ which satisfy

$$
             y\in A(P_i)\quad\Longleftrightarrow\quad \beta\in P_i
                                    \qquad(i<\beta)
$$

all at once. The equivalence uses $p(i)=A(i)$ on the true prefix. One can also use multiple coordinates of that prefix or arbitrary relations transported by $A$, provided that the label space is small in $M$.

## 3. A closure refinement

Suppose $F:\mu\to\mu$ has a definition over the ambient universe with predicate $q$, parameter $s$, and additional set parameters **in the image of $A$**, with no other ordinal parameters. There exists $F_0\in H$ with

$$
                   F(\xi)<A(F_0)(\xi)\qquad(\xi<\mu).
$$

Indeed, vary $s$ over $X$, retain function outputs and take pointwise suprema of the possible values plus one. These suprema stay below $\mu$ by the surjection cut for $q$ when the preimages of the parameters are $\mathrm{OD}_A$. Accordingly assume this definability of the preimages throughout. The resulting operation is definable with $q$ and image parameters, hence is the image of the same construction with $A$ and the corresponding preimages by expanded-language elementarity. Thus $a(\beta)$ is closed under $F$ whenever $\beta$ is a limit closure point of $F_0$, on a club in $H$. The same reasoning works for finite-arity functions and for a single uniformly coded collection. This observation is due to the Reinhardt investigation. It does not claim such a bound by an image function for **arbitrary** ordinal parameters outside the image.

One can combine this closure with (1) and §2. To obtain unboundedly many alternatives satisfying the same closure requirement include membership in the image of the club among their labels. This uses the club of $\beta$ in $H$ to make the true label positive. The arguments give necessary conditions for a Reinhardt embedding, without deciding its consistency.
