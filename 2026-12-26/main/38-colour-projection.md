# A first unbounded fork for the Reinhardt colour

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is a proposed ZFR version of [rank 27](../rank-forks/27-unbounded-upper-fork.md), [rank 28](../rank-forks/28-all-parameters.md) and [37](37-frozen-fork.md). It is conditional on the iteration and the local nondefinability facts in [Reinhardt 01](../reinhardt/01-iterated-cut.md), [03](../reinhardt/03-one-step-obstruction.md) and [11](../reinhardt/11-preserved-local-colors.md). It does not assume rank Berkeley. The upper map carries one additional colour value. The lower map only has to carry the open prefix.

## 1. Recursion

Use $\lambda,\mu,\mathcal F,A_n$ of Reinhardt 11. Fix a limit $\nu>\mu+\omega$ and a much larger ordinal $H$ as additional constants. These and the three earlier constants form $p$. In the following $\mathcal H_y$ consists of elementary selfmaps of $V_{G(y)}$ of critical point below $\lambda$ fixing $p,y,\Gamma|y$. Use limit domain heights throughout. We specify $G,\Gamma$ in tandem.

A fork with upper value $z$ consists of elementary selfmaps $d,e$ on $V_\sigma,V_\tau$ respectively, of critical point below $\lambda$, fixing $p$, agreeing on $V_\nu$, and an input $x$ with

$$
 \nu<x\le d(x)=w<e(x)=z,\quad G(w)\le\sigma\le\tau,\quad
 d(\Gamma|x)=\Gamma|w,\quad e(\Gamma|(x+1))=\Gamma|(z+1).
$$

Thus deciding a fork with $z<y$ uses only $G,\Gamma$ below $y$. If its possible upper heights and those for all smaller upper values are jointly bounded, put

$$
  B(y)=\sup\{\tau+\omega^2:\text{a fork has upper value }<y\},
  \quad G(y)=H+B(y)+\omega^2(y+1).
$$

If unbounded, stop before assigning $G(y)$. Give $\Gamma$ value zero at $y\le\nu$. At other assigned $y$ form the disagreement colour of Reinhardt 11, using this new $G(y)$ as height and requiring the rivals to fix $p$. The families used to find a least disagreement at $y$ do not name $\Gamma$ or require preservation of earlier colours. Use zero defaults at missing bounded tests, and use the eventual tail as in 11. One can define the recursion to reserve a dummy value after stopping.

### Checks on the recursion

All parameters used for $G,\Gamma$ are definable from $j$ and ordinals. The limsup is $<\mu$ by regularity in $\mathrm{HOD}_j$ from 11. The recursion using the tail from $A_n$ gives the identical partial classes by induction, since removing finitely many terms does not change the limsup. A true shift fixing all constants therefore transports these classes for the expanded elementary step. Sufficiently late shifts fix $y$, its assigned height and all constants. The rival argument at that height allows arbitrary ordinal parameters, and $\mathcal F$ is available from the next shift.

We have $G(u)+\omega^2\le G(y)$ for $u<y$. Inside $V_\sigma$ for limit $\sigma\ge G(y)$, given $\Gamma|y$, the recursion computes $B(u)$ for $u\le y$ and $G(u)$ for $u<y$ correctly. As in rank 27 §3 all witnesses needed for $B(u)$ are inside with margin and each internal fork is genuine. This only uses the open segment of the colour predicate. $G(y)$ itself is computed when $\sigma>G(y)$.

The rival $D$ and the true shift preserve $\Gamma|y$. Indeed for $y>\nu$, $\zeta=H+B(y)+\omega^2y$ is the largest multiple of $\omega^2$ below $G(y)$. The height $\zeta+\omega$ is fixed, and above every $G(u)$ for $u<y$. As in 11, $D$ sends the sequence of restrictions of the true shifts after $A_n$ at that height to its shift by left distributivity. Compute earlier colours by first computing each $G(u)$ from the preceding colour prefix. The correctness argument above applies at each step and the eventually correct tail tests suffice. The entire table for $u<y$ fits in the remaining rank margin. This proves object preservation. In particular $\mathcal H_y$ contains late shifts and their rivals. Some member moves $\Gamma(y)$ by the common-surjection argument of 25, choosing a late shift fixing the colour and a rival differing at a coordinate at most the colour.

## 2. First unbounded upper value

Put $X'=V_{\nu+1}$, $\theta=\Theta_j(X')$. Suppose all stages through $\theta$ were reached. Fix any high limit $T>G(\theta)+\omega^2$. Use all elementary selfmaps of $V_T$ of critical point below $\lambda$ fixing $p,\theta,\Gamma|\theta$. They include sufficiently late true shifts restricted to this height. If the restriction to $V_\nu$ determined the pointwise image of $\theta$, all such images would be indexed by a partial $\mathrm{OD}_j$ map on $X'$. There is no $\mathrm{OD}_j$ cofinal partial map on $X'$ into $\theta$, by composing with the uniform canonical smaller partial surjections and coding pairs. Their codes can be chosen by least ordinal definitions in bounded structures with the predicate. As in [rank 02 §2](../rank-forks/02-separated-pair.md), the intersection of the images is unbounded and has order type $\theta$: iterate the simultaneous next-point bound countably many times, using the same noncofinality at the limit and closure of the images under countable increasing suprema below $\theta$.

