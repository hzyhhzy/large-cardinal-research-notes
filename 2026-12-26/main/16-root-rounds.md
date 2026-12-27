# An iteration test for roots at a bounded critical point

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Joint problem with the work in [incoming](../incoming/README.md). Work in ZF. Fix a sufficiently large limit ordinal $\theta$. A permissible map is elementary

$$
 y:V_H\longrightarrow V_K,\qquad
 H,K>\theta+\omega\text{ limit},\qquad y(\theta)=\theta,\quad
 c=\operatorname{crit}(y)<\theta .
$$

The target need not be the source. Require $H$ to exceed the input ordinal $a>\theta+\omega$. Say the map passes $n$ rounds at $a$ if $y^i(a)<H$ for $0\le i\le n$, using ordinary composition. Let $C_n$ be the set of critical points at which every input can be passed for this $n$. Define

$$
 C_{<\omega}=\bigcap_{n<\omega}C_n,\quad
 C_\omega=\{c:\forall a\ \exists y\ \forall n\quad y^n(a)<H\},
$$

with the same domain and critical-point conventions. In $C_\omega$ the supremum need not be below $H$. Write $C_{\omega+}$ when the supremum must be strictly below $H$. If an elementary class embedding $j:V\to V$ with class Replacement fixes $\theta$ and has critical point below it, then $\operatorname{crit}(j)\in C_{\omega+}$. Take a rank segment beyond the orbit, with its actual image as target.

## A measure version of descent

For a permissible $y$ let $U_y$ be the normal measure on $c$ obtained using the seed $c$. Here normality, nonprincipality and $c$-completeness only require the small ranks that are present.

There is a single ordinal $A$ such that at every $a\ge A$ and for every permissible $y$ the following hold.
* Passing $n+1$ rounds implies $C_n\cap c\in U_y$.
* Passing all finite rounds simultaneously implies $C_{<\omega}\cap c\in U_y$.
* Having the orbit strictly bounded in $H$ implies $C_\omega\cap c\in U_y$.

For every $d<\theta$ outside one of the classes $C_n$ or $C_\omega$, take the least input witnessing failure. By Replacement there is a bound $B>\theta+\omega$ for all these inputs. Passing a larger input implies passing a smaller one. Take $A=B+\omega^\omega$.

Let $S=c\setminus C_n$. In $V_H$ there is no permissible map of critical point in $S$ passing $n$ rounds at $B$ with the ranks of the map, source and target available there. Require all the relevant rank records and satisfaction tables to exist. The impossibility is downward absolute because an included witness and its truth records would be genuine. If $c\in y(S)$, work in $V_K$ and set $\gamma=y^{n+1}(A)<H$. This is a limit ordinal. Use

$$
                   x=y|V_\gamma:V_\gamma\to V_{y(\gamma)} .
$$

All ranks for this map are available in $V_K$ since $K$ is limit and $y(\gamma)<K$. The satisfaction relations can be coded by tuples of elements of each of the limit ranks together with finite formula codes. They need only finite extra rank beyond the target height. Now $x$ passes $n$ rounds at $y(B)$, since $y^{n+1}(B)<\gamma$. This contradicts the transported failure. Thus $S\notin U_y$.

The second assertion follows by countable completeness. For the third use $S=c\setminus C_\omega$ and $\gamma=\sup_n y^n(A)<H$. Each $y^i(B)<\gamma$, including when the orbit of $A$ stabilizes. The definition of success at all finite rounds can simply quantify over the natural numbers with each finite calculation performed separately. It need not collect the whole orbit as a set in the source of $x$.

## Consequences

When $C_{\omega+}$ is nonempty the first occurrences are strictly ordered.

$$
 \min C_0<\min C_1<\cdots <
 \sup_{n<\omega}\min C_n<
 \min C_{<\omega}<\min C_\omega<\min C_{\omega+}.
$$

Each displayed minimum is a critical point and hence regular uncountable, so the countable supremum is strictly below the next minimum. Moreover, at the first $c\in C_{<\omega}$, for any $n$ and every sufficiently high map passing $n+1$ rounds there is a finite $k\ge n$ such that

$$
                  (C_k\setminus C_{k+1})\cap c\in U_y .
$$

Indeed the finite differences partition $C_n\cap c$ at that first point. Hence $c$ carries infinitely many distinct normal measures concentrating on different finite differences, with unboundedly large indices. This statement does not invoke countable choice to choose a sequence of such measures.

At the first $c\in C_\omega$ and all sufficiently high inputs $a$, every witness to the simultaneous condition has

$$
                       H=\sup_{n<\omega}y^n(a).
$$

In particular $H$ has cofinality $\omega$. This is precisely the boundary where the last proof can fail. A restriction to a sufficiently high proper rank works for any fixed finite requirement, but it need not accommodate the entire orbit.
