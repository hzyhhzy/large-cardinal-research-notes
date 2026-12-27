# 稀疏子列对序数超滤子的限制保持双射

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [主稿 27](../main/27-expanded-sparse.md) 及 [iterations 03](../iterations/03-prikry-presentation.md)、[05](../iterations/05-sparse-iteration.md) 的原始 $M=L(V_{\lambda+1})$ 设置。保留 [12](12-limit-cover.md) 至 [14](14-prikry-commutation.md) 的 $G,\theta,Q$，特别 $Q$ 是首次极限扩张中在 $Z$ 上的种子超滤子。它与主稿 27 中扩张模型 $Q_A$ 的字母相近，本文不使用后者。

给定无限 $A\subseteq\omega$，令

$$
                   M_A=G[\vec x_A]=L(X_A)\subseteq M.
$$

以下 $\mathcal U^R(\delta)$ 指模型 $R$ 内 $\delta$ 上全体可数完备超滤子。**定理。** 对每个 $0<\delta<\theta$，限制

$$
             U\longmapsto U\cap M_A:
           \mathcal U^M(\delta)\longrightarrow\mathcal U^{M_A}(\delta)
$$

为双射。正规性、任意序数指标的完备性、含全部尾段、Rudin–Keisler 比较及严格 Ketonen 比较均双向保持。对 $A\subseteq B$ 两个无限子列，$M_B$ 到 $M_A$ 的对应也就是限制。不用假定 $X_A=X$。

## 1　共同的检验集合

在 $G$ 中记

$$
             \mathcal C_\delta
               =\{v\in\mathcal U^G(\delta):v\text{ 与 } Q\text{ 交换}\}.
$$

[14](14-prikry-commutation.md) 证明取迹是 $\mathcal U^M(\delta)$ 到 $\mathcal C_\delta$ 的双射。

对 $\mathcal U^{M_A}(\delta)$ 同样成立。首先每个 $V\in\mathcal U^{M_A}(\delta)$ 有 $V\cap G\in G$。确切地说，[13 §2](13-trace-extensions.md) 的结论可在 $M$ 中一阶表达为「对每个 $\delta<\theta$ 及每个这样的 $V$，其在 $G$ 上的迹属于 $G$」。这里 $G=L(X_*,J_\omega|\theta)$ 用集合参数相对化。由 [主稿 27](../main/27-expanded-sparse.md) 的 $\Pi_f:M\to M_A$ 保持 $X_*,J_\omega|\theta,\theta$，把全称命题传入 $M_A$。目标中相对化得到的仍是同一个 $G$，不要求 $\delta$ 本身被固定。

其次，14 §2–3 中从对外层可数完备到交换律及其逆向的证明只用同一强迫的泛型性与准确尾判据。这两点对 $\vec x_A$ 在 $G$ 上仍成立。因此 $v\in\mathcal U^G(\delta)$ 对 $M_A$ 可数完备恰好当 $v\in\mathcal C_\delta$。最后，[13 §1](13-trace-extensions.md) 的唯一延拓证明也适用。其所需的旧集列可直接由 $\Pi_f$ 传入「每个 $Y\in G$ 的每个子集都有逐点最终一致的 $G$ 子集列」。也可传入 [12 §3](12-limit-cover.md) 的相应函数版。这些命题都只涉及可相对化的 $G$、集合及序列。

## 2　确实是限制

对 $U\in\mathcal U^M(\delta)$，令 $v=U\cap G$。在 $M_A$ 中取 $v$ 的唯一延拓 $V$。任一 $D\in\mathcal P^{M_A}(\delta)$ 有属于 $M_A$ 的逐点最终一致的旧集列。它也是 $M$ 中的同类表示。两边都按最终在 $v$ 的判据读数，因此

$$
                              V=U\cap M_A .
$$

这同时解决了迹是否属于所求模型的问题。两边经同一 $\mathcal C_\delta$ 对应，故限制是双射。对子列嵌套取复合即可。

由 13 §3 和 14 §4，在各边取到 $G$ 的迹都双向保持正规性、Rudin–Keisler 比较和严格 Ketonen 比较。14 的逆向 Ketonen 证明只用 $G$ 内的 $q$、同一 $\mathcal C_\delta$ 及延拓的唯一性，故对子列亦适用。含全部尾段直接在 $G$ 中检验。

对任一非零序数 $\xi$，超滤子关于 $\xi$ 指标交的完备性等价于每个到 $\xi$ 的函数几乎处处常值。从交失败的见证到函数，只须逐点取最小的失败坐标。由 13 §1 的函数表示，两个外层模型中的这类函数均几乎处处等于一个 $G$ 中的函数，故该性质也由共同的迹决定。特别地，正规测度给出的可测性在 $\theta$ 以下这些模型之间一致。

## 3　比较的限度

这里保留的是旧序数集上的超滤子及其比较。若要比较可数子集空间的细测度，需另处理样本空间在 $M_A,M$ 之间可能变化的问题。这个证明没有把 $M$ 的可数子集当作旧样本，也没有推断 $\theta$ 本身或更高序数有同一双射。
