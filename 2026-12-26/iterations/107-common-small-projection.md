# 序数超滤子的统一小投影与 Łoś 判据

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在原始 $M=L(X)$ 内工作，$X=V_{\lambda+1}$，$\nu=\lambda^+$。$V_\lambda$ 可由 $\lambda$ 枚举，$\operatorname{cf}\lambda=\omega$，有 $\mathrm{DC}_\lambda$。若 $\mu$ 为任意序数 $\alpha$ 上的可数完备超滤子，以下存在关于 $\mu$ 的**一张**投影图

$$
          \sigma:\alpha\longrightarrow\rho,\qquad \rho<\lambda ,
$$

使得

$$
       \forall f:\alpha\to X\quad
         \exists h:\rho\to X\qquad f={}_{\mu}h\circ\sigma .        \tag{1}
$$

这里及下文所有全称函数量词在 $M$ 中解释。$\alpha$ 暂不要求小于 $\Theta$。

## 1. 为什么能统一大小

用 Woodin 的 $\nu$ 可测结论，亦可直接取 [乙 03](../cross-checks/i0/03-simultaneous-partitions.md) 单点样本的一个原子。对后一论证，把所有样本限于 $\operatorname{cf}\xi=\omega$ 的单点 $\{\xi\}$ 即可，该族为正且每个固定首段为零，故有含全部尾段的 $\nu$ 完备超滤子。参见 [Cramer 综述定理 17](https://sites.math.rutgers.edu/~ssc127/papers/i0history.pdf#page=13)。

因此没有从 $\nu$ 到 $X$ 的单射。否则在该测度下逐个决定 $V_\lambda$ 中每个 $t$ 是否属于函数值，取 $\lambda$ 个大集的交，便得到一个含多点的常值集合。任意 $f:\alpha\to X$ 的像按首次出现可良序，从而大小至多 $\lambda$。由 $\operatorname{cf}\lambda=\omega$ 及 $\mu$ 可数完备，存在 $A\in\mu$ 满足 $|f[A]|<\lambda$。

更有同一个无限基数 $\tau<\lambda$，使每个 $f$ 都有某个 $A_f\in\mu$ 且 $|f[A_f]|\le\tau$。否则对共尾于 $\lambda$ 的一列基数同时取反例，用平坦配对把逐点取值列编为单个 $X$ 成员。把上一段应用到合并函数，得到所有反例的共同大小界，矛盾。

## 2. 一次取尽所有小投影

若任意长度小于 $\tau^+$ 的函数列都不能通过其逐点取值列按 (1) 分解全部 $f$，用 $\mathrm{DC}_\lambda$ 取 $f_i:\alpha\to X$，$i<\tau^+$，使每个 $f_i$ 模 $\mu$ 不能写成此前取值列的函数。由于 $\tau^+<\lambda$，整列逐点打包仍为单个 $X$ 值函数。由第 1 节，在某个 $A\in\mu$ 上至多出现 $\tau$ 种完整取值列。

每个 $i$ 都必须有两种在 $A$ 上出现的取值列，恰在 $i$ 处首次不同。否则由前缀就唯一决定第 $i$ 项，未出现的前缀填空集，这和选取 $f_i$ 矛盾。这样的首次分歧位置一共至多 $\tau$ 个，故不可能。于是某个前缀已足够，再将它在相应大集上出现的各种取值列编号为 $\rho\le\tau$ 即得 (1)。

同一张 $\sigma$ 对任意类值的集合函数 $g$ 也有以下性质，

$$
  (\exists A\in\mu)\ |g[A]|\le\lambda
       \quad\Longleftrightarrow\quad
       (\exists h:\rho\to M)\ g={}_\mu h\circ\sigma .             \tag{2}
$$

只须把小像单射进 $X$，其余位置另填常值。具体地，右边的 $h$ 是一个集合，$M$ 只表示值的取法。特别，若 $\sigma'$ 也是取值于某个 $\rho'<\lambda$ 的充分投影，两者模 $\mu$ 互为函数。在一个大集上它们给出相同的等价关系，推前超滤子限制到大集后同构。

这是与 [Goldberg 所列 Silver 分解定理 4.3](https://arxiv.org/pdf/2007.04812#page=21) 相近的小投影论证。这里不用 $\mu$ 的全超幂满足 Łoś。

## 3. 何时有完整的 Łoś 定理

再假定 $\alpha<\Theta$。对任一固定满射 $p:X\to\alpha$，以下条件等价。

* $\operatorname{Ult}(M,\mu)$ 用通常的 $M$ 内函数和模 $\mu$ 关系满足完整的 Łoś 定理。
* 该函数商的隶属关系满足外延公理。
* 有 $f:\alpha\to X$ 满足 $p f={}_\mu\operatorname{id}$。
* $\mu$ 集中在一个大小严格小于 $\lambda$ 的集合上。

第一项蕴含第二项。若第三项失败，函数 $\xi\mapsto p^{-1}\{\xi\}$ 的类和常空集函数的类不同，但都没有任何成员。这里有成员即可在大集上选出所需的 $f$，余处任意补值。故第二项蕴含第三项。用 (1) 处理 $f$ 得第四项，反向由小指标集上的选择作通常的 Łoś 归纳即得第一项。

因此即使 $\mu$ 是某个初等嵌入通过序数种子导出的，若无小集中性，通常的函数商仍不外延。序数函数商作为良序、按真实种子求值的单射，和整个超幂作为传递模型，所需条件不同。

## 4. 不依赖 Prikry 子列

当 $\alpha<\Theta$ 时，可在 $G=P[k]$ 选出同一张 $\sigma$，使它对所有无限子列模型 $M_A$ 中对应的超滤子同时有效。

确实，令 $u=\mu\cap G$，由 [极限模型 13](../limit-models/13-trace-extensions.md) 第 1–2 节在 $G$，且 $\sigma$ 模 $\mu$ 等于一张 $G$ 中的图。改用这张图。

取 $M_A$ 中的 $g:\alpha\to X_A$。由 [极限模型 15](../limit-models/15-sparse-ultrafilters.md)，$\mu_A=\mu\cap M_A$ 是对应超滤子。在 $M_A$ 中单独用第 1 节，得在某个 $H\in\mu_A$ 上 $g$ 值可由一个 $\gamma<\lambda$ 枚举。令 $g_0:\alpha\to\gamma$ 在 $H$ 上给出编号。在 $M$ 中用 (2) 有 $g_0={}_\mu h\circ\sigma$，其中 $h:\rho\to\gamma$。**这张** $h$ 属于共同的 $V_\lambda$。因此等式的成立集在 $M_A$，从而属于 $\mu_A$。解码即得该模型中的 (1)。并未假设 $M_A$ 对 $M$ 中任意 $\rho$ 长的 $X_A$ 成员列封闭。
