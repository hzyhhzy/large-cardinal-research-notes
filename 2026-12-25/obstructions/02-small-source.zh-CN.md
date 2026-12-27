# 小源图直接给出超滤良序和序数商良基性

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇采用 ZF。此处的思想来自 Kunen 的取交法，可对照 G. Goldberg 的 [Measurable cardinals and choiceless axioms](https://arxiv.org/pdf/2106.05916) 第 3.4 至 3.7 条。下面给出在本项目假设下直接适用的推导。

## 一　一个小源嵌入引理

设 $h$ 是[封闭高度](../main/00-baseline.zh-CN.md)，

$$
\pi:V_{\bar\theta}\longrightarrow V_\theta,\qquad
\bar\theta<h,\qquad \pi(d)=h
$$

初等。取序数 $\bar\delta,\bar\eta$，且 $\bar\theta$ 超过 $d,\bar\delta,\bar\eta$ 各自加 $\omega$ 的结果。令 $\delta=\pi(\bar\delta)$，$\eta=\pi(\bar\eta)$。则

1. $\delta$ 上所有 $h$ 完备超滤组成的集合可良序。
2. 对 $\delta$ 上任一 $h$ 完备真滤子 $F$，$\eta^\delta/F$ 按 $[f]<[g]$ 当且仅当 $\{\alpha:f(\alpha)<g(\alpha)\}\in F$ 定义的严格关系良基。

证明时在外部对 $\bar\delta$ 上每个 $d$ 完备真滤子 $D$ 考察

$$
Y_D=\bigcap\{\pi(X):X\in D\}.
$$

每个 $\pi(X)$ 都在 $h$ 完备真滤子 $\pi(D)$ 中，且 $D$ 在 $h$ 的有界秩内。下面直接验证 $Y_D\in\pi(D)$。对 $\beta<\delta$，写

$$
t_\beta=\{X\in D:\beta\in\pi(X)\}.
$$

不同 $t_\beta$ 由其首现位置良序，其数目严格小于 $h$。否则低秩集合 $\mathcal P(D)$ 中有一个长 $h$ 的单射序列，反取序号违反封闭性。按这些型将 $\delta$ 分成少于 $h$ 块。每个型 $t\ne D$ 的块都不与某个 $\pi(X)$ 相交，所以该块的补集属于 $\pi(D)$。这是逐个证明补集属于滤子，无需为各型同时选择 $X$。将这些补集取交就得 $Y_D\in\pi(D)$。

令 $b_D=\min Y_D$。若 $D,D'$ 是不同的超滤，取某个互相判断相反的 $X$，则 $b_D,b_{D'}$ 在 $\pi(X)$ 中的归属不同。故 $D\mapsto b_D$ 是小源全体此类超滤到序数的单射。按 $b_D$ 排序，得到小源全体此类超滤的良序。虽然计算 $b_D$ 时使用了外部的 $\pi$，这个**排序关系本身**的秩只超过 $\bar\delta$ 有限层，故已属于 $V_{\bar\theta}$。由初等性，$V_\theta$ 认为 $\delta$ 上全体 $h$ 完备超滤可良序，这个判断在实际宇宙中正确。

同理，给定真滤子 $D$，对 $\bar\delta\to\bar\eta$ 的函数取

$$
[f]_D\longmapsto\pi(f)(b_D).
$$

它对等价类定义良好，且将严格比较送到序数的严格比较。所以外部的商关系良基。这个判断关于商集合的所有子集，只需保留有限层秩余量，故 $V_{\bar\theta}$ 内正确。再由初等性得到第 2 条。

## 二　应用于 $G(h)$

由[第 5 篇](../main/05-moving-heights.zh-CN.md)，任意充分高的目标 $\theta$ 都有第一节所需的 $\pi$。取 $\delta=\eta=h$ 即知 $h$ 上全部 $h$ 完备超滤可良序，并且其函数商 $Q_U$ 均良序。

事实上可同时指定任意 $\delta,\eta$。用序数对按最大分量优先、再按字典序的规范良序将 $h,\delta,\eta$ 通过两次配对编成一项 $\xi\ge\max\{h,\delta,\eta\}$，取 $\theta=\omega\cdot(\xi+3)$。在 $V_\theta$ 中，$\xi$ 是唯一使 $\omega\cdot(\xi+2)+n$（$n<\omega$）共尾于全部序数的序数。所用序数运算均能在这个秩段中计算，因为每个所需值和相关的递归图均严格低于 $\theta$，对任一有限层编码也有余量。解码所需的带序先段和序同构同样有足够余量。故 $\delta$ 和 $\eta$ 都在 $\pi$ 的值域中，并在源和目标处均有第一节所需余量。于是 $G(h)$ 蕴涵所有序数上全部 $h$ 完备真滤子都是任何序数长度的良基滤子。

若只在某个 $V_H$ 内有 $G(h)$，上述结论相应地对 $\delta,\eta<H$ 成立。例如[第 6 篇](../main/06-marked-reindex.zh-CN.md)的 $K(h,H)$ 已足以保证 $h$ 上 $h$ 完备超滤集合可良序，$Q_U$ 良序。

## 三　应用于局部测度的求和

设 $U$ 支持 $h$ 处的 [UR](../main/00-baseline.zh-CN.md)。两列 $w_\alpha,v_\alpha\subseteq\mathcal P(\alpha)$ 不一定是滤子。记

$$
\Sigma_Uw=\{X\subseteq h:\{\alpha:X\cap\alpha\in w_\alpha\}\in U\}.
$$

则

$$
\boxed{\Sigma_Uw=\Sigma_Uv\quad\Longleftrightarrow\quad
\{\alpha:w_\alpha=v_\alpha\}\in U.}
$$

若不相等处属 $U$，取局部非空族 $B_\alpha=w_\alpha\triangle v_\alpha$。把整列作为一个谓词。选取一行回应，公共临界点 $d$，端点集 $S\in U$。因为 $S$ 中成员与 $d$ 对「$B$ 非空」的判断相同，$B_d$ 非空。任选 $Y\in B_d$，令 $X=\bigcup_{t<h}k_t(Y)$。由同行吸收及 $k_t(Y)\cap d=Y$，在 $t\in S$ 处 $X\cap t=k_t(Y)\in B_t$。所以 $\Sigma_Uw,\Sigma_Uv$ 对 $X$ 判断相反。逆向立即成立。

若局部正规测度的集合在 $U$ 几乎处处可良序，先把每个位置的全部可用良序组成一列，再用保持它的行，在临界点任选一个良序，搬到全部端点。于是 $U$ 几乎处处得到统一选定的局部良序。它们的序型都小于 $h$，由封闭性可知。把局部正规测度按这些良序取序号，就把所有 $\Sigma_Uw$ 形式的正规测度（要求 $w_\alpha$ 几乎处处正规）单射到 $Q_U$。这一步由上式给出定义无关性和单射性，不需要选择任何代表。若 $G(h)$ 成立，沿任一固定目标的末图可在端点处反射局部超滤的可良序性，因此对应的轨道超滤 $U$ 符合这个附加条件。
