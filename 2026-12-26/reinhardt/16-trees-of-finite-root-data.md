# 16. Finite data for roots and the ranks of smaller trees

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is a necessary condition in ZFR. We will get a tree with a nonempty subtree without leaves for which **no single low elementary embedding supplies all the levels**. We do not obtain an inconsistency. The ingredients are [the registered-root argument](09-registered-roots.md) and elementary transport of measures derived from specified seeds. The use of trees is designed to avoid any choice of a sequence of roots.

## Witnesses

Fix $\lambda=\kappa_\omega(j)$ and an ordinal $a<\kappa=\operatorname{crit}j$. Use the following set witnesses $A$.

* The map $A:V_\eta\to V_\eta$ is elementary, $\eta>\lambda+\omega^2$ is limit, $A(\lambda)=\lambda$, and $a<c=\operatorname{crit}A<\lambda$.
* It satisfies $H(A)$ of note 9, as well as $H(A\restriction V_\theta)$ at each lower fixed limit height $\theta>\lambda+\omega^2$. Here $H(B)$ means that for every marker $z$ in the domain there is a nontrivial elementary root $h$ on that same domain with $h\cdot h=B$ and $h(z)=B(z)$.

The restrictions of $j$ to arbitrarily high fixed limit heights qualify. They can have any desired finite number of fixed limit ordinals above any given bound and below their domain height.

Two elementary facts will be used repeatedly.

1. If $c$ occurs as the critical point of a witness, $c$ is regular uncountable and for every $\xi<c$ there is no partial surjection from $V_\xi$ onto $c$. Indeed such a surjection would be fixed on all old arguments and values while being carried onto $A(c)>c$. The same argument works with a short cofinal map. In fact $\Theta(V_\xi)<c$, where $\Theta(Y)$ is the first ordinal not partially surjected onto by $Y$. For otherwise prewellorders on subsets of $V_\xi$, coded in $V_{\xi+\omega}$, give all lengths below $c$ and thus a forbidden surjection. The same conclusions hold at $A(c)<\lambda$, by elementary transport within the ample rank margin.
2. If $h$ is an $H(A)$-root as above and $\theta$ is a sufficiently high fixed limit of $h$ below the domain height, then $h\restriction V_\theta$ has the hereditary $H$ property just specified. This follows by applying $h$ to the lower graph, since $h(h\restriction V_\theta)=A\restriction V_\theta$ and $A(\theta)=\theta$. Use the same argument at all still lower fixed heights. We require $h(\lambda)=\lambda$ by a marker and write $d=\operatorname{crit}h$, so $h(d)=c$. Requiring $h(a)=a$ ensures $d>a$, since $d\le a<c$ would imply $h(a)\ge c$.

## The tree

For a witness $A$ define tags $t_n(A)$ recursively. Start with $t_0(A)=c$. For successive levels put

$$
 U_n(A)=\{Y\subseteq V_c:t_n(A)\in A(Y)\},
 \qquad t_{n+1}(A)=(t_n(A),U_n(A)).
$$

The tags have rank $<c+\omega$, hence $<A(c)$. Each $U_n(A)$ is a countably complete ultrafilter on $V_c$, by applying $A$ to countable intersections. These tags depend only on the low embedding on $V_\lambda$.

A level $n$ tag at $c$ is **good** if, for every ordinal $x$ and every natural $m$, it occurs for some witness $A$ with $m$ distinct fixed limit heights above $x$ and below its domain height. Include the level and the critical point when recording the nodes, or use the equivalent sorted trees. Good tags are closed under taking predecessors. Write $T_c$ for their tree. The whole family is a set, since $\lambda$ bounds the ranks of the tags. The definition employs an unbounded ordinal quantifier over set witnesses, which is legitimate in ZFR.

**Projection.** If $t_{n+1}(A)$ is good, then $U_n(A)$ concentrates on the level $n$ good tags with critical point $d<c$.

To see this, first observe that, for an $H(A)$-root $h$ fixing $\lambda$, we have

$$
                 h(t_i(h))=t_i(A).
$$

The equality holds at $i=0$ and follows at successive stages by transport of the low graph $h\restriction V_\lambda$ to $A\restriction V_\lambda$. It also holds on restricting $h$ to a sufficiently high lower fixed height. No qualifications about good tags enter this identity.

Suppose the complement of the specified set belongs to $U_n=U_n(A)$, which is determined by the good tag. For each nongood potential tag at level $n$ and a critical point in $(a,c)$, take its least failing finite number $m$ and then the least bound $x$ witnessing that failure. Classify points which are not such tags and not good as an extra case. By countable completeness, a single failure number or the extra case occurs on a set $Y\in U_n$. Put the bounds for that number below one ordinal $b>\lambda+\omega^2$ by Replacement.

Choose a realization $A'$ of the given tag with $m+1$ fixed limit heights above $b$, using $m=0$ in the extra case. Take a root $h$ for $A'$ agreeing with $A'$ at $Y,\lambda,a$ and the listed fixed heights. Thus

