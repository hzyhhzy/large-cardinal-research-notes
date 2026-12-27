# 46. Weak forks and the unachieved row minimum

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is a variation of [45](45-ambient-row-at-the-escape.md). It gives a rigorous obstruction subject to the local witness calculations in that draft. The surviving case is a strict gap in a direct image of ordinals.

## Changes of parameters

Set $\nu=\lambda$ and $T=\mu=\Theta_j(V_{\lambda+1})$ in the expanded construction of 45. Use any $\rho>\mu$ and $H$ as there. Include the common table $\mathcal F$ among the fixed parameters. For the root height use $D(\eta)=H+\omega^2(\eta+1)$ as before, independently of the fork heights.

The calculations through §3 of 45 still apply. The low tags are in $V_{\lambda+1}$, so the intersection proof uses exactly the cut $\mu$. In particular there is a least $x<L<\mu$ with arbitrarily high local indices, $b=b(x)$ has cofinality $x$, and $y>L$, $y<\mu$, can be fixed with arbitrarily large $e(b)$ among witnesses sending $x$ to $y$. The maps are elementary in their expanded structures. For every such sufficiently high witness,

$$
 d(x)=x,\qquad e(x)=y,\qquad d(b)=b,\qquad e[b]\subseteq b .
$$

We now have the stronger statement that the two maps agree on the ordinals below $x$ and disagree throughout $[x,\mu)$. They agree on $V_{\lambda+1}$ by bounded restrictions, and $\mathcal F$ turns agreement at any ordinal below $\mu$ into agreement at all earlier ordinals. The maximum of the two images of any $\alpha<x$ is below $x$ by §3 of 45. Iterating the maximum with a strict increase and taking the countable supremum yields common fixed points cofinal in $x$, giving the first assertion. The different images of $x$ give the second.

## A simplified row and the tail bound

One may use the stationary rows of 45 but they are unnecessary here. For each infinite regular $\sigma<\mu$ use the row of values $\Gamma(\eta)$ at $\operatorname{cf}\eta=\sigma$. Let $a(\sigma)$ be its least value occurring unboundedly in the ordinals. This is well-defined by expanded Replacement over the colours. With $s$ a bound and the indicated positions cofinal below $s$, set

$$
        i_s(\sigma)=\sup_{u<s}
          \min\{\Gamma(\eta):u<\eta<s,\ \operatorname{cf}\eta=\sigma\}.
$$

Use $i=i_b(x)$. Positions of cofinality $x$ are cofinal below $b$. In detail, for each $u<b$, a high witness has $e(u)<b<b+y<e(b)$, so $b+y$ witnesses cofinality $y=e(x)$. Pull back. In $\mathrm{HOD}_j$ there is a cofinal sequence in $b$ of length $x$, namely the earlier $G$'s. As $x<\mu$ and $\mu$ is regular there, we have $i<\mu$. Its definition in the lower expanded rank shows that $d(i)=i$, and transport in the upper structure gives

$$
                           i_{e(b)}(y)=e(i).
$$

Put $j_* = a(y)$. At all sufficiently high witnesses $e(i)\ge j_*$, since lower colours are eventually absent on the row of $y$.

The following constancy would suffice for a contradiction. Suppose all sufficiently large $e(b)$ for the chosen $x,y$ give the same $e(i)$. Take an arbitrarily large $\eta$ of cofinality $y$ with $\Gamma(\eta)=j_*$, and use (1) of 45. The two maps there fix $y=\operatorname{cf}\eta<\mu$, so they agree on every ordinal below $y$, including $x$. Take the genuine shift sufficiently late that it fixes $x$. In the root rank the maps then preserve the computation of $G(x),b$ and $i$, using $\Gamma|\eta$, as soon as $\eta$ is high enough.

Consider all local witnesses with upper heights strictly below $\eta$ at input $x$ and upper value $y$, with their computations of $G(x)$ and $b(x)$ equal to these actual ones. This family is available from the same parameters. All tests on such witnesses are absolute since they involve their own bounded rank with its predicate. Order their outputs by the ordinal $e(b)$, recording the associated $e(i)$. For sufficiently high $\eta$ a final nonempty segment has exactly the constant value in the supposition. Indeed include one witness past the global constancy bound. The unique value which is constant from some attained first coordinate onwards is thus definable, and it is at least $j_*$, contradicting (1). This argument requires neither closure of $\eta$ under the next-witness operation nor actual cofinality of the visible witness heights in $\eta$.

## What constancy excludes

If there is $C<b$ with all the $x$-row values at or above $C$ below $b$ at least $i$, transport to $e(C)<b$. Fix any position of colour $j_*$ on the $y$-row strictly above $b$. Then every witness with $e(b)$ beyond it has $e(i)\le j_*$, giving the prohibited constancy. In particular the liminf cannot be achieved as a tail minimum.

The remaining alternative has

$$
 \operatorname{cf}^V i=\operatorname{cf}^{\mathrm{HOD}_j} i=x,\qquad
                      \sup e[i]\le j_*\le e(i)
$$

for all sufficiently high witnesses. The cofinalities follow from the nondecreasing tail minima along the cofinal $G$ sequence with no terminal value, using regularity of $x$. For the inequality, for each $\zeta<i$ take a tail of the $x$-row on which all values exceed $\zeta$. Its starting point is carried below $b$. Thus $e(\zeta)<j_*$ for **all** $\zeta<i$, as soon as $e(b)$ exceeds the one selected $j_*$ position. The upper inequality is the eventual absence of smaller colours. Unboundedly high $e(b)$ must give $e(i)>j_*$, by the excluded constancy. In particular $i>x$, since $i=x$ would give $e(i)=y$ identically.

## A bound on parameters below the first split

Whenever $\zeta<b$ is an ordinal available with the same images under $d,e$, its colour is below $x$. This follows from expanded elementarity, since $d(\Gamma(\zeta))=e(\Gamma(\zeta))$. For instance

$$
                  \Gamma(G(v))<x \qquad (v<x).
$$

There is also a lower bound $v<\Gamma(G(v))$ if $v$ is recovered inside the root rank at $G(v)$. The computation through $B(v)$ and the earlier heights is correct at this rank, and at $G(v)$ the value itself can be recognized by using the ambient ordinal for the explicit arithmetic expression. More precisely among $u$ with all earlier $G$'s computed and with $B(u)$ bounded in $\mathfrak M_{G(v)}$, take the one for which $H+B(u)+\omega^2(u+1)=G(v)$. This is $v$ and is unique by strict growth. Thus (1) of 45 supplies the lower bound. In contrast, a colour selected by a condition explicitly using $x$ need not have the same image under the two maps. This is why the tail minima in the preceding section are not thereby bounded by $x$.
