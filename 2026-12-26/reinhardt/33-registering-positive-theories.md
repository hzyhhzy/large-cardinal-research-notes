# 33. Exact transport of a prescribed positive theory of the roots

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work in ZFR in the universe of [03](03-one-step-obstruction.md), using the parameter form of [13](13-ordinal-parameters-and-fibres.md) and the argument for transport of a family in [02](02-square-root-comparison.md). The result is a reduction. It gives exact transport of the answers to a specified list of monotone tests on one family of roots. It need not give exact transport of the entire family.

## Data

Write

$$
 A=j,\quad q=A\cdot A,\quad q'=q\cdot q,\quad
 \lambda=\kappa_\omega(j),\quad X=V_{\lambda+1},\quad
 s=A\restriction V_\lambda,\quad \mu=\Theta_A(X),\quad a=A\restriction\mu .
$$

Let $\mathcal F=\langle F_b:b<\mu\rangle$ be the fixed system of canonical partial surjections from $X$ in 01. All finite tuples of elements of $X$ admit uniform codes in $X$. A class $\operatorname{OD}_{A}$ here allows ordinal parameters. A partial function from $X$ onto $\mu$ in this class is excluded by the definition of $\mu$.

Let $T$ be any single uniform $\operatorname{OD}_{A}$ operation on the families under consideration such that

$$
       T(W)\subseteq X,\qquad  W'\subseteq W\Longrightarrow T(W')\subseteq T(W).
                                                                 \tag{1}
$$

The operation can code many tests. For example use the codes of those formulas, with parameters in $X$, that have a witness in a given structure with relation $W$, requiring positive occurrences of $W$ and using a common ambient structure. Satisfaction here can always be taken for a set structure. Another instance is the set of low codes of patterns realized by finitely or infinitely many roots, provided a pattern remains realized on enlarging the family. The arguments below use only (1) and uniform definability, not a particular syntax.

## Registers and the root families

For a list $S=\langle T_i:i<\ell\rangle$ of subsets of $X$ with $\ell<\mu$, let $W(S)$ consist of functions $g:\mu\to\mu$ admitting witnesses at arbitrarily high limit heights $\sigma$. Such a witness is an elementary selfmap $B$ of $V_\sigma$ satisfying

$$
 B\restriction V_\lambda=s,\quad
 B(\lambda)=\lambda,\quad B(\mu)=\mu,\quad B(\mathcal F)=\mathcal F,\quad
 B\cdot B=q\restriction V_\sigma,\quad B\restriction\mu=g,\quad
                         B(S)=A(S).                                \tag{2}
$$

Use only heights with room for the parameters, and with $q$ fixing the height. Requiring such heights does not discard the true action $a$, by restriction of $A$ at arbitrarily large fixed limit heights. Additional fixed data can be included when their definability and transport are checked in the same way.

Three properties will be used.

**Initial segments.** If $S_0$ is an initial segment of $S$, then $W(S)\subseteq W(S_0)$. Indeed $B(\ell)=A(\ell)$. The low tag and $F_\ell$ give $B\restriction\ell=A\restriction\ell$ on the ordinals, since $B,A$ have the same pointwise action on $X$. The latter follows from the usual union of bounded restrictions at $\lambda$. Now restrict the common image of $S$ to the common image of the length of $S_0$. In particular (2) gives

$$
                           B(T_i)=A(T_i)\qquad(i<\ell).             \tag{3}
$$

This argument would not work for arbitrary lengths.

**Definability and escape.** For $S\in\operatorname{OD}_A$ the family $W(S)$ is $\operatorname{OD}_{q,A(S),s}$. Although (2) mentions $S$ in the source, it can be recovered from the displayed parameters and the ordinals $\ell,A(\ell)$. First recover $A\restriction X$ from $s$, then $A\restriction\ell$ by the surjections, and use

$$
              x\in T_i \quad\Longleftrightarrow\quad
                            A(x)\in A(S)(A(i))\qquad(x\in X).
$$

