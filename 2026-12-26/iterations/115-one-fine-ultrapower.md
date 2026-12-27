# 一个正规细小超幂已经出现正则性分歧

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [112](112-high-regular-index.md)、[114](114-regular-products.md)。本稿中的小超幂在 $M$ 内形成，不指外宇宙里的同一测度超幂。取

$$
     \kappa=\operatorname{crit}J,\qquad
     \theta=\operatorname{otp}(\operatorname{Reg}^M\cap(\lambda,\beta)),
     \qquad\kappa\le\theta<J(\kappa).
$$

这里 $r_\xi=R(\xi)$，$a_\xi=R^{\mathcal A}(\xi)$，$a_\theta=\beta$。

**定理。** 在 $V_\lambda$ 中有 $\mathcal P_\kappa(\theta)$ 上的正规细 $\kappa$ 完备超滤子 $D$。设 $p:M\to T=\operatorname{Ult}(M,D)$，$R^T$ 枚举 $T$ 中大于 $\lambda$ 的正则，则

$$
  R^T|\theta=R|\theta,\qquad
      \sup_{\xi<\theta}r_\xi < R^T(\theta)\le\beta< r_\theta,
      \qquad \operatorname{cf}^M R^T(\theta)=r_\zeta
                  \quad(\zeta<\theta).                           \tag{1}
$$

因此 $T$ 中的正则序数 $R^T(\theta)$ 在 $M$ 中不正则。此处没有称它在 $M$ 中仍为基数。$T$ 对 $M$ 中它的成员的 $\theta$ 长列封闭。

## 1. 保留全部低下标

用 $b=J[\theta]\in V_\lambda$ 为种子在 $\mathcal P_\kappa(\theta)$ 上导出 $D$。因 $\theta<J(\kappa)$，$b$ 属于定义域的像。$D$ 由 $J|V_\lambda$ 即可计算。它细，因为每个 $J(\xi)$，$\xi<\theta$，都在 $b$ 中。正规性由 $J(f)(b)\in b$ 时 $J(f)(b)=J(\xi)$，$\xi<\theta$。完备性由临界点。

有初等映射

$$
                   h:T\to\mathcal A,\qquad
                  h([f]_D)=U(f)(b),\quad hp=U.
$$

这是因为 $U$ 与 $J$ 在 $V_\lambda$ 上一致。$h$ 的值域包含 $b$ 和每个 $J(\xi)$，故也含 $\operatorname{otp}(b)=\theta$，以及所有 $\operatorname{otp}(b\cap J(\xi))=\xi$。所以 $h$ 固定至 $\theta$，且 $[x\mapsto x]_D=p[\theta]$。后一等式也由 $h$ 单射及 $h(p(\xi))=J(\xi)$ 直接得到。特别 $p[\theta]\in T$。对 $M$ 中任一 $T$ 成员的 $\theta$ 长列，在 $M$ 中同时取代表组成一列，将整列施 $p$ 后在 $p[\theta]$ 的各个下标上对共同种子求值，即得该列属于 $T$。

## 2. 共尾度下降

$p(\lambda)=h(\lambda)=\lambda$ 由 $U(\lambda)=\lambda$。对 $\xi\le\theta$ 记

$$
          u_\xi(x)=\operatorname{otp}(x\cap\xi)
                               \qquad(x\in\mathcal P_\kappa(\theta)).
$$

则 $[u_\xi]_D=\xi$，且

$$
     R^T(\xi)=[x\mapsto r_{u_\xi(x)}]_D,\qquad
                         h(R^T(\xi))=a_\xi .
$$

$h$ 在这个正则基数以下的像共尾。对 $y<a_\xi$，取 114 第 1 节的 $g$，$y<U(g)(\xi)<a_\xi$。因 $h$ 固定 $\xi$，有 $U(g)(\xi)=h(p(g)(\xi))$，如需可把 $g$ 的域直接取为 $\kappa$，因 $\xi\le\theta<J(\kappa)$。故

$$
          \operatorname{cf}^M R^T(\xi)=\operatorname{cf}^M a_\xi .
$$

于是对 $\xi<\theta$，$R^T(\xi)=r_\xi$，而 $R^T(\theta)\le\beta<r_\theta$。$R^T(\theta)$ 的共尾度大于 $\lambda$ 且为 $r_\zeta$，因此前 $\theta$ 项不能共尾到它，得到 (1)。

在 $T$ 中还有 $R^T(\theta)$ 上的正规测度，且它由集中在共尾度 $r_\zeta$ 的一个 club 商原子给出。这先在 $\mathcal A$ 中对 $W_E$ 成立。因为 $E$ 固定 $r_\zeta$，种子 $\beta$ 在 $M$ 中的共尾度就是 $r_\zeta$。再沿 $h$ 反映即可。

## 3. 一个低于原临界点的后果

下面给出只涉及 $M$ 内部对象的存在结论。考虑满足下列条件的序数 $\xi<\lambda$。

* 有某个 $\rho\le\xi$ 和 $\mathcal P_\rho(\xi)$ 上的正规细 $\rho$ 完备超滤子 $D'\in V_\lambda$，$\rho$ 是不可数基数。
* 在 $T'=\operatorname{Ult}(M,D')$ 中，有 $p'(\lambda)=\lambda$，$R^{T'}|\xi=R|\xi$。$R^{T'}(\xi)<r_\xi$，在 $M$ 中其共尾度为某个 $r_\epsilon$，$\epsilon<\xi$。
* $T'$ 中在 $R^{T'}(\xi)$ 上有共尾度 $r_\epsilon$ 的 club 商原子测度，且正规。

这组条件在 $M$ 中从 $\lambda$ 可定义。各断言只需固定公式，超幂由小域上的选择及可数完备性作内部传递坍缩。前两节证明 $\theta$ 满足它们。于是最小的 $\xi$ 被 $J$ 固定，故严格小于 $\kappa$，因为 $J$ 在 $[\kappa,\lambda)$ 没有固定点。这个小于 $\kappa$ 的例子没有要求 $D'$ 自身从原始 $J$ 导出。
