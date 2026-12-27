# 11. Local disagreements preserved by every square root

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work in ZFR as in [1](01-iterated-cut.md). The aim is to refute the theory. The argument below is a necessary condition, **not a contradiction**. It uses the [stationarity obstruction](03-one-step-obstruction.md) and the elementary maps, iteration and eventual fixation of [Schlutzenberg, §3](https://arxiv.org/pdf/2002.01215).

## 1. A class of local colors

Write $A_m=j_m,\ q_m=A_{m+1}=A_m\cdot A_m,\ \lambda=\kappa_\omega(j),\ X=V_{\lambda+1}$. By note 1, the cut

$$
  \mu=\Theta_j(X)=\Theta_{A_m}(X)=\Theta_P(X),\qquad P=M_\omega,
$$

is fixed by every $A_m$ and regular in $\mathrm{HOD}_j$. Here the cut is the least ordinal which is not the image of a partial ordinal-definable surjection from $X$, allowing the indicated predicate. Write $\mathcal F=\langle F_b:b<\mu\rangle$ for the canonical system of $\mathrm{OD}_P$ partial surjections $X\rightharpoonup b$ of note 1. All $A_m$ preserve $P$ as a predicate and fix $\mathcal F$ as an object. The predicate $P$ is computable from every tail $A_m$. Put $u_m=A_m\restriction V_\lambda\in X$.

For **every ordinal** $\eta$ use the height

$$
   G(\eta)=\mu+\omega^2\cdot(\eta+1).
$$

The margin between consecutive heights is sufficient for the local calculation with satisfaction relations. Define $W_{m,\eta}$ to consist of the elementary selfmaps $B$ of $V_{G(\eta)}$ such that

$$
 B(\lambda)=\lambda,\quad B(\mu)=\mu,\quad B(\eta)=\eta,\quad
 B(\mathcal F)=\mathcal F,\quad B\restriction V_\lambda=u_m,\quad
 B\cdot B=q_m\restriction V_{G(\eta)} .
$$

All these tests concern sets. Here self-application is the union of images of the bounded restrictions. As always, $A_m$ denotes the global map, not its restriction.

Whenever $A_m(\eta)=\eta$, the restriction of $A_m$ belongs to $W_{m,\eta}$. In that case this set has a least disagreement ordinal below $\mu$:

$$
 c_{m,\eta}=\min\{\xi<\mu:\exists B,D\in W_{m,\eta}\quad B(\xi)\ne D(\xi)\}.
$$

Indeed, if all these maps agreed on $\mu$, the graph $A_m\restriction\mu$ would be definable with $q_m,u_m$ and ordinal parameters. The restriction of $q_m$ and the object $\mathcal F$ are available from those parameters. This contradicts note 3 applied to $(V,A_m)$. Use the default $c_{m,\eta}=0$ when the set defining a minimum is empty. For every fixed $\eta$ the genuine case holds for all sufficiently large $m$.

Given $\eta$, define the color

$$
             \Gamma(\eta)=\limsup_{m\to\infty} c_{m,\eta}<\mu .
$$

The strict bound follows from regularity in $\mathrm{HOD}_j$, as the sequence of ordinals is definable there using $\eta$. In fact from any $m$ with $A_m(\eta)=\eta$ onward one has

$$
        c_{m+1,\eta}=A_m(c_{m,\eta}).
$$

This follows by applying $A_m$ to the defining set calculation, since $A_m(u_m)=u_{m+1}$ and $A_m(q_m\restriction V_{G(\eta)})=q_{m+1}\restriction V_{G(\eta)}$. Also $q_m$ fixes $\eta$. Thus the limsup is an eventual nondecreasing supremum. The definition of $\Gamma$ needs only the tail starting at any chosen $q_m$, with $\mathcal F,\lambda,\mu$, even when earlier $c$ values cannot be computed from this data.

## 2. A strong preservation property

Fix $\eta,m$ with $A_m(\eta)=\eta$ and choose $B\in W_{m,\eta}$ disagreeing with $A=A_m$ at $c=c_{m,\eta}$. For all $b<\mu$,

$$
         A(b)=B(b) \quad\Longleftrightarrow\quad b<c .
         \tag{1}
$$

For if the two maps agree at $b$, their common low action on $X$ and the surjection $F_b$ force agreement on every smaller ordinal. Agreement on $X$ follows by writing each $Y\subseteq V_\lambda$ as the union of the bounded restrictions in the action formula. Moreover $A[c]=B[c]\subseteq c$, where the brackets mean pointwise image. In fact for $\xi<c$, write $x=A(\xi)=B(\xi)$. If $x\ge c$, the common square gives $A(x)=q_m(x)=B(x)$, contradicting (1). The ordinal $c$ is a limit of cofinality greater than $\omega$, since a discontinuity between maps agreeing below $c$ cannot occur at a successor or a countable-cofinality ordinal.

Both maps preserve $\Gamma\restriction\eta$ as an object. To see this for $B$, note that

$$
       B\cdot A_n=A_{n+1}\restriction V_{G(\eta)} \qquad(n>m)
$$

where the right argument of application is restricted to this same rank. For $n=m+1$ this is left distributivity applied to $B\cdot(B\cdot B)$, and induction gives the rest. Thus for $\theta<\eta$ and all large $n$ fixing $\theta$ under $A_n$,

$$
 B(A_n\restriction V_{G(\theta)})=A_{n+1}\restriction V_{G(B(\theta))}.
$$

The same assertion applies to $u_n$ and $q_n$. For a fully set-sized verification, restrict the whole $q_n$ sequence, $n>m$, to segments $V_{G(\theta)}$ for this one $\theta$, starting sufficiently late that $A_n$ fixes $\theta$; the sequence is a set of rank $<G(\eta)$. In fact the calculation on this sequence alone proves that $B$ sends the color at $\theta$ to the color at $B(\theta)$.

For preservation of the **whole** function rather than just its values on the range, proceed as follows. Since $G(\eta)$ leaves a final interval of order type $\omega^2$, the common smaller limit rank $H=\mu+\omega^2\cdot\eta+\omega$ is below $G(\eta)$, is fixed by both maps, and is above all $G(\theta)$ with $\theta<\eta$. All $A_n$ with $n\ge m$ fix $H$. The sequence of bounded graphs $A_n\restriction V_H$ for $n>m$ goes under $B$ to the sequence shifted forward by one. Computing every local $W_{n,\theta}$, and then the limsup using this tail, is absolute in the domain with the available rank margin. Deleting a finite beginning of the tail does not affect the answer. Hence

$$
             B(\Gamma\restriction\eta)=A(\Gamma\restriction\eta)
                          =\Gamma\restriction\eta.
$$

The margin at $\eta=0$ is harmless.

Consequently every ordinal $z<\mu$ uniquely specified in $V_{G(\eta)}$ from $\eta,\lambda,\mu,\mathcal F,\Gamma\restriction\eta$ and any further individually fixed inputs is below $c\le\Gamma(\eta)$. Inputs merely having the **same images** under $B,A$ also suffice, by elementarity and (1). Examples are any finite list from $X$ or below $c$. A further consequence is

$$
 \theta<\eta,\quad B(\theta)=A(\theta)
                 \quad\Longrightarrow\quad \Gamma(\theta)<c .
 \tag{2}
$$

Equivalently every occurrence below $\eta$ of a color at least $c$ is a discontinuity between the two ordinal actions.

## 3. The low-color cofinality obstruction

Let $\tau>\mu$ be regular, and let $d$ be the least color occurring unboundedly often on $\tau$. There is a $b<\tau$ past which all colors are at least $d$, using regularity and the bounds on the first $d$ colors. Consider any $\eta>b+1$ of color $d$. Such ordinals are unbounded in $\tau$.

First $\eta$ is a limit. Otherwise the predecessor's color is definable by section 2 and is at least $d$. At this limit one must have

$$
               \liminf_{\theta\to\eta}\Gamma(\theta)=\mu .
$$

Indeed a smaller value would be at least $d$ and definable over the stipulated rank from $\Gamma\restriction\eta$ and $\mu,\eta$. Thus the earlier colors eventually exceed every prescribed $i<\mu$. In particular

$$
        \operatorname{cf}^{\mathrm{HOD}_j}\eta=\mu,\qquad
        \operatorname{cf}^{V}\eta=\operatorname{cf}^{V}\mu .
$$

For the proof use the nondecreasing sequence $i\mapsto\sup\{\theta+1:\theta<\eta,\ \Gamma(\theta)\le i\}$, always below $\eta$ and cofinal. Conversely a cofinal sequence of length less than the cofinality of $\mu$ would give a bounded collection of colors cofinal in $\mu$. The argument internal to $\mathrm{HOD}_j$ also works with $\mathrm{HOD}_{q_m}$ for every finite $m$. Moreover $\operatorname{cf}^V\eta=\omega$. If larger, the common fixed points of $A,B$ are cofinal in $\eta$ by taking the supremum after countably many joint increases, contrary to (2) above $b$. Therefore $\operatorname{cf}^V\mu=\omega$ here as well.

## 4. A stronger form at small initial domains

For any $\theta$, all $c_{n,\theta}$ from a sufficiently late stage are obtained by the ordinary finite orbit of one ordinal under a single $A_m$. This follows from the repeated application identity $A_{m+r}\circ A_m^r=A_m^{r+1}$. Thus $\Gamma(\theta)$ is either a fixed value of the tail or a strictly increasing countable supremum. In the fixed case $c=c_{m,\theta}$ for all sufficiently late $m$, $A_m(c)=c$, and (1) gives $B(c)>c$. Then $c$ is regular. Otherwise take a cofinal map $f:\xi\to c$ with $\xi=\operatorname{cf}(c)<c$. We have $A_m(\xi)=B(\xi)=\xi$, so the values of $B(f)$ at the cofinal subset $B[\xi]$ are cofinal in $B(c)$. They are all below $c$, impossible.

The argument deliberately does not assume every closure point of a map on a large regular cardinal is fixed. Only the closure points of countable cofinality have that automatic property. The remaining obstruction is the possible regular first split, or the increasing limit of first splits, at a position whose internal cofinality is $\mu$.