This recovers the entire list and uses no choice of representatives. Since $S$ is $\operatorname{OD}_A$, adding it to $A$ does not enlarge the class of ordinal definitions. Thus $\mu$ is still regular in $\operatorname{HOD}_{A,S}$, and no $\operatorname{OD}_{q,A(S)}$ partial function from $X$ to $\mu$ has unbounded range, by 01. Apply 13 with $C=S$, $Z=X$, $z=s$. For all sufficiently large $\eta<\mu$,

$$
                         \sup_{g\in W(S)}g(\eta)=\mu.                \tag{4}
$$

In fact the conclusion also holds with any prescribed finite list of true ordinal images added to (2), by the same definability argument. For a pointwise bound on a cofinal set of inputs one could use its next-point function to dominate the increasing true action, which 13 rules out.

**Transport.** For every $g\in W(S)$, sufficiently high witnesses $B$ in (2) satisfy

$$
                              B(W(S))\subseteq A(W(S)).             \tag{5}
$$

To verify this, the target family $A(W(S))$ is defined by the same test with $q$ replaced by $q'$, the low tag by $A(s)$, and the two register parameters by $A(S),A(A(S))$. This is the expanded-language transport used in 02 and 09. Each witness $B$ has the correct first register image by (2). Its second image is also correct, since

$$
             B(A(S))=B(B(S))=q(B(S))=q(A(S))=A(A(S)).
$$

It sends $s$ to $A(s)$ and sends the bounded restrictions of $q$ to those of $q'$ by left distributivity. For the unbounded height condition, take a common bound on witness heights of all nonmembers of the target family among the functions $\mu\to\mu$. Above that bound take a second bound sufficient to find witnesses for every member of $W(S)$, using the least possible witness heights. Enlarge the latter bound to an appropriate fixed limit of $q$ and include a margin for the bounded correctness checks. At a sufficiently high $B$ the source assertion about witnesses between these two bounds is a set assertion. Its transported lower bound is at least the original lower bound, so the resulting functions cannot be nonmembers of the target family. This proves (5). No uniform choice of witnessing maps has been used.

## Stabilizing a prescribed operation

Define by recursion through $i<\mu$

$$
        S_i=\langle T_j:j<i\rangle,\qquad
        W_i=W(S_i),\qquad T_i=T(W_i).                              \tag{6}
$$

Here the image required in each test is the **actual** $A(S_i)$. The whole recursion is $\operatorname{OD}_{A}$. For each individual stage, the preceding definability calculation still applies. The use of the actual image avoids predicting at stage $i$ what a later recursive value will be at $B(i)$.

The $W_i$ decrease by the initial-segment argument, and the $T_i$ decrease by (1). There is an $i<\mu$ with $T_i=T_{i+1}$. Otherwise sending each element of $T_0$ which ever leaves at a successor step to the unique $i$ with $x\in T_i\setminus T_{i+1}$ gives an $\operatorname{OD}_A$ partial surjection from $X$ onto $\mu$. This argument covers losses at limit stages as well, since only the hypothesized strict successor losses are needed for that surjection.

Now use $S=S_{i+1}$, $W=W_{i+1}$. The last entry of $S$ is $T_i=T_{i+1}=T(W)$. Every sufficiently high witness satisfies

$$
                     B(W)\subseteq A(W),\qquad
                     B(T(W))=A(T(W)).                              \tag{7}
$$

The family contains the true action, satisfies (4), and can be used with the usual first-disagreement and minimum-output comparisons. The list can be kept exactly as in (6), with no need to compress repeated entries.

For an application to formulas one also checks that the non-$W$ parameters of the structure have the same images under $A,B$. With this check, (7) means that all the indicated positive existential answers, including answers at parameters outside the pointwise image of $X$, are the same for the two transported families. Equality as sets in (7) is stronger than agreeing on images of individual codes.

## The self-reference issue

One cannot automatically put $T(W)$ itself into the list of allowed parameters **of the formulas it codes**. It is a subset of $X$ and need not itself belong to $X$. Also, replacing $T$ by a test referring negatively to its own evolving truth set may lose (1). The construction can be repeated with a previously fixed register as an additional constant, but the new answers need not coincide with the old ones in a smaller family. No assertion of exact transport of $W$ follows here.
