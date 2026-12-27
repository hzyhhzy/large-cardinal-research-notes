# Uniform bounds in the virtual fork argument

This is an unfinished variation on [virtual forks](virtual-fork.zh-CN.md). Use the same maps $t_i$ and labels $y=t_i\restriction V_\nu$. Write $k$ for the regular lower endpoint. The aim is to retain $e[k]\subseteq k$ when minimizing $L=e(k)$.

For a label $y$, require a single function $f:k\to k$ such that, for every $b,\gamma<k$, some witness $t_i$ with $i>\gamma$ has label $y$ and satisfies

$$
\forall j<b\quad t_i(j)<f(j).
$$

A genuine high embedding fixing $k$ supplies this function by taking its pointwise successor on $k$ and restricting the embedding at arbitrarily large fixed indices $i<k$.

The condition is closed under the label operation $v\star y$. Given bounds $g,f$ for $v,y$, first choose $t_i$ realizing the required bounds for $y$. Then take a witness $d_\ell$ for $v$ with $\ell>i$ and with bounds from $g$ on a segment containing every $t_i(j)$ for $j<b$. Regularity of $k$ provides that segment. By increasing $g$ to a nondecreasing bound, the inequalities

$$
d_\ell(t_i)(j)\le d_\ell(t_i)(d_\ell(j))
 =d_\ell(t_i(j))<g(t_i(j))\le g(f(j))
$$

give the required bound. The new index $d_\ell(i)$ is at least $i$.

If $e[k]\subseteq k$, then $e(f)[k]\subseteq k$ by enlarging $f$ to a nondecreasing bound and using cofinality of $e[k]$ in $k$. In the transported condition at $L$, take $b=k$ and $\gamma=k$. This gives a high witness $u$ with $u[k]\subseteq k$. That addresses one obstruction in the original argument.

**Missing step.** Let $c$ be the least critical point among the uniformly bounded labels. If $u(k)=k$, one would like $u$ to recover $e(c)$ by restricting the definition to indices below $k$. A bound on the restricted family need not extend to all indices below $L$. The single ordinal cutoff used for ordinary cofinal occurrence in the original argument has no justification for this quantified condition.

A weaker test allows a separate bound for each input $j$ on a cofinal set of indices. Any finite list of inputs reduces to its largest entry by monotonicity. Such tests do not suffice to produce one $u$ satisfying the simultaneous inequalities above. I do not know a replacement that proves both requirements.
