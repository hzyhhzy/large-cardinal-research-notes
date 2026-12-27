# 交换超滤子的弱编码与小基

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [95](95-commuting-filters-descend.md) 中的 $P,G,k,X_*,W,q,Q$。设 $T\in P$，在 $P$ 中有从 $X_*$ 到 $T$ 的满射。设 $U\in G$ 是 $T$ 上与 $Q$ 交换的可数完备超滤子。由 95 得 $U\in P$。下文只在原始 ZFC 外层的 I0 场景证明。

**结论。** 在 $P$ 中可以取一个由 $X_*$ 满射覆盖的关系族 $\Gamma\subseteq\mathcal P(X_*^2)$，对任意 $R\subseteq X_*^2$ 和任意映射 $\pi:X_*\to T$，均有

$$
 \pi[\operatorname{dom}R]\in U\ \Longrightarrow\
    \exists C\in\Gamma\
      (C\subseteq R\ \land\ \pi[\operatorname{dom}C]\in U).       \tag{1}
$$

特别，在 $P$ 中有一个 $X_*$ 可满射覆盖的基 $\mathcal B\subseteq U$，即 $U$ 每个成员包含某个 $\mathcal B$ 成员。这里 (1) 量化的关系和映射也可以在 $G$ 取，因为二者都能沿给定满射拉回到 $X_*$ 有限幂的子集。

论证采用 [Goldberg 的弱编码证明，原文第 28 页](https://arxiv.org/pdf/2006.01084#page=28) 的两次取像。这里把序数上的共尾性改为对超滤子的正性。关键是第二次取像时的**逐点像保持正性**。以下单独验证。

## 1　推前的逐点形式

在 $P$ 中 $k|T$ 是一个集合。取 $\sigma:X_*\to T$ 满射，由 $k(\sigma)$ 及 $k|X_*=(k|W)^+$ 计算这个映射。故 $k[T]\in P$。由 [14 §2](14-prikry-commutation.md)，

$$
                          k[T]\in k(U).
$$

因为 $P,G,G_1$ 对 $T$ 及 $k(T)$ 的子集一致，对任何 $D\subseteq k(T)$ 可在 $P$ 计算

$$
             D\in k(U)\ \Longleftrightarrow\
                                    (k|T)^{-1}[D]\in U.          \tag{2}
$$

事实上对右式的集合取 $k$ 像后，在 $k[T]$ 上恰与 $D$ 吻合。因此在 $G$ 中 $k(U)$ 是 $U$ 的一个推前，仍与 $Q$ 交换。这一点并不由 $k$ 的初等性直接给出，后者只能将 $Q$ 同时移位。重复一次即得

$$
  A\in k(U)\quad\Longrightarrow\quad k[A]\in k(k(U)).             \tag{3}
$$

这里 $k[A]$ 是逐点像。

## 2　长度为临界点的递归

记 $\kappa=\lambda=\operatorname{crit}k,\ \kappa_1=k(\kappa)$，$k_1=k\cdot k$，$a=k|W,\ a_1=k_1|W$。所需的 $\mathrm{DC}_\kappa$ 在 $P$ 中成立。说明如下。在原始 $M=L(V_{\lambda+1})$ 中，任一非空集合有一个从某个 $\eta\times V_{\lambda+1}$ 到它的满射，用相对构造的序数码和有限个基底参数。外层 ZFC 中按长为 $\lambda$ 的前缀递归作选择，每步取满足条件的最小序数码，随后任选一个基底参数。每段长至多 $\lambda$ 的参数序列本身由一个 $V_{\lambda+1}$ 元素编码，故属于 $M$。相应序数码和已取到的值都能在 $M$ 内由这段参数序列递归复得。这也在极限步保证前缀属于 $M$。把此选择结论沿 $I_0:M\to P$ 搬运，长度已足够。

反设 (1) 失败。在 $P$ 中依次取

$$
                   \langle(R_\beta,\pi_\beta):\beta<\kappa\rangle
$$

使 $\pi_\beta[\operatorname{dom}R_\beta]\in U$。要求 $R_\beta$ 的任何 $\pi_\beta$ 正子关系都不在任一 $(X_*,\in,R_\alpha)$ 上由一阶公式和基底参数定义，其中 $\alpha<\beta$。每一步须规避的所有关系由 $\beta,\omega$ 和有限个基底参数索引，可由 $X_*$ 满射覆盖，空族情形直接取全域关系。故上述递归确实可作。

设整列的一、二次 $k$ 像分别标上上标 $1,2$。由 $k_1k=kk$ 及 $k_1(\kappa)=\kappa$ 得

$$
 \begin{aligned}
      k(R^1_\kappa,\pi^1_\kappa)
           &=(R^2_{\kappa_1},\pi^2_{\kappa_1}),\\
      k_1(R^1_\kappa)&=R^2_\kappa .
 \end{aligned}
$$

因此关系

$$
                   C=(a^+\times a^+)[R^1_\kappa]
$$

可在 $(X_*,\in,R^2_\kappa)$ 上用参数 $a,a_1$ 定义。先沿 $a_1^+\times a_1^+$ 取逆像恢复 $R^1_\kappa$，再沿 $a^+\times a^+$ 取逐点像。自然延拓只需逐段取并，这些检验在该结构上为一阶。显然 $C\subseteq R^2_{\kappa_1}$，且由 (3)

$$
    \pi^2_{\kappa_1}[\operatorname{dom}C]
       = k\bigl[\pi^1_\kappa[\operatorname{dom}R^1_\kappa]\bigr]
          \in k(k(U)).
$$

这与二次像的第 $\kappa_1$ 项须规避第 $\kappa$ 项上可定义的关系矛盾。于是 (1) 成立。

## 3　小基与任意映射

固定满射 $\sigma:X_*\to T$。对 $A\in U$ 把 (1) 用于

$$
                       R=\sigma^{-1}[A]\times X_*,\qquad\pi=\sigma .
$$

故 $\{\sigma[\operatorname{dom}C]:C\in\Gamma\}\cap U$ 即为所求的基。

更一般地，令 $h:X_*\to T$ 为任一满射，$B\subseteq X_*$ 满足 $h[B]\in U$。可以取与 $h$ 无关的固定 $X_*$ 参数族，使每个这样的 $B$ 都含族中某个 $D$，并有 $h[D]\in U$。只须把所取关系换成 $B\times X_*$，令 $D=\operatorname{dom}C$。对 $h$ 本身作图并用 (1)，还可要求所取小关系同时记录 $h$ 在留下的 $D$ 上的值。这里可用给定的 $X_*$ 满射把输出值换成全部见证码。

本稿未证明小基有良序，也未给出每个非空截面的统一选择。因此不能仅凭这里的基断言 [94](94-one-factor-equivalence.md) 的 $\mathsf C$。