$$
            h(t_n(h))=t_n(A')\in A'(Y)=h(Y),
               \qquad t_n(h)\in Y .
$$

Restricting $h$ to the largest listed fixed height gives a witness for this tag with the other $m$ fixed heights above $b$, which is impossible. This proves projection. In particular it does not require choosing roots uniformly on a measure-one set.

## The first tree with a subtree without leaves

Call the union of all subtrees without leaves the core, allowing the empty union. One can equivalently prune off terminal nodes through the ordinals. An empty core gives a well-founded extension relation, even without dependent choice. In fact any nonempty set of nodes all of which have further extensions in that set would yield a subtree without leaves by adding prefixes.

There is a least $c$ with nonempty core, since the tags of $j$ give a branch at $\kappa$. The union of all $T_d$ for $a<d<c$ is a well-founded forest, with an ordinal rank $r$ strictly decreasing on extensions. The rank can be chosen with all values below $c$. Each $T_d$ is coded on a subset of $V_{d+\omega^2}$, so its rank is below $c$ by fact 1. The graph of $r$ belongs to $V_\lambda$.

Suppose an elementary $s:V_\lambda\to V_\lambda$ of critical point $c$ gives good tags at every level. Projection implies that $t_n(s)$ belongs to $s(\operatorname{dom}r)$ at every level, since the measure with that seed is included in the next good tag. For this statement use underlying tags as nodes, with the level read from their nested records or explicitly inserted in the seed. By elementarity, the ordinals

$$
                          s(r)(t_n(s))\qquad (n<\omega)
$$

decrease strictly, an impossibility. Thus $c<\kappa$ and no such $s$ exists. In particular the possibility of choosing independently at each finite level cannot be replaced by a single realizing map.

More generally, whenever $s$ as above supplies all levels at some critical point $c$, the normal measure on $c$ derived from $s$ with seed $c$ concentrates on the $d<c$ with nonempty core. Otherwise apply the identical argument to the well-founded forest restricted to the complementary measure-one set. Projection onto the critical coordinate of $t_n$ is always the ordinary seed $c$.

## Recording the ranks in a refinement

One can force the minimum to increase. Use a superscript $0$ for the trees just defined. For each witness critical point $b$, let $r^b$ be the canonical rank of the well-founded part of the forest of trees $T^0_d$, $a<d<b$. The well-founded part consists of nodes whose subtree of extensions has empty core. Its rank is computed recursively there. Its values are $<b$ by fact 1. The ranks are determined by the lower forest alone.

Start the new level-zero tag at $b$. At level $n+1$ record the preceding new tag, the measure with that new tag as seed, the old level $n+1$ tag, and also

$$
      \rho_n(A)=A(r^b)(t^0_n(A))
$$

if defined, with a separate default otherwise. All new tags are in $V_{A(b)}$. More uniformly, the ordinals recorded here are below $\Theta(V_{b+\omega^2})$. Indeed $A(r^b)$ is a rank in the transported forest. Its component at $b$ is on tags in $V_{b+\omega^2}$, by applying $A$ to that bound on each earlier component. The rank of any node in the well-founded part is below the stated cut by considering the prewellorder of the nodes of its subtree by rank.

Projection remains true with the new tags. Include the entire old forest $\mathcal T^0$ in the root marker at the application of $H(A)$. Since $h(d)=b$ and $h(\mathcal T^0)=A(\mathcal T^0)$, we have

$$
               h(\mathcal T^0\restriction d)
                         =\mathcal T^0\restriction b,\qquad
               h(r^d)=r^b.
$$

Here $\mathcal T^0\restriction b$ uses only critical points below $b$. Every old tree at such a point has rank as a set less than $b$, hence is fixed by $A$. The extra rank entries are therefore carried correctly since $h(h(r^d))=A(h(r^d))$. The proof by fixed heights works without further change.

At the former minimum $c$ the refined tree has empty core. For any good refined tag at level $n+2$ the rank entries $\rho_n,\rho_{n+1}$ are defined and satisfy $\rho_{n+1}<\rho_n$. Indeed projection of its old tags places the old seeds in the transported lower forest, which at this $c$ is all well-founded. A realization of that finite tag suffices to verify the inequality. It persists along all extensions. A subtree without leaves is impossible by taking a least last ordinal entry among its positive-level nodes. No smaller critical point acquires a core, since forgetting the extra data projects any such subtree to one in the old tree.

## Length of the construction

The same procedure iterates through every stage $\beta\le a$. At a successor use the previous forest in the rank entry. At a limit, at every positive level keep the list of all earlier tags of that level, the previous new tag and its seed measure. In the root argument include the list of all earlier forests as a marker. The indices are individually fixed since all critical points are above $a$. This also keeps the decreasing nature of the sequence of possible critical points with nonempty core, in the sense of inclusion of sets.

For clarity, a uniform rank bound on nodes at $b$ is obtained starting with $\gamma_0(b)=b+\omega^2$, taking

$$
 \gamma_{\xi+1}(b)=\Theta(V_{\gamma_\xi(b)})+\omega^2,\qquad
 \gamma_\delta(b)=\sup_{\xi<\delta}\gamma_\xi(b)+\omega^2
                          \quad(\delta\text{ limit}).
$$

Every bound is below every larger witness critical point, and below $A(b)$, by fact 1 and regularity. The bounds are absolute inside the domains used, since all the prewellorders in question are available there. Thus every lower forest is carried correctly by the trace calculation above. At a limit the formation of tuples at each finite level fits the extra rank margin. All forests through the specified length are sets of bounded rank above $V_\lambda$. In using the marker, take the height bounds above that rank.

Writing $c_\beta$ for the minimum with a nonempty core at stage $\beta$, we have

$$
                      a<c_\beta<\kappa,\qquad
                     c_\xi<c_\beta\quad(\xi<\beta\le a).
$$

At every stage the true low $j$ still produces an entire branch at $\kappa$, so the first-tree argument excludes equality there. The rank argument applies to the refined tags as well, since the projection measures are always retained.

This construction can start with any $a<\kappa$, but the witnesses are then restricted to critical points above $a$. It does not produce a single sequence of length $\kappa+1$ of increasing minima below $\kappa$. For a proposed extension through moved indices one would need a substitute for the trace calculation on the entire list of earlier forests, and bounds on the ranks of lower tags. Simply letting the length run through arbitrary ordinals loses both checks.
