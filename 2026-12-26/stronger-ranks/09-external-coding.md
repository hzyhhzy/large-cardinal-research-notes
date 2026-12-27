# 09. What can and cannot be selected from the stationary family

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

*These are ZF consequences of [07](07-stationary-equations.md) and [08](08-direct-limit.md). The distinction between external coding and internal coding matters.*

## 1. External coding is automatic

For each $Y\in M$ take the least $\xi<\Theta$ such that for every $i<j$ with $a=i(\lambda)>\xi$, $E_{ij}(Y\cap V_a)=Y\cap V_{j(\lambda)}$. Such a bound exists by 08. Let $b$ be the least jump above $\xi$. The triple $(\xi,b,Y\cap V_b)$ determines $Y$. Indeed any two classes with this code agree on arbitrarily high stages by choosing one index at $b$ for the comparison. Thus $M$ injects into $V_\Theta$, externally and without a well-order of $K$. In particular it is strictly smaller than $V_{\Theta+1}$, by Cantor.

There is an even shorter code for $i\in K$. Let $b$ be the least jump strictly above $i(\lambda)$. The pair $(b,i\restriction V_b)$ suffices. All transitions from $b$ preserve $i$ as a predicate. Equality at that cut forces equality on all later cuts.

The sets of valid codes and their membership and evaluation relations can all be tagged into a single $C\subseteq V_\Theta$. An elementary map of $V_\Theta$ preserving this predicate acts on the entire coded structure. On classes its action is the extension by unions over bounded sections. Indeed the bounded membership sections are sets in $V_\Theta$ defined by the code, and hence they transform correctly on a cofinal family of cuts. One may use $C$ among the inputs to a *new* instance of 07. In contrast, 08 excludes $C\in M$ for its own family.

## 2. An external normal ultrafilter on the available classes

Define

$$
 D=\{X\in M:X\subseteq\Theta\ \text{and some tail of }S\text{ is contained in }X\}.
$$

For $X\subseteq\Theta$ in $M$, membership of $b\in S$ in $X$ is constant on a tail. The transitions from sufficiently late cuts preserve $X$ as a predicate and take $b$ to every larger jump. Thus $D$ is an ultrafilter on this Boolean algebra. It contains every club belonging to $M$ by stationarity. It is closed under intersections of families indexed by a set of rank below $\Theta$, by 08 and closedness. For $f$ coded in $M$ regressive on a member of $D$, choose sufficiently late $b<c$ in $S$. The map from $b$ to $c$ preserves $f$ as a predicate and fixes $f(b)<b$, so $f(c)=f(b)$. This is normality for functions in $M$.

For any elementary selfmap $t:V_\Theta\to V_\Theta$ whose graph belongs to $M$, a sufficient condition for $t^+$ to act elementarily on $M$ is $F_t\in D$. All sufficiently late transitions preserve $t$. If $t$ also fixes their endpoints, its restrictions act on the full successor stages and intertwine the transitions. Now apply the directed limit argument of 08. This is a sufficient condition, not an assertion of amenability of $D$.

## 3. The lexicographically smallest critical sequence cannot be realized

Fix a finite tuple of predicates $\vec Y$ in $M$. Write $\mathcal E$ for all nonidentity elementary selfmaps of $(V_\Theta,\in,\vec Y)$. There are such maps, even in $M$, by taking sufficiently late transitions on $V_\Theta$ as in 08. For $t\in\mathcal E$ put $c_n(t)=t^n(\operatorname{crit}(t))$. Recursively define

$$
 c_n=\min\{c_n(t):t\in\mathcal E,\ c_i(t)=c_i\text{ for }i<n\}.
$$

All the finite minima exist by induction. No $t\in\mathcal E$ attains the entire sequence.

Indeed a proposed finite list of values has a witness by an existential second-order formula as in 08. All true finite possibilities are therefore computed correctly by $M$. For every sufficiently late jump $b$, the finite minima computed using elementary selfmaps of $(V_b,\in,\vec Y\cap V_b)$ are exactly the same $c_n$, simultaneously for every $n$. Here and below predicates are cut componentwise. Use the elementary stage map $P_j:V_{b+1}\to M$, with $b=j(\lambda)$ above the supports and above $\sup_n c_n$. Selfmap graphs and the truth class of the lower set sort are elements of $V_{b+1}$, so all these definitions are available there.

Suppose a single $t$ attained all the values. Pick such a $b$ and a limit $\Gamma\in(b,\Theta)$ fixed by $t$, obtained by iterating image and successor and taking the countable supremum. For $T=t\restriction V_\Gamma$ let $T_n=t^n(T)$. Then $\operatorname{crit}(T_n)=c_n$. Every $T_n$ preserves the cut predicates $\vec Y\cap V_\Gamma$. For if $Y\in\vec Y$ then $t(Y\cap V_\Gamma)=Y\cap V_\Gamma$.

For some $n$, $T_n$ fixes $b$. In fact the set of ordinals below $\Gamma$ moved by infinitely many $T_n$ is fixed by $t$, since applying $t$ to the sequence drops its first term. Its minimum, if any, would be fixed by $t$ and consequently by all $T_n$.

Now this $T_n$ fixes $b,\vec Y\cap V_b$ and all $c_i$ for $i<n$. Inside $V_\Gamma$, the next minimum $c_n$ is defined from precisely those data, by using the set $V_{b+1}$ and its truth. There is room for these computations by taking $\Gamma>b+\omega$. Thus $T_n$ must fix $c_n$, contradicting its critical point.

The same local minimum argument at $n=0$ shows that every actual $t$ with least possible critical point moves **all** sufficiently late jumps, even if its graph is outside $M$. In particular the late fixed-set condition in Section 2 is a genuine restriction.

## 4. A limit that must not be silently taken

The finite constraints on $\mathcal E$ given by $c_i(t)=c_i$ for $i<n$ form a decreasing sequence of nonempty sets with empty intersection. No countably complete proper filter on $\mathcal E$ can include all of them. This is different from a failure to select a sequence of representatives. Even a sequence of all the finite witnesses would not itself be one elementary embedding realizing the limiting critical sequence.
