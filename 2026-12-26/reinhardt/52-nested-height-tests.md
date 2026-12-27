# 52. Nested height tests and their local equations

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use [51](51-independent-descriptions.md). The point of these tests is to compute the required families from a fixed ordinal marker in the realizing rank. They yield a descent and a necessary movement condition, with a gap at limit stages. This is a conditional obstruction, not a contradiction.

## 1. A recursion using only sets

Write $\mathcal D$ for the fixed low universe of descriptions. Fix an ordinal $\Theta$ above the Hartogs number of $\mathcal P(\mathcal D)$, and, if desired, require maps to fix $\Theta$. Use only limit heights above a fixed small rank bound large enough for the description calculations and above $\Theta+\omega$. All these conventions are among the allowed markers of 51. The following recursion uses $i\le\Theta$. It never requires a recursion with proper-class values.

Call a realizing map at height $\sigma$ marked by $R$ if $R<\sigma$ and $e(R)=R$. One can require $R$ to be a limit and larger than the fixed rank bound. For a given sequence $\vec D=\langle D_j:j<i\rangle$ of subsets of $\mathcal D$ define predicates $C_h(e,R)$, for $h\le i$, as follows. Require that $e$ be a marked realization and that for every $j<h$

$$
          W_j^\sigma(R)=D_j,\qquad
 W_j^\sigma(R)=
 \{d:\text{some realization }g\text{ of }d\text{ of height }<\sigma
           \text{ satisfies } C_j(g,S)\text{ for some }S\ge R\}.
 \tag{1}
$$

Here $C_j$ uses only the indicated initial segment of $\vec D$ of length $j$. Each local evaluation is a set recursion: all quantifiers over further witnesses are bounded by the current rank. Elementary maps of smaller ranks, witnesses with their auxiliary tests, and their markers are available with the usual finite margins at larger limit heights. One may equivalently take tests with a finite margin specified in (1), always taking limit heights.

Now put

$$
 W_i(T)=\{d:\text{some realization }e\text{ of }d\text{ satisfies }
                      C_i(e,R)\text{ for some marker }R\ge T\},
 \qquad D_i=\bigcap_{T\in\mathrm{Ord}}W_i(T).
 \tag{2}
$$

The class quantifiers in (2) are part of an ordinary set formula for a subset of $\mathcal D$. They use only the set parameter $\vec D|i$. Thus this defines $\vec D$ by ordinary transfinite recursion. In particular the $D_i$'s are ordinal-definable with the allowed fixed constants. The $W_i(T)$'s decrease with $T$. For some $T_i$ they are all $D_i$ at $T\ge T_i$, by bounding the first omissions among the descriptions that ever disappear.

For $h<i$, each $C_i$-realization is a $C_h$-realization with the same marker. Consequently $W_i(T)\subseteq W_h(T)$ and $D_i\subseteq D_h$. There is no assertion of equality with the intersection at a limit.

## 2. Richness at every stage

For fixed $i$ and $R\ge\sup_{j<i}T_j$, the conditions $W_j^\sigma(R)=D_j$ for $j<i$ hold simultaneously at all sufficiently large limit heights $\sigma$. Indeed the witnesses for each $W_j(R)$ use only the earlier $D$'s as fixed parameters and their own bounded calculations. For each $(j,d)$ with $j<i,d\in W_j(R)$, take the first witnessing height and bound this set of heights. No choices of maps are needed.

Choose $R$ also at least $T_i$. By [51 §2](51-independent-descriptions.md) the descriptors with arbitrarily high realizations fixing $R$ have a genuine parameter $\pi$ and can predict every allowed array there. The previous paragraph puts all these descriptions in $W_i(R)=D_i$. Thus each $D_i$ is rich. By taking $R$ above **all** the $T_i$'s at once, a single $\pi$ works for all stages of the given set recursion.

## 3. What a realizing map actually reads

Given a rank $V_\sigma$, define an internal sequence $L^\sigma(R)$ up to $\Theta$. Recursively set $L^\sigma_j(R)$ equal to the right-hand witness set in (1), using its **own preceding values** in place of $D_k$ for $k<j$. All these sets have uniformly low rank. For the smaller heights being tested, their further bounded calculations use the specified earlier entries, not new approximations depending on the smaller domain. The recursion is absolute for these bounded checks. In particular it can be defined uniformly within $V_\sigma$. If needed, bound all test trees at a given smaller height $\rho$ using only the product of the stage indices, the previously supplied low parameters, and the rank containing maps below $\rho$. The rank bound for the truth values of these tests is a finite margin above the maximum of $\rho$ and the low parameters; all indices are at most $\Theta$.

If $C_i(e,R)$ holds then induction gives

$$
               L^\sigma_j(R)=D_j\qquad(j<i).
$$

The induction uses the very same earlier sets on both sides of (1). Thus

$$
        e(D_j)=L^\sigma_{e(j)}(R)\quad(j<i),
      \qquad e(D_j)=D_{e(j)}\quad(j<i,\ e(j)<i).
 \tag{3}
$$

The first statement just uses the definition inside the rank, since $e(R)=R$ and the fixed constants include $\Theta$. In particular the second statement genuinely transports the row, without requiring $e(j)=j$. The internal sequence is decreasing as well, so always $e(D_j)\subseteq D_j$ for $j<i$.

## 4. Consequences of the first readable bound

Write $B_*(P)$ for the single bound in 51 §3. If $j<i$ and $D_j=D_i$, there must be a description $d\in D_i$ at the genuine parameter with the following property:

$$
          C_i(e,R)\text{ realizes }d\quad\Longrightarrow\quad e(j)\ge i .
 \tag{4}
$$

Indeed choose the description in 51 §3 with $\delta>B_*(D_i)$. Any map realizing this description must move $D_i$, since otherwise it would fix $B_*(D_i)$ and could not have the indicated orbit. If $e(j)<i$, then $D_{e(j)}=D_j=D_i$, contradicting (3). The same $d$ works simultaneously for every $i$ in a given constant interval starting at $j$, since the family and $\pi$ are unchanged.

For example no such interval can include a stage $i>j$ fixed by all realizing maps. For then $e(j)<e(i)=i$. More generally (4) rules out any common upper bound $<i$ on the images of $j$ for the indicated description.

If $\Theta$ is regular, the sequence below $\Theta$ is eventually constant there: the indices of first occurrences of distinct values inject into $\mathcal P(\mathcal D)$ and hence are bounded. For a starting point $j<\Theta$ of its final constant interval, the value at $\Theta$ must strictly decrease by the preceding paragraph, since $\Theta$ is fixed. For the final family **below** $\Theta$, the single description just chosen has realizations forcing arbitrarily high images of $j$ below $\Theta$, as witnessed by (4).

The missing implication is that the value at such an endpoint must be the intersection of the earlier values. The elementary maps in the definition of $D_i$ may vary with $i$, even when the full low description has been fixed. A cardinal bound on the number of changes of the $D_i$'s need not bound the length of a constant interval immediately before a last drop.