This intersection is fixed by a sufficiently late shift. It is defined from $T,p,\theta,\Gamma|\theta$ and is contained in the pointwise image of that very shift. The increasing enumeration consequently has domain $\theta$ fixed pointwise, which is impossible. Thus at $T$ two maps of the same low tag disagree below $\theta$, giving a fork with upper value below $\theta$. The input exceeds $\nu$ by agreement and fixation of $\nu$. This works for arbitrarily high $T$, precluding $B(\theta)$. Hence the first stopping point is $L+1\le\theta$ for some $L$, since an initial union of a set of bounded classes of ordinals is bounded. Upper heights at value $L$ are unbounded.

## 3. Consequences for each high fork

For $y\le L$, let $D_y$ be the upper heights at value $y$ exceeding $G(y)+\omega^2$, and let $m(y)$ be the least critical point in $\mathcal H_y$ for $y>\nu$. At any $\tau\in D_y$ the arguments of rank 27 apply with the following checks.

* If $x<w$, transporting a least-critical-point $h\in\mathcal H_x$ gives $q=d(h)\in\mathcal H_w$ and $r=e(h)\in\mathcal H_y$. The heights are correct by the preceding recursion. The graphs agree on $V_\nu$. If $r(w)=w$ it fixes the least critical point of $\mathcal H_w$, its own critical point. Otherwise $(q,r,w)$ is a new fork with upper value $r(w)<y$ and upper height $G(y)>B(y)$. The extra colour at $w$ is correctly sent because $r$ preserves the open prefix through $y$ and $w<y$.
* Thus $x=w$. For $i<x$ one has $e(i)\le d(i)<x$ by the same smaller-fork exclusion at $i$ (agreement is already given for $i\le\nu$). Thus $x,y$ are regular by the cofinal-map argument. Equality below $x$ is not needed here. For every $h\in\mathcal H_x$ one has $e(h)(x)=x$: use the pair $d\cdot h,e(h)$ as in 25. Restrict $d$ to height $G(x)$ henceforth, using correctness and $d(x)=x$ if its original height was larger. By applying the fixed-point conclusion to a least-critical-point map one gets $\operatorname{crit}(d)=\operatorname{crit}(e)=m(x)$ and $e(m(x))=m(y)$ as in rank 27.
* For $\gamma=\Gamma(x)$, $e(h)$ fixes $\gamma$, hence so does $d\cdot h$ on the low segment. If $d(\gamma)=\gamma$ then all $h\in\mathcal H_x$ fix $\gamma$, contrary to §1. In particular

$$
                    \gamma<d(\gamma)=e(\gamma)=\Gamma(y).
$$

## 4. Freezing

For the $\alpha$-th member of $D_L$ the argument of rank 28 gives

$$
                e(D_x)=D_L\cap\tau,\qquad e(\operatorname{otp}D_x)=\alpha .
$$

In particular $\Gamma|(L+1)$ is in the range, exactly the extra information needed to define this initial segment of $D_L$. Here we use the open prefix for the height computations and the closed prefix to check the upper witness condition. This also proves the fullness assertion of 28: the good-parameter sets used in its §4 are now ordinal definable with the additional set parameters $p,\Gamma|(L+1)$, which already have preimages for every witness. They do not need the predicate $j$ because the earlier height and fork tables use only the supplied prefix.

Use the argument of [37](37-frozen-fork.md) to keep

$$
       t=e(d)\in\mathcal H_L,\qquad
       W=e(\{A\subseteq x:x\in e(A)\})
$$

fixed, with arbitrary additional range requirements at arbitrarily high witnesses. Only the elementary set-colouring argument and the ultrafilter conclusions are needed. The factorization $t|L=R\circ J_W$ in 37 is not being asserted here, since ordinal agreement of $d,e$ below $x$ has not been used. However all $u\in\mathcal H_L$ have $\operatorname{Fix}_L(u)\in W$, and $(m|L)_*W=U_t$ at $C=m(L)$. Put $\beta=\Gamma(L)$. Then

$$
   t(\beta)>\beta,\qquad
   (\Gamma|L)_*W=\{A\subseteq\mu:\beta\in t(A)\}=:U.
$$

Indeed $e(\gamma)=\beta=d(\gamma)$ so $t(\beta)=e(\beta)>\beta$. For any $A\subseteq\mu$ take a retained witness with $A=e(\bar A)=d(\bar A)$. The seed test gives $(\Gamma|L)^{-1}(A)\in W$ iff $\gamma\in A$ iff $\beta\in t(A)$. Consequently every $u\in\mathcal H_L$ satisfies

$$
                \operatorname{Fix}_\mu(u)\in U,\qquad
                (t\cdot u)(\beta)=\beta .
$$

The first assertion follows by applying $\Gamma$ to fixed points below $L$, the second by the seed test. The ultrafilter $U$ is nonprincipal: if concentrated at $\rho$, it forces $t(\rho)=\rho$, whereas the seed condition then gives $\beta=\rho$.
