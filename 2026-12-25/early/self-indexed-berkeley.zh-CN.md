# 自下标 Berkeley 基数

> [早期草稿](README.md) · 关于 ZF 中普通 Berkeley 的结论，以[后来的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)为准。

在不假设选择公理的集合论 $\mathsf{ZF}$ 中，考虑一族逐层加强的性质 $P_\alpha(\delta)$。下标 $\alpha$ 表示要求达到的层级，$\delta$ 是接受检验的序数。本文把达到自身所标层级的不可数正则基数称为**自下标 Berkeley 基数**。

## 1　基本概念

**传递集**　若对每个 $x\in M$ 都有 $x\subseteq M$，就称 $M$ 为传递集。特别地，若序数 $\delta\in M$，则所有小于 $\delta$ 的序数也属于 $M$。

**不可数正则基数**　不可数基数 $\delta$ 是正则的，指 $\operatorname{cf}(\delta)=\delta$。也就是说，若一个序列的各项都小于 $\delta$，且长度也小于 $\delta$，那么它在 $\delta$ 中有界。

**闭无界集（club）**　集合 $C\subseteq\delta$ 在 $\delta$ 中无界，并包含它在 $\delta$ 中的所有极限点。具体而言，对每个 $\xi<\delta$，都有 $\eta\in C$ 使 $\xi<\eta$。对每个非零极限序数 $\lambda<\delta$，若 $\sup(C\cap\lambda)=\lambda$，则 $\lambda\in C$。

**初等自嵌入**　映射 $j:M\to M$ 保持结构 $(M,\in)$ 中所有一阶公式的真值。即对任意集合论一阶公式 $\varphi$ 及任意参数 $a_1,\ldots,a_n\in M$，都有

$$
(M,\in)\models\varphi(a_1,\ldots,a_n)
\quad\Longleftrightarrow\quad
(M,\in)\models\varphi(j(a_1),\ldots,j(a_n)).
$$

**临界点**　下文要求 $j$ 至少移动一个序数。记 $\mathrm{Ord}$ 为所有序数的类，$j$ 的临界点是它移动的最小序数

$$
\operatorname{crit}(j)=\min\{\xi\in M\cap\mathrm{Ord}:j(\xi)\ne\xi\}.
$$

## 2　递归定义

对任意序数 $\alpha,\delta$，沿下标 $\alpha$ 作超限递归，定义性质 $P_\alpha(\delta)$。

**零层**　对每个序数 $\delta$，$P_0(\delta)$ 恒成立。

**后继层**　$P_{\alpha+1}(\delta)$ 成立，当且仅当 $\delta$ 是不可数正则基数，且对每个满足 $\delta\in M$ 的传递集 $M$ 和每个闭无界集 $C\subseteq\delta$，都存在初等自嵌入 $j:M\to M$，使得

$$
\mu=\operatorname{crit}(j)\in C
\qquad\text{且}\qquad P_\alpha(\mu).
$$

**极限层**　对任意非零极限序数 $\lambda$，定义

$$
P_\lambda(\delta)\quad\Longleftrightarrow\quad
\forall\alpha<\lambda\;\; P_\alpha(\delta).
$$

## 3　自下标大基数公理

称不可数正则基数 $\kappa$ 为**自下标 Berkeley 基数**，如果 $P_\kappa(\kappa)$ 成立。所提出的公理断言这样的基数存在。

$$
\boxed{\exists\kappa\;\bigl(\operatorname{cf}(\kappa)=\kappa>\omega\;\land\;P_\kappa(\kappa)\bigr).}
$$

因为不可数正则基数是极限序数，可以把这条公理展开如下。存在一个不可数正则基数 $\kappa$，使得对任意 $\alpha<\kappa$、任意满足 $\kappa\in M$ 的传递集 $M$ 和任意闭无界集 $C\subseteq\kappa$，都存在初等自嵌入 $j:M\to M$ 满足

$$
\operatorname{crit}(j)\in C\qquad\text{且}\qquad
P_\alpha(\operatorname{crit}(j)).
$$

**量词顺序很重要。** 先给定 $\alpha,M,C$，再选取 $j$。即使 $M$ 和 $C$ 保持不变，换一个层级 $\alpha$ 时，也允许重新选取嵌入和临界点。

## 4　如何理解这个层级

**$P_1$**　这就是 Club Berkeley 性质。由于 $P_0$ 恒成立，只需让临界点落在给定的闭无界集中。

**$P_2$ 和 $P_3$**　在第二层，所选临界点本身必须是 Club Berkeley 基数。到了第三层，临界点还要满足 $P_2$。

**$P_\omega$ 和 $P_{\omega+1}$**　前者要求同一个基数满足每个有限层级。后者要求每次给定 $M,C$ 后，都能找到一个临界点，使它同时满足所有有限层级。

**$P_\kappa(\kappa)$**　这里的 $\kappa$ 同时充当被检验的基数和层级下标。它必须满足全部低于自身的层级。

## 5　为什么取自身为下标

对 $\alpha$ 作超限归纳可得

$$
P_\alpha(\delta)\quad\Longrightarrow\quad\alpha\le\delta.
$$

零层显然。后继步中，取 $M=\delta+1$ 和 $C=\delta$，由定义得到 $\mu<\delta$ 且 $P_\alpha(\mu)$。归纳假设给出 $\alpha\le\mu<\delta$，所以 $\alpha+1\le\delta$。极限步中，若每个 $\alpha<\lambda$ 都满足 $\alpha\le\delta$，则取上确界得到 $\lambda\le\delta$。

因此 $P_{\kappa+1}(\kappa)$ 必定失败。这一论证留下了下标恰好等于基数自身的情形。

**问题**　在 $\mathsf{ZF}$ 中，能否证明不存在自下标 Berkeley 基数？
