# 45. Ambient rows at the first escaping cut

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

**Working draft for independent audit.** The aim is a contradiction from ZFR. The last step still needs work. Use the colour itself as predicate in the fork structure. No compatibility between a germ of maps and the upper maps is needed.

## 1. Parameters and the separate root calculation

Use [1](01-iterated-cut.md), [3](03-one-step-obstruction.md), [11](11-preserved-local-colors.md) and [42](42-simultaneous-reflection-above-fixed-cofinalities.md). Write $A_m=j_m,\ \lambda=\kappa_\omega(j),\ X=V_{\lambda+1}$, and use the cut $\mu=\Theta_j(X)$ and the system $\mathcal F$ there. Take a limit $\nu>\mu+\omega^2$ and let $T=\Theta_j(V_{\nu+1})$ be the first ordinal not partially surjected onto by $V_{\nu+1}$ by any ordinal-definable function with predicate $j$. Choose a regular $\rho>T$ so large that on every regular cardinal at least $\rho$ the club filter is closed under $\mu$-indexed intersections. See [Goldberg, Theorems 2.20 and 3.3](https://arxiv.org/pdf/2106.05916). Choose an initial ordinal $H>\rho+\omega^2$ above all these ranks. Use the fixed tuple

$$
                      p=(\lambda,\mu,\mathcal F,\nu,T,\rho,H).
$$

Every sufficiently late shift fixes these constants. They are $\mathrm{OD}_j$. With predicate $q_m=A_{m+1}$, any ordinal in this list is allowed as a parameter and $\mathcal F$ is available by 1.

The root height is $D(\eta)=H+\omega^2(\eta+1)$. Use the colour $\Gamma$ of 11 with this height and require that roots fix $p$. The proofs in 11 apply. The colour is defined from any tail of the $A_m$'s and $p$. Consequently sufficiently late shifts are elementary as maps of the class structure with predicate $\Gamma$, by the successor step for expanded elementarity and tail independence. For any given $\eta$ choose a sufficiently late $A_m$ fixing $p,\eta$ and a critical rival $B$ on $V_{D(\eta)}$. Both fix $p,\eta,\Gamma|\eta$, and disagree at every ordinal in $[c_{m,\eta},\mu)$ where $c_{m,\eta}\le\Gamma(\eta)$. Thus

$$
 \text{any ordinal below }\mu\text{ uniquely specified from }p,\eta,\Gamma|\eta
 \text{ in this rank is strictly below }\Gamma(\eta). \tag{1}
$$

This is the only use of the rivals in the argument.

## 2. The expanded fork recursion

Let $\mathfrak M_\xi=(V_\xi,\in,\Gamma|\xi)$, with a binary predicate on ordinals. A true map on a limit height $\xi>H+\omega$ is an elementary selfmap of this **entire set structure**, fixing $p$ and of critical point below $\lambda$. Such maps exist at all these heights by taking sufficiently late shifts fixing the height and applying expanded elementarity to satisfaction. A true map restricts to a true map at any fixed lower limit height above the minimum. The test for a true map at a strictly lower limit height is absolute in larger expanded segments. It uses set satisfaction and the restriction of the predicate to the indicated height. The predicate of the current structure need not be an element of that structure.

Use [rank 27](../rank-forks/27-unbounded-upper-fork.md) with $K=\omega^2$. The recursion at $u$ forms

$$
 B(u)=\sup\{\tau+\omega^2:\text{a fork with upper value }<u
                                   \text{ has upper height }\tau\},
 \qquad G(u)=H+B(u)+K\cdot(u+1).
$$

Stop if the heights are unbounded. The forks are pairs of true maps $d,e$ at limit heights $\sigma,\tau$ respectively, with an input $v$ satisfying

$$
 d|V_\nu=e|V_\nu,\qquad
 \nu<v\le d(v)=w<e(v)=z<T,\qquad G(w)\le\sigma\le\tau .
$$

The upper value is $z$. The recursion through $u$ uses only earlier $G(w)$. We have $G(w)+\omega^2\le G(z)$ for $w<z$. Internal calculations over $\mathfrak M_\tau$ have superscript $\tau$ when needed.

The first global stop is $L+1\le T$. Otherwise take arbitrarily large limit ranks beyond $G(T)$. The direct images of the ordinal $T$ under true maps on any one such rank cannot be determined by the low tags $h|V_\nu\in V_{\nu+1}$. If they were, the argument of [rank 02 §2](../rank-forks/02-separated-pair.md) would apply with predicate $j$. There is no $\mathrm{OD}_j$ cofinal partial map into $T$ from $V_{\nu+1}$ by composing with the uniform smaller partial surjections and coding pairs. Thus the intersection of the direct images is of order type $T$. Indeed, above any given bound repeatedly take the supremum of the next points of all the direct images. Each step stays below $T$ using the indexing, as does the countable supremum since this iteration is ordinal-definable with $j$. This supremum belongs to each image by countable continuity, since preimages of cofinally many points below it are bounded by the supremum itself. A shorter order type contradicts the same cofinality obstruction. A late shift fixing the defining data and rank fixes this intersection and has it included in its own direct image, forcing pointwise fixation of the domain of the increasing enumeration, impossible. Two true maps of the same low tag therefore disagree at some ordinal below $T$, giving a fork. Such high ranks are unbounded, contradicting existence of $B(T)$. The first stop is a successor since set many bounded classes have a common bound.

## 3. Local witnesses

Use [rank 28 §§1–2](../rank-forks/28-all-parameters.md) and [rank 33](../rank-forks/33-local-fork-tower.md). A local witness at upper height $\tau$ is a fork using the calculation in $\mathfrak M_\tau$, with upper value $y<T$ such that $\tau>G^\tau(y)+\omega^2$. Its upper map is external to this structure. For $v\le y$ let $D_v$ denote the lower heights $\alpha>G(v)+\omega^2$ admitting a fork of upper height $\alpha$ and upper value $v$, using the current calculation. Write $f(v)=\operatorname{otp}D_v$ when this class of heights is a set. Put $b(v)=\sup_{w<v}G(w)$.

For any computed $G(u)$, all $G(w)$, $w<u$, and $B(u)$ are correct in any smaller limit segment of height at least $G(u)$, relative to the starting calculation. Every earlier fork has upper height plus $\omega^2$ at most $B(u)<G(u)$, and its lower height is at most its upper height. The graphs, predicates and satisfaction tests all fit. Conversely every fork seen by the smaller calculation is genuine by induction. If the smaller height exceeds $G(u)$, this also gives correctness for $G(u)$. In particular each member of $D_v$ gives another local witness, with the same index computation in its rank.

For a local witness with input $v$ we have

$$
 v=d(v)<e(v)=y,\qquad e[v]\subseteq v,\qquad
 v,y\text{ regular},\qquad e(G(v))=G(y).
$$

If $v<w=d(v)$, take a true map $h$ on $G(v)$ of least critical point among those fixing $v$. Its images under $d,e$ are true maps on $G(w),G(y)$, fixing the indicated arguments and agreeing on $V_\nu$ by bounded restrictions. If $e(h)$ fixes $w$, it fixes the least critical point at that argument, which by transport and the low agreement is its own critical point. Otherwise the two images give a smaller upper value with upper height $G(y)>B(y)$, impossible inside $\mathfrak M_\tau$. The margin needed on the $d$ side follows by transporting availability of the corresponding objects above $G(v)$, as in 27. For $i<v$, $e(i)\le d(i)<v$ by the same smaller-fork exclusion. If $v$ were singular both maps would fix its cofinality, contradicting the image of a cofinal sequence.

By elementarity in the expanded structure $\mathfrak M_\tau$,

$$
 e(D_v)=D_y,\qquad e(f(v))=\alpha=\operatorname{otp}D_y,\qquad
 e(b(v))=b(y).
$$

The source $D_v$ is bounded with its witnesses by $B(v+1)$. The formula defining $D_y$ picks out exactly the earlier heights with the indicated test inside $\mathfrak M_\tau$. Its being a set in that structure follows by elementarity. The local index is $\alpha$. Restrict $d$ to $G(v)$. Then $\tau=\sup_{n<\omega}e^n(G(v))$, since a smaller supremum would be fixed by $e$, above $G(y)+\omega^2$, and restriction gives a member of $D_y$ above $e(B(v+1))$, impossible. Further $b(v)$ is the first ordinal whose ordinary iterates under $e$ are cofinal in $\tau$. Smaller ordinals stay below $b(v)$ using $e[v]\subseteq v$ and the earlier $G$ values, whereas $e(b(v))=b(y)>G(v)$. Also $b(v)<G(v)$ and $\operatorname{cf} b(v)=v$.

Take the least $x<L$ admitting arbitrarily high local indices at heights above $G(L)+\omega^2$. Such an input exists because the unbounded heights of upper value $L$ give local witnesses indexed by their positions. There are only set many possible inputs. For each such input the calculations through $G(x)$, including $D_x$ with its witnesses, are global by $B(x+1)\le B(L)$. Necessarily $f(x)\ge b(x)$, since otherwise every $e(f(x))<b(x)$. If $f(x)>b(x)$, take the member of $D_x$ of index $b(x)$, with input $v<x$. Inside an arbitrarily high witness at input $x$, transport this smaller witness by all ordinary iterates of $e$. The images are local witnesses by the correctness argument, with inputs $e^n(v)<x$ and indices $e^n(b(x))$ cofinal in $\tau$. Some smaller input thus has arbitrarily high indices, impossible. Consequently $f(x)=b(x)$ and $e(b(x))$ is arbitrarily high.

Fix a single $y<T$ with $y=e(x)$ retaining arbitrarily large $e(b(x))$. We have $y>L$, as otherwise the target cut would be globally computed and bounded. Write $b=b(x)$. For this family one has

$$
         e[b]\subseteq b,\quad e(b)\text{ unbounded in the ordinals},
 \quad d(x)=x,\quad d(b)=b,\quad d|\mu=e|\mu .
$$

In each comparison $e$ acts elementarily on a structure with the actual predicate $\Gamma$.

## 4. Ambient rows

For $\operatorname{cf}\Omega\ge\rho$ and any infinite regular $\sigma<T$, let

$$
 R_\Omega(\sigma)=
  \min\{i<\mu:\{\eta<\Omega:\operatorname{cf}\eta=\sigma,\
                                 \Gamma(\eta)=i\}
                         \text{ is stationary in }\Omega\}.
$$

Pull back to a continuous cofinal sequence of regular length $\operatorname{cf}\Omega$. At limit indices cofinalities are preserved. The club filter there is closed under $\mu$-indexed intersections and the stationary set of cofinality $\sigma$ cannot be the union of $\mu$ nonstationary sets. The continuous image of a stationary set is stationary. These are bounded tests at sufficiently high ranks. Let $a(\sigma)$ be the least value recurring for unboundedly many such $\Omega$ in the ordinals and $a_s(\sigma)$ its counterpart below $s$, where it exists.

Ordinals of cofinality $\rho$ are cofinal in $b$. For any $\xi<b$, take $e(b)>b+\rho+\omega$. Then $e(\xi)<b$ and there is an ordinal of cofinality $e(\rho)=\rho$ between $e(\xi)$ and $e(b)$. Pull back. Since $\operatorname{cf}b=x>\mu$, we have $i=a_b(x)<\mu$, and a single $C<b$ such that all relevant $R_\Omega(x)$ for $C\le\Omega<b$ are at least $i$. These computations are available to $d$ from $p,b,x,\Gamma|b$. Thus $d(i)=i=e(i)$, so

$$
 a_{e(b)}(y)=i,\qquad
 \forall \Omega\in[e(C),e(b))\
         [\,\operatorname{cf}\Omega\ge\rho\ \Rightarrow\
                                     R_\Omega(y)\ge i\,].
$$

As every $e(C)<b$ and $e(b)$ is unbounded, we obtain

$$
       \operatorname{cf}\Omega\ge\rho,\qquad \Omega\ge b
                    \quad\Longrightarrow\quad R_\Omega(y)\ge i.       \tag{2}
$$

The equalities $a_{e(b)}(y)=i$ also give $a(y)=i$. In fact for any one such witness the lower bound in (2) applies starting at $e(C)<b$ up through $b$.

## 5. Recovering a high bound at an interior point

Take an arbitrarily high $\Omega>G(L)+\rho\cdot 4$ with $\operatorname{cf}\Omega\ge\rho$ and $R_\Omega(y)=i$. In $\mathfrak M_\Omega$ run the fork recursion through $y$. It computes the true values through $L$. If it succeeds put $z=y$. Otherwise the first failure is at a successor $z+1$, $L\le z<y$, since there are fewer than $\operatorname{cf}\Omega$ many arguments and addition by $K\cdot(y+1)$ cannot exhaust the height. Here $H+\beta=\beta$ for $\beta\ge H\cdot\omega$, with $\Omega$ chosen beyond $H\cdot\omega$. Any first failure is caused by forks of upper value $z$ having heights cofinal in $\Omega$.

On a club of limit $\eta<\Omega$ the same computation gives exactly the same last attained index $z$ and $G(z)$. In the successful case simply pass above all earlier heights and the computed bounds. In the failure case intersect this tail with the club of limit points of the witnessing heights. At such a point every earlier bounded witness remains present and the cofinal witnesses below that point are still visible. Pick such an $\eta>G(z)+\omega$ with $\operatorname{cf}\eta=y,\ \Gamma(\eta)=i$.

Now $y=\operatorname{cf}\eta$, and $w=G^\eta(z)\ge G(L)>b$ is definable from $p,\eta,\Gamma|\eta$ in the root rank. If there is a definable $\Omega'\in[b,\eta)$ of cofinality at least $\rho$ using these same parameters, (1) gives $R_{\Omega'}(y)<i$, contradicting (2). Also if $s\le w$ with $s\ge b$, cofinality greater than $\mu$, and qualifying environments cofinal below it, is so definable, (1) and (2) applied to $a_s(y)$ contradict each other. For $s=b$ use the stronger final observation of §4.

The remaining gap is that $w$ itself has cofinality $\omega$, and the next qualifying ambient ordinal need not be below $\eta$. If there is none between $b$ and $w$, the supremum of qualifying ambient ordinals below $w$ recovers $b$ and gives the second contradiction. If the qualifying ordinals below $w$ have a greatest member, it is at least $b$ and yields the first contradiction. The case of a small cofinality limit of qualifying ordinals strictly above $b$ remains under examination.
