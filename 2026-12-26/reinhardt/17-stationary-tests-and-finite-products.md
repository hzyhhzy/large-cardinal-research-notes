# 17. Stationary tests, finite products and a minimum at the first allowed cofinality

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work in ZFR. This is a reduction, with an explicit residual case. No inconsistency is claimed. The input is the hereditary root property of [note 9](09-registered-roots.md). Existence of arbitrarily high regular cardinals follows from [Goldberg, *Measurable cardinals and choiceless axioms*, Theorem 2.20 and its Reinhardt consequence](https://arxiv.org/pdf/2106.05916#page=10).

Fix a regular cardinal $\Lambda>\lambda=\kappa_\omega(j)$ fixed by $j$. One may take the first regular above $\lambda$ if necessary. Fix $a<\kappa=\operatorname{crit}j$, and let $\tau_0$ be the least uncountable regular cardinal above $a$. This exists below $\kappa$. Indeed any witness critical point $d$ below is regular uncountable and a limit of regular cardinals. The measure derived from the critical seed concentrates on regular cardinals, by elementarity and the regularity of $d$.

Use critical points $d$ which are uncountable regular limits of uncountable regular cardinals, with $\tau_0<d<\lambda$. The witness maps at $d$ are elementary $A:V_\eta\to V_\eta$ with $\lambda+\omega^2<\eta<\Lambda$, $A(\lambda)=\lambda$, $\operatorname{crit}A=d$, and

$$
  H(A\restriction V_\theta)
     \quad\text{whenever }\lambda+\omega^2<\theta<\eta
                 \text{ is a fixed limit of }A.
$$

In particular we make **no** demand $H(A)$ at $\eta$. Require $\operatorname{cf}\eta$ to be an uncountable regular cardinal in $[\tau_0,d)$. Existence and elementarity of all restricted maps under consideration can be checked using the usual rank margin for set satisfaction.

## Finite products

Let $U_A$ be the normal measure derived from $A$ with seed $d$. Use arrays $\vec f$ of functions

$$
 f_n:[d]^n\times d\longrightarrow d\qquad(1\le n<\omega),
$$

where tuples are increasing and $f_n(i_0,\ldots,i_{n-1},x)<i_0$ whenever $x<i_0$. Put

$$
 p_A^{\vec f}(n,x)=\lim_{i_0\to U_A}\cdots
         \lim_{i_{n-1}\to U_A} f_n(i_0,\ldots,i_{n-1},x).
$$

The last limit is taken first. A limit means a value on a measure-one set. Ignore invalid tuples by using defaults. The inner limits exist by $d$-completeness, since for fixed eligible first coordinate the remaining values are below it. The outer limit exists by normality. All of this is a set computation and uses no choice.

A test at $d$ consists of a club $C\subseteq\Lambda$, an array as above, and a deterministic query procedure $M$. An instruction on a finite history of answers either asks for $p(n,x)$ or outputs a regular $\rho\in[\tau_0,d)$. The instruction table, including its values on unreachable histories, is a set. A run is either finite or infinite. The table can be coded as a function $d\to d$ using a fixed ordinal coding of finite tuples, queries and output symbols. Only coherence of codes at infinite cardinals is needed. For example, use the usual ordinal pairing ordered first by the maximum entry and then lexicographically, with iteration for finite lists and length. The code or decoding of a fixed finite tuple below an infinite cardinal stays below it.

Only tests which are $\mathrm{OD}_j$ with ordinal parameters are used. Say $d$ passes all tests when for every such test there is a witness $A$ with $\eta\in C$ such that

$$
    M(p_A^{\vec f})\text{ runs forever, or it outputs }
                            \operatorname{cf}\eta.                  \tag{1}
$$

The acceptance of infinite runs is deliberate.

The point $\kappa$ passes all tests. Use the fixed profile of $j$ and let $\tau$ be the output, taking $\tau_0$ in the infinite case. Every club in $\Lambda$ has a $j$-fixed point of cofinality $\tau$ above any prescribed bound below $\Lambda$. Build a strictly increasing sequence in the club of length $\tau$, with each new term larger than the $j$-images of the earlier terms, by always taking the first eligible point. Its supremum belongs to the club and is fixed by continuity since $\tau<\kappa$. Restrict $j$ there.

## The combined test

Let $d$ be the least critical point passing all tests. For every eligible $e<d$ fix the least ordinal definition code for a failing test $(C_e,\vec f^{\,e},M_e)$. Ineligible coordinates can be filled with default data. All the selections are $\mathrm{OD}_j$, so no well-ordering of arbitrary sets of ordinals is required. Use the club $C$ of limit points of the intersection of their clubs, with the option of intersecting $C$ with any further $\mathrm{OD}_j$ club. A sequence of fewer than $\Lambda$ clubs has club intersection by regularity, using the simultaneous next-point functions.

At $d$ form a new array $\vec F$ by

$$
 \begin{split}
      F_1(e,x)&=\text{the instruction of }M_e\text{ at code }x,\\
      F_{n+1}(i_0,\ldots,i_{n-1},e,x)&=f_n^{\,e}(i_0,\ldots,i_{n-1},x).
 \end{split}
$$

Use zero on ineligible or out-of-range arguments. The regressivity conditions hold. For any witness $A$ at $d$, set

$$
  M^*=A(\langle M_e:e<d\rangle)(d),\qquad
  \vec f^*=A(\langle\vec f^{\,e}:e<d\rangle)(d).
$$

Then $p_A^{\vec F}(1,x)$ gives the coded instruction of $M^*$ at $x$, and

$$
                 p_A^{\vec F}(n+1,x)=p_A^{\vec f^*}(n,x).
$$

For the second identity the inner limit over $e$ gives exactly $f_n^*(i_0,\ldots,i_{n-1},x)$, since the other coordinates are fixed and the value is below the first. The default ineligible cases cause no problem, as $d$ itself is eligible in the transported calculation.

The combined procedure uses the first row to read instructions and the remaining rows to simulate $M^*$. If that simulation outputs $\rho$, the combined procedure outputs the least regular cardinal above $\rho$, which is below $d$. On invalid instruction streams one may use an immediate valid default. A simulation step requires at most two queries, so this really is an instruction table of the allowed kind. It is $\mathrm{OD}_j$.

## What every accepting witness must do

For any accepting $A$ for this combined test, put $\tau=\operatorname{cf}\eta$. Then

$$
   \boxed{\,M^*(p_A^{\vec f^*})\text{ runs forever and }\tau=\tau_0.\,}
                                                                    \tag{2}
$$

Indeed if the simulation halts at $\rho$, then $\rho<\tau$. If it runs forever and $\tau>\tau_0$, use $\rho=\tau_0$. In either case take a fixed limit $\xi<\eta$ of $A$ of cofinality $\rho$, above $\lambda+\omega^2$, belonging to all the lower clubs. The intersection of the lower clubs is cofinal in $\eta$, by the choice of $C$. Use the same next-point recursion of length $\rho$ as above, now with $A$ in place of $j$. The supremum is below $\eta$ because $\rho<\tau$, and it is fixed because $\rho<d$.

Take an $H(A\restriction V_\xi)$-root $g$ agreeing with $A$ at $\rho,\lambda,a$ and the two tables $\langle M_e:e<d\rangle,\langle\vec f^{\,e}:e<d\rangle$. These tables have low rank. There is no need to include the clubs in that marker. For $e=\operatorname{crit}g$ we have $g(e)=d$ and $e>\rho$, the latter because $g(\rho)=\rho<d$. The map $g$ is a witness at $e$. In particular it inherits the required $H$ assertions at its lower fixed limit heights by note 9.

By the marker and self-application,

$$
        g(M_e)=M^*,\qquad g(\vec f^{\,e})=\vec f^*,\qquad g(U_g)=U_A.
$$

The measure identity uses only the low graph and $g(e)=d$. Thus

$$
                       g(p_g^{\vec f^{\,e}})=p_A^{\vec f^*}.
$$

The run with $g$ therefore has exactly the required acceptance at $\xi$. In the finite case $\rho<e$ is fixed, and the infinite case transfers because all finite computation steps are absolute. Since $\xi\in C_e$, this contradicts the failing test at $e$, proving (2).

The option of intersecting $C$ with a further club shows that the heights in (2) meet **every $\mathrm{OD}_j$ club** in $\Lambda$. We have not assumed full stationarity in $V$.

## Why this is still short of a contradiction

A way to finish this particular scheme would be a class of tests closed under the combined simulation which guarantees termination on its accepting witnesses. Requiring a program to halt on every possible array of answers does not verify closure. The input purporting to describe $M^*$ can give arbitrary instructions on artificial profiles. Requiring termination just on realizable profiles calls for another argument that the shifted machine always halts there. The lower-root construction above gets this when there is an eligible lower cofinality, and does not get it at $\tau_0$.

Likewise an arbitrary ordinal of cofinality $\tau_0$ need not contain a point of that same cofinality in a prescribed club below it. At a mere closure point of $A$, below a rank at which the cofinality may be moved, fixation cannot be assumed. Neither of these steps is supplied by the argument.
