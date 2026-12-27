# One stationary set with no reflection at any proper uncountable-cofinality point

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This sharpens [18](18-no-common-reflection.md) and [19](19-i0-nonreflection.md). The I0 argument is independent of the Berkeley conjectures and the determinacy manuscript. The HOD in the statement is always taken **before** adjoining the low code. All cofinalities and all assertions about stationarity below refer to the indicated model.

## 1. Two settings

* **I0.** Use [19](19-i0-nonreflection.md), with $M=L(V_{\lambda+1})$, $H=\mathrm{HOD}^M$, $\theta=\Theta^M$, $d=\lambda$, $a=J|V_\lambda$ and $R=\mathrm{HOD}_a^M$. Let $T$ be any transitive inner model of ZF with $R\subseteq T\subseteq M$, including $R$ and $M$ themselves.
* **Rank Berkeley.** In ZF suppose $d$ is the least rank Berkeley cardinal. For each limit $b>d$, put $B=V_b$, $X=V_{b+1}$ and let $\theta$ be the first ordinal which is not an OD partial surjective image of $X$. Let $H=\mathrm{HOD}$. There is $a\in X$ such that the statement holds with $R=\mathrm{HOD}_a$ and every ZF inner model $T$ between $R$ and $\mathrm{HOD}_z$ for any $z\in X$ with $a\in\mathrm{OD}_z$. Here and throughout, a subscript on HOD allows the parameter **as a whole**. No assertion of regularity of $\theta$ in the ambient rank Berkeley universe is intended.

**Theorem.** $d$ is regular uncountable in $H$. The same set

$$
           A=\{\alpha<\theta:\operatorname{cf}^{H}(\alpha)=d\}
$$

is stationary in $H$ and $T$. In $T$ every member of $A$ has countable cofinality. For every $\beta<\theta$ with $\operatorname{cf}^T(\beta)>\omega$ there exists in $R$ a club in $\beta$ disjoint from $A$. Thus a *single* stationary set fails to reflect everywhere. Its definition requires no choice of an embedding.

## 2. Shift facts needed

Write $e_n$ for the proper finite I0 shifts of [19](19-i0-nonreflection.md), or for the maps $q_n=u^n(u|V_Z)$ of [rank 06 §§2,5](../rank-forks/06-cofinal-indiscernibles.md), taken high enough. These act in the ambient structure, and need not belong to $T$. We use the following properties.

1. They fix $d,\theta$. Their critical points $c_n$ increase to $d$ and $e_n(c_{n+k})=c_{n+k+1}$ for all $k<\omega$. In the rank case the orbit has supremum $d$ by the bound on counterexamples to rank Berkeleyness below $d$ in rank 06 §5. In either case every ordinal below $\theta$ is eventually fixed by all the shifts.
2. $\langle c_n:n<\omega\rangle\in R$. If $\beta<\theta$ and $e_n(\beta)=\beta$, then $e_n|\beta\in R$. This is the bounded reconstruction by the OD partial surjections of [18 §2](18-no-common-reflection.md) or [19 §2](19-i0-nonreflection.md).
3. The shifts fix as a single object the canonical HOD table $F$ which, for each limit $\alpha<\theta$, gives an increasing cofinal sequence $f_\alpha:\operatorname{cf}^H(\alpha)\to\alpha$. They also fix the table of these cofinalities. In the I0 setting the tables are definable in $M$ from $\theta$. In the rank setting include both OD tables in the fixed markers **before** choosing $u$. In particular $e_n$ fixes $f_\alpha$ as an object whenever it fixes $\alpha$.

In both settings $\theta>d$ is regular in $H$ and every club of $\theta$ in $T$ contains one in $H$, by [18 §1](18-no-common-reflection.md) or [19 §1](19-i0-nonreflection.md).

## 3. Proof and the club

If $\operatorname{cf}^H(d)=\tau<d$, take $n$ with $\tau<c_n$. Then $e_n$ fixes $f_d$ and fixes $\tau$ pointwise, so fixes the range of $f_d$ pointwise. This is impossible since $e_n$ has no fixed point in $[c_n,d)$, as witnessed by the orbit of $c_n$. Thus $d$ is regular in $H$. Now $A$ is stationary in $H$ by regularity of $\theta$ and $d$ there, hence in $T$ by the club comparison. For $\alpha\in A$, the sequence $\langle f_\alpha(c_n):n<\omega\rangle$ in $R$ is cofinal in $\alpha$.

Fix $\beta$ as in the theorem and take just **one** $n$ with $e_n(\beta)=\beta$. In $R$ form the club

$$
    C=\{\gamma<\beta:\gamma\text{ is a nonzero limit and }e_n[\gamma]\subseteq\gamma\}.
$$

It is unbounded by iterating the increasing map $\xi\mapsto e_n(\xi)+1$ countably often from any starting point below $\beta$. Since $\operatorname{cf}^R(\beta)>\omega$, its set of nonzero limit points $\operatorname{acc}C$ is also club.

If $\alpha\in A\cap\operatorname{acc}C$, then $e_n[\alpha]\subseteq\alpha$. Since $\alpha$ has an actual countable cofinal sequence in the domain of the shift and $\omega<c_n$, $e_n(\alpha)=\alpha$. Hence $e_n(f_\alpha)=f_\alpha$ and

$$
        e_n(f_\alpha(c_{n+k}))=f_\alpha(c_{n+k+1})\quad(k<\omega).
$$

No point of $C$ lies strictly between $f_\alpha(c_n)$ and $\alpha$, contradicting accumulation. This proves the theorem.

## 4. What changed

For every $\beta<\theta$ of $H$-cofinality strictly above $d$, the set $A\cap\beta$ was stationary in $H$. Indeed an increasing continuous sequence in an arbitrary club of $\beta$ of length $d$ has supremum in the club and of cofinality $d$. All these instances at points of uncountable $T$-cofinality disappear in $T$. At $\theta$ stationarity survives. The latter distinction uses the comparison of clubs, not merely the change of cofinalities.

This is a constraint on possible inner models of the hypotheses. It would yield a contradiction if one could independently force reflection of this stationary set **in the same model**. Reflection in a larger model that destroys its stationarity does not suffice.
