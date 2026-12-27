# 在参数 HOD 中过高临界点的二阶初等性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用 [111](111-internal-high-measures.md)、[112](112-high-regular-index.md)。令

$$
       \mathcal A=L(B(i_0)),\quad E:\mathcal A\to M,\quad
       \beta=\operatorname{crit}E,\quad r_\theta=E(\beta),\quad
       W_E=\{C\in\mathcal P^{\mathcal A}(\beta):\beta\in E(C)\}.
$$

111 已证 $W_E\in\mathcal A$，是 $\mathcal A$ 中的正规测度。取在 $\mathcal A$ 中的任意序数集 $x$ 满足 $E(x)=x$。特别允许 $x\in\mathcal P^{\mathcal A}(\beta)$ 且有界于 $\beta$。记

$$
                 H'=\operatorname{HOD}_x^{\mathcal A},
                     \qquad H=\operatorname{HOD}_x^M.
$$

两边都在定义时把这个序数集作为单独的参数。

**定理。** 有

$$
             V_\beta^{H'}=V_\beta^H,\qquad
               (V_{\beta+1}^{H'},\in)\prec(V_{\beta+1}^H,\in).
                                                                    \tag{1}
$$

$\beta$ 在 $H'$ 中可测，在 $H$ 中强不可达。尽管 $\beta$ 在 $M$ 中的共尾度为 $r_\zeta<\beta$，即使加上 $B(i_0)$ 中任意一个元素作 HOD 参数，也不能在所得 HOD 中将 $\beta$ 奇异化。

## 1. 测度及第一段一致

由 [Goldberg 5.16(3)](https://arxiv.org/pdf/2006.01084#page=39)，$M$ 中任意序数上的 $\nu$ 完备超滤子对任意序数集参数的 HOD 可顺从。只用有界于 $\Theta$ 的部分也足够。沿 $U:M\to\mathcal A$ 传递同一结论，故

$$
                         w=W_E\cap H'\in H' .
$$

于是 $H'$ 认为 $w$ 是 $\beta$ 上的正规测度。$\beta$ 在 $H'$ 中因而强不可达。$E$ 的限制是 $H'\to H$ 的初等映射，临界点 $\beta$。它逐点固定 $V_\beta^{H'}$，因为其中每个集合在 $H'$ 都有长度严格小于 $\beta$ 的枚举，可以按秩归纳。由 $E(V_\alpha^{H'})=V_\alpha^H$ 对 $\alpha<\beta$ 成立，得到第一段相等。

对 $B(i_0)$ 中的一般参数，可先使用 $\mathcal A$ 中 $V_\lambda$ 的一个 $\lambda$ 枚举和该参数的码，共同编码成 $\lambda$ 的子集 $x$。这使所需 HOD 包在 $H$ 中。这里若用一般参数 $z$，只取关于它不能奇异化 $\beta$ 的推论。

## 2. 在 $\beta$ 处取正规超幂

在 $H'$ 中作 $p:H'\to T=\operatorname{Ult}(H',w)$。由于源是带选择的模型，可用整个超幂的 Łoś 定理。按定义有初等映射

$$
          t:T\longrightarrow H,\qquad
            t([f]_w)=E(f)(\beta), \quad tp=E\restriction H'.
$$

由正规性 $[\operatorname{id}]_w=\beta$，故 $t(\beta)=\beta$。对 $\xi<\beta$ 也有 $t(\xi)=\xi$。注意这里没有尝试对 $\mathcal A$ 自身用大序数测度作完整 Łoś 超幂。

$T\subseteq H'$，而 $V_\beta^{H'}\subseteq T$ 因 $p$ 逐点固定它。对任意 $a\subseteq V_\beta^{H'}$ 属 $H'$，有

$$
                  a=p(a)\cap V_\beta^T\in T.
$$

于是 $V_{\beta+1}^T=V_{\beta+1}^{H'}$。$t$ 固定 $V_\beta^T$ 的全部元素，又将 $V_\beta^T$ 作为集合映到 $V_\beta^H=V_\beta^T$，所以逐点固定 $V_{\beta+1}^T$ 的元素。最后

$$
               t(V_{\beta+1}^T)=V_{\beta+1}^H
$$

立即给出 (1)。

$\beta$ 在 $H$ 中正则也可由 (1) 直接读出，因共尾函数可视为 $V_\beta$ 上的二元关系。强极限性用前一段相同和 $H'$ 中的强不可达性。更一般地，带有 $H'$ 中 $V_\beta$ 子集作参数的任何关于 $V_\beta$ 的二阶断言，在 $H',H$ 计算一致。这里未证明 $w$ 决定 $H$ 中 $\beta$ 的每个子集，也未证明 $\beta$ 在 $H$ 中可测。
