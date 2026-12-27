# Highest cofinality and a successor-cardinal obstruction

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work in ZF with a rank Berkeley cardinal $\delta$. A map is an elementary self-embedding of $(V_\Lambda,\in)$ fixing $\delta$ with critical point below $\delta$. In this note $\Lambda$ may be any infinite initial ordinal greater than $\delta$, **including successors in the cardinal enumeration**.

This establishes a restriction on one specific extremal family. It does not contradict rank Berkeley.

## 1. The least critical point at unbounded cofinalities

Let $c$ be least such that the cofinalities $\operatorname{cf}\Lambda$ of domains of maps with critical point $c$ are unbounded in the ordinals. Such $c$ exists. There are arbitrarily high regular cardinals, by [Goldberg, Theorem 2.20](https://arxiv.org/pdf/2106.05916#page=10) or [note 106](../../2026-12-25/Rank-Berkeley-Mahlo.md). Take self-maps at these heights by fixing $\delta$ and the height in a still higher rank. Bounded cofinalities for each critical point separately would give a common bound by Replacement.

Choose an ordinal $R>\delta$ strictly above all cofinalities arising at critical points below $c$. For every map $p$ at a domain $\Lambda>R$ with critical point $c$ we have

$$
 \text{no regular cardinal }\xi\in[R,\Lambda)\text{ is fixed by }p. \tag{1}
$$

Indeed $V_\Lambda$ satisfies that maps at smaller initial ordinals of cofinality at least $R$ have critical point at least $c$. This is a first-order assertion, and all its smaller rank witnesses and their finite-formula satisfaction calculations are absolute. By $p$ the same holds with $p(R),p(c)$. If $\xi$ is as stated and fixed, $p\restriction V_\xi$ has critical point $c<p(c)$ at height of cofinality $\xi\ge p(R)$, impossible.

Fix any almost supercompact cardinal $\theta>R$. There are arbitrarily large such cardinals, by [Goldberg, Corollary 2.5 and Lemma 2.6](https://arxiv.org/pdf/2106.05916#page=6). Let $\operatorname{cf}\Lambda>\theta^+$ and let $p$ be as in (1). Every fixed infinite cardinal $\mu\ge\theta$ below $\Lambda$ satisfies

$$
 \Lambda=\mu^+.
$$

Otherwise its successor is below $\Lambda$ and is fixed, so its cofinality is a fixed regular cardinal at least $\theta$ by [Goldberg, Corollary 2.18](https://arxiv.org/pdf/2106.05916#page=10). This contradicts (1).

But $\sigma=\sup_{n<\omega}p^n(\theta)$ is a fixed cardinal below $\Lambda$ by countable continuity. Thus $\Lambda=\sigma^+$, and $\sigma$ is the only fixed cardinal in $[\theta,\Lambda)$. Since $\Lambda>\theta^+$, $\sigma>\theta$ and $\operatorname{cf}\sigma=\omega$. The same $\sigma$ is obtained starting at *any* cardinal in $[\theta,\sigma)$.

## 2. The successor is genuinely regular

Here it is important that $\Lambda$ itself is outside $V_\Lambda$. We claim

$$
 \boxed{\operatorname{cf}(\Lambda)=\Lambda=\sigma^+,\qquad
 \sigma=\sup_{n<\omega}p^n(\theta),\qquad \operatorname{cf}(\sigma)=\omega.}
$$

Use the fine-filter assertion preceding Definition 2.13 and Corollary 2.16 in [Goldberg, §§2.3–2.4](https://arxiv.org/pdf/2106.05916#page=8). For $X=\sigma$ and each ordinal $\gamma<\theta$, there exists a $\gamma$-descendingly closed fine filter on $\mathcal P(\mathcal P(X))$ concentrating on $z\subseteq\mathcal P(X)$ with $\Theta(z)<\theta$, where $\Theta$ denotes the least ordinal not a partial surjective image. One may equivalently take $\theta$ to be almost extendible and use Proposition 2.14(1) together with the closure of $\theta$ under $Y\mapsto\Theta(Y)$ for $\mathrm{rank}(Y)<\theta$. For this closure, each surjection from such a $Y$ to $\theta$ would have to move to arbitrarily large codomains while its domain stays bounded by fixing a rank bound below $\theta$. Raising that rank bound by finitely many levels also codes all the prewellorders on $Y$ and gives the strict inequality.

The assertion about these filters is already absolute to $V_\Lambda$. The filters, the tests for fineness, the descending sequences of length below $\sigma$, and the counterexamples to small surjective size all have bounded rank below $\sigma+\omega$. To express $\Theta(z)<\theta$ one can ask for an ordinal below $\theta$ that is not a partial surjective image of $z$. Therefore applying $p$ repeatedly yields the very same **external** filter assertion for each $p^n(\theta)$ in place of $\theta$, with $X=\sigma$ unchanged.

Corollary 2.16, applied externally, now implies $\operatorname{cf}(\Theta(\sigma))\ge p^n(\theta)$ for each $n$. Here $\Theta(\sigma)=\sigma^+$ since each smaller ordinal is the order type of a well-order on a subset of $\sigma$. Thus $\operatorname{cf}(\sigma^+)\ge\sigma$. As $\sigma$ is singular, the cofinality cannot be $\sigma$ and must be $\sigma^+$.

## 3. Where simple descent fails

If we had chosen all ranks *except* cardinal successors as admissible, (1) would prohibit only fixed regulars which are not successor cardinals. Conversely, in the above formulation (1) permits $\Lambda$ itself as the very first regular above the threshold fixed externally. There is no smaller fixed regular in the needed interval. The domain $\sigma$ has countable cofinality, and regular cofinality of the successor does not transfer that threshold to $\sigma$.

For the rank $h$ of [note 01](01-first-unbounded.md), a different version of the same obstruction is that limiting critical points in the set of arbitrarily high recurring critical points may not be isolated by a fixed lower threshold. Requiring critical point at least $a$ in a test and transporting it by a map of critical point $a$ changes the bound to $p(a)>a$. A self-restriction of critical point $a$ then fails the transported test. Only an isolating cutoff strictly below $a$ avoids that particular problem.
