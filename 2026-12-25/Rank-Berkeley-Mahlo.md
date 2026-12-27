# Weakly Mahlo cardinals above a rank Berkeley cardinal

[Research notes](README.md) · [Main result in ZF](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)

This note gives an affirmative answer in ZF to [Question 5.2 in Goldberg, *Measurable cardinals and choiceless axioms*](https://arxiv.org/pdf/2106.05916#page=26). The existence of a rank Berkeley cardinal remains open here.

**Theorem.** Suppose $\lambda$ is rank Berkeley. For every ordinal $a$ there is a regular cardinal $\kappa>\max(a,\lambda)$ such that the regular cardinals below $\kappa$ form a stationary subset of $\kappa$. In particular there is a proper class of weakly Mahlo cardinals.

The ordinary Berkeley condition concerns all transitive sets containing the cardinal. Following [Goldberg, §2.2](https://arxiv.org/pdf/2106.05916#page=5), a nonzero cardinal $\lambda$ is **rank Berkeley** if whenever $\alpha<\lambda\le\beta$, there is an elementary embedding of $(V_\beta,\in)$ into itself whose least moved ordinal is strictly between $\alpha$ and $\lambda$. We use the usual order topology definition of a club in a regular uncountable cardinal. All embeddings used below are sets. Being elementary between two specified set structures is first-order expressible via the satisfaction relation for sets.

The key step is to minimize the **larger image** where two embeddings disagree. The two domains can have different heights. Each must have enough space above its own image, with no extra room required relative to the other image.

## 1. Two elementary facts

**Finite parameters.** Arbitrarily high rank segments admit elementary self-embeddings of critical point below $\lambda$ fixing any prescribed finite list of ordinals. In particular, for any ordinal $\gamma>\lambda$, there is such a map on $V_\gamma$ fixing any finite set of ordinals below $\gamma$.

To see this, code the list by an ordinal $\zeta$ using definable ordinal pairing. One can order pairs by maximum coordinate and then lexicographically, and use the order type of the predecessors of each pair. Take an uncountable initial ordinal $\chi$ arbitrarily far above the code and its coordinates, and put

$$
b=\chi+\omega\cdot(\zeta+1).
$$

In $V_{b+1}$ the largest ordinal is $b$, and the largest infinite initial ordinal strictly below $b$ is $\chi$. These calculations are correct there. All bijections between ordinals below the limit $b$ fit, and the final interval has cardinality less than $\chi$. The interval $[\chi,b)$ recovers $\zeta$ by its order type. Thus a rank Berkeley witness on $V_{b+1}$ fixes the entire list. To obtain the assertion about $V_\gamma$, include $\gamma$ in the list and restrict. We may take $\chi$ large enough for all the coding computations, which are set-sized calculations on well-orders.

**Unbounded images.** Fix a limit ordinal $\nu>\max(a,\lambda)$. Consider the class of elementary maps $j:V_\chi\to V_\chi$ where $\chi>\nu$ is an infinite initial ordinal, $\operatorname{crit}(j)<\lambda$, and $j$ fixes both $\lambda$ and $\nu$. There is an ordinal $x$ such that the possible values of $j(x)$, restricted as usual to maps having $x$ in their domain, are unbounded in the ordinals.

Suppose otherwise. Starting at $b_0=\nu+1$, recursively form a strictly increasing sequence of length $\lambda+1$. At each successor stage take the least ordinal strictly above both $b_i$ and all possible values of $j(b_i)$ in this class. At limit stages take suprema. The entire sequence is uniquely first-order definable from $\nu,\lambda$. By the reflection principle for a finite list of formulas, choose a rank segment $V_\xi$ containing and correctly identifying the sequence. Take a map $j$ of our class with domain high enough above $\xi$ fixing $\xi$ as well, by the finite parameters argument. It fixes the sequence, since the sequence is uniquely specified inside the fixed structure $V_\xi$. But if $c=\operatorname{crit}(j)$, then

$$
j(b_c)=b_{j(c)}\ge b_{c+1}>j(b_c).
$$

This proves the claim.

The restrictions $j\restriction V_\nu$ belong to a single set, since $j(\nu)=\nu$. Consequently two maps as above agree on $V_\nu$ and disagree at $x$. Otherwise each realized restriction would determine a unique value at $x$, and Replacement would bound all these values. No choice of representatives is needed. Since the maps agree below $\nu$ and fix $\nu$, we have $x>\nu$.

## 2. The first possible upper image

For each ordinal $y$ let

$$
G(y)=\omega^2\cdot(y+2).
$$

In particular $G(y)\ge y+\omega^2$, and $G(y)+\omega^2\le G(z)$ if $y<z$. If $y$ is infinite and belongs to a larger initial ordinal $\chi$, then $G(y)<\chi$.

Consider elementary maps

$$
d:V_\sigma\longrightarrow V_\sigma,\qquad
e:V_\tau\longrightarrow V_\tau
$$

with critical points below $\lambda$, fixing $\lambda,\nu$ and agreeing on $V_\nu$. The heights here are arbitrary ordinals. Among all such pairs and $x$ satisfying

$$
\nu<x\le d(x)=\kappa<e(x)=L,\qquad G(\kappa)\le\sigma,\qquad G(L)\le\tau,\tag{1}
$$

choose a witness with least possible $L$. Section 1 gives a candidate. Existence of a minimum uses only the well-ordering of the ordinals below any one candidate.

**Claim 1.** $x=\kappa$.

Suppose $x<\kappa$. For $y>\nu$ let $m(y)$ be the least critical point below $\lambda$ of an elementary self-embedding of $V_{G(y)}$ fixing $\lambda,\nu,y$. The finite parameters argument shows that it exists. Let $t$ attain $m(x)$.

All maps on $V_{G(x)}$ and the satisfaction calculation for that rank segment fit in both domains in (1). Both domains therefore compute $m(x)$ correctly. Putting $q=d(t)$ and $p=e(t)$ gives elementary self-embeddings on $V_{G(\kappa)}$ and $V_{G(L)}$, respectively. They fix $\lambda,\nu$, and

$$
q(\kappa)=\kappa,\quad p(L)=L,\quad
\operatorname{crit}(q)=d(m(x))=e(m(x))=\operatorname{crit}(p).
$$

Indeed $m(x)<\lambda<\nu$. The quantities $G(\kappa)$ and $G(L)$ are the actual values of the ordinal operation, by absoluteness of the order types of the relevant explicit well-orders. Their membership in the respective domains also follows by elementarity from $G(x)$ being in the domains.

Moreover $q$ and $p$ agree on $V_\nu$. For $\xi<\nu$, the graph $t\restriction V_\xi$ belongs to $V_\nu$, since its range lies in $V_{t(\xi)}$ and $\nu$ is a limit. Thus

$$
q\restriction V_{d(\xi)}
=d(t\restriction V_\xi)
=e(t\restriction V_\xi)
=p\restriction V_{e(\xi)}.
$$

These heights are cofinal in $\nu$.

If $p(\kappa)=\kappa$, then $p$ fixes $m(\kappa)$, since it fixes the defining parameters. The computation of $m(\kappa)$ in $V_{G(L)}$ is correct, and the earlier computation transported by $d$ gives the same value $m(\kappa)=d(m(x))$. For clarity, the domain of $d$ sees all maps on $V_{G(\kappa)}$ once it contains $G(\kappa)$ with enough room. That room follows by applying $d$ to the availability of $G(x)+\omega\cdot 3$ in its domain. Hence $p$ would fix its critical point, a contradiction.

Therefore $\kappa<p(\kappa)<L$. The pair $q,p$ at input $\kappa$ now satisfies (1), with upper image $p(\kappa)$ instead of $L$. This contradicts minimality and proves Claim 1.

**Claim 2.** The maps agree on all ordinals below $\kappa$.

Indeed, if $i<\kappa$ were a disagreement, $d(i)<\kappa$ and $e(i)<L$. Both heights suffice for their respective new images. Interchanging the two maps if necessary would contradict minimality. This argument also explains why imposing the height requirement separately on each side matters.

## 3. Regularity and stationarity

We now have

$$
d(\kappa)=\kappa<e(\kappa)=L,\qquad e[\kappa]=d[\kappa]\subseteq\kappa .
$$

Square brackets denote direct images. The ordinal $\kappa$ is a limit, since otherwise the maps would already disagree at its predecessor. If $\eta=\operatorname{cf}(\kappa)<\kappa$, then $d(\eta)=\eta$ since $d$ fixes $\kappa$, and $e(\eta)=\eta$ by Claim 2. For any increasing cofinal map $f:\eta\to\kappa$, the map $e(f):\eta\to L$ is cofinal in $L$. The direct image of $\eta$ under $e$ is cofinal in $\eta$ because embeddings do not decrease ordinals. The values $e(f)(e(i))=e(f(i))$ must then be cofinal in $L$. All of them are below $\kappa$, a contradiction. Thus $\kappa$ is an uncountable regular cardinal.

If $C\subseteq\kappa$ is club, $e(C)$ is closed in $L$ and contains the unbounded subset $\{e(i):i\in C\}$ of $\kappa$. Therefore $\kappa\in e(C)$. In $V_\tau$ this is a regular cardinal in $e(C)$. By elementarity $C$ contains a regular cardinal. All cofinality, regularity and club calculations used here are absolute, as the domains in (1) contain all relevant subsets, maps and their finite tuple codes.

This proves the theorem. In fact

$$
U=\{Y\subseteq\kappa:\kappa\in e(Y)\}
$$

is a countably complete ultrafilter extending the club filter and concentrating on the regular cardinals below $\kappa$. Countable completeness follows since $e$ fixes $\omega$ pointwise. We do not need $\kappa$-completeness or normality.

## 4. The diagonal iteration

The same pair of maps gives more than weak Mahloness. Here is one precise version which does not depend on conventions about names for the higher Mahlo operations.

Let $R$ denote the uncountable regular cardinals. For a class $X\subseteq R$ set

$$
\begin{aligned}
 M(X)&=\{\rho\in X:X\cap\rho\text{ is stationary in }\rho\},\\
 M^0(X)&=X,\qquad M^{b+1}(X)=M(M^b(X)),\\
 M^\eta(X)&=\bigcap_{b<\eta}M^b(X)\quad(\eta\text{ a nonzero limit}),\\
 D(X)&=\{\rho\in R:\forall b<\rho\;\rho\in M^b(X)\}.
\end{aligned}
$$

Next put $Y_0=R$, $Y_{a+1}=D(Y_a)$ and take intersections at nonzero limits. Then

$$
 \kappa\in\{\rho\in R:\forall a<\rho\;\rho\in Y_a\}=:H,
 \qquad H\cap\kappa\in U .
$$

For example, stationarily many $\rho<\kappa$ satisfy $\rho\in M^b(R)$ for every $b<\rho$.

All these computations up to a cardinal $\xi$ can be carried out on the set $R\cap(\xi+1)$ with the two iteration indices bounded by $\xi$. Recursion on the indices gives unique tables. Their entries and the full tables, coded with finite tuples of ordinals, fit well within $V_{G(\xi)}$. The answers at $\rho\le\xi$ depend only on the table up to $\rho$ for the diagonal steps, since the stationary-set test at $\rho$ only looks at smaller points. In particular the computations at $\kappa$ in the tables cut off at $\kappa$ and at $e(\kappa)$ agree whenever the same indices below $\kappa$ are used.

Suppose there is a first $a<\kappa$ such that $\kappa\notin Y_a$. Then $a=a_0+1$. Let $b<\kappa$ be least with $\kappa\notin M^b(Y_{a_0})$. Again $b=b_0+1$. Both predecessors are uniquely defined from $\kappa$, so $d$ fixes them. Since $d$ and $e$ agree on all ordinals below $\kappa$, also $e(a_0)=a_0$ and $e(b_0)=b_0$.

Now $Z=M^{b_0}(Y_{a_0})$ contains $\kappa$. For every club $C\subseteq\kappa$, the set $e(Z\cap\kappa)$ contains $\kappa$, by the fixed indices and the local computation just described. Also $\kappa\in e(C)$. Pulling back gives $C\cap Z\ne\varnothing$, contrary to failure at $b_0+1$. Thus $\kappa\in H$. The definition of $H$ uses no parameters and is local, so also $\kappa\in e(H\cap\kappa)$. This gives the claimed membership in $U$.

## Reference

Gabriel Goldberg, [*Measurable cardinals and choiceless axioms*](https://arxiv.org/abs/2106.05916), Annals of Pure and Applied Logic **175** (2024), [103323](https://doi.org/10.1016/j.apal.2023.103323). See [Question 5.2 in the preprint](https://arxiv.org/pdf/2106.05916#page=26).
