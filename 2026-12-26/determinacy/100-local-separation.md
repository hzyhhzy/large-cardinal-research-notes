# 第 99 稿的局部组合需求及其强迫检验

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

## 1. 实际需要的更弱假设

[99](99-singular-counterexample.md) 的奇异强极限 $\lambda$ 和 $\kappa=\operatorname{cf}(\lambda)$ 如前，保留 $2^\lambda=\lambda^+$。下列分离性质已经足够。存在

$$
                     \langle e_t:\kappa\to\lambda:t<\lambda^+\rangle
$$

使对每个 $s<\lambda^+$ 有函数 $d_s:s\to\kappa$，且对每个 $i<\kappa$，映射 $t\mapsto e_t(i)$ 在 $\{t<s:d_s(t)\le i\}$ 上为单射。

这相当于说，对任意至多 $\lambda$ 个下标，可以在每个图像 $\{(i,e_t(i)):i<\kappa\}$ 的起头各删一段，使余下的图像两两不交。因为至多 $\lambda$ 个下标都包含在某个真初段中。第 99 稿的 $g_i(t)$ 可作 $e_t(i)$，$d_s(t)=c(t,s)$。以下说明如何去掉对 $c$ 的其他用途。

仍列举策略，各自制作 $W_t,Z_t$。在 $W_s$ 中对全部 $t<s$ 和 $i\ge d_s(t)$，让 II 在 $(i,e_t(i))$ 处与 $Z_t$ 的对应位相反。这些要求不冲突。给定 $t$，把 $t+1$ 写成 $\kappa$ 个递增集 $B_{t,i}$ 的并，每个集大小小于 $\lambda$。如第 99 稿式 (3)，在 $Z_t$ 中每个 $i$ 选出两个 I 位置，在所有 $W_s$、$s\in B_{t,i}$ 中等值，而让 $Z_t$ 在它们上面取非等值。

如此得到同样的三位柱 $P_{t,i}$，有 $Z_t\in P_{t,i}$。对 $s\le t$，当 $i$ 充分大时，$s\in B_{t,i}$，故 $W_s\notin P_{t,i}$。对 $s>t$，当 $i\ge d_s(t)$ 时，也有 $W_s\notin P_{t,i}$。这里只是对每对 $s,t$ 分别取得起始界。

最后取 $\pi:\lambda^+\to\lambda^+$，每个纤维无界。令

$$
                               O_{a,i}=P_{\pi(a),i}.
$$

对任一 $W_s$，**每个** $a$ 都满足当 $i$ 充分大时 $W_s\notin O_{a,i}$。对任一 $Z_t$，有无界多个 $a$ 满足对**全部** $i$ 有 $Z_t\in O_{a,i}$。故原反例进一步只要求每个 $O_{a,i}$ 是**单个三位柱**。这一加强可用于第 99 稿的全部假设情形。

在 $\lambda$ 正则强极限的情形也可以令 $\kappa=\lambda$。取 $2^\lambda=\lambda^+$ 个相异的 $2^\lambda$ 元素，将每个函数的长度 $i$ 初段编码成 $e_t(i)<\lambda$。给定 $s<\lambda^+$，将更早的至多 $\lambda$ 个函数排成长度至多 $\lambda$ 的一列。每个函数的尾段只须躲开在它以前的少于 $\lambda$ 个函数的分歧点。由正则性可同时做到。这里第 99 稿的行棋构造仍有效，因此 [97](97-inaccessible-counterexample.md) 中存在反例的结论另有这个不经商代数的短证。

## 2. 如何在任一 ZFC 宇宙的扩张中得到例子

给定任一不可数正则基数 $\kappa$，取 $\lambda=\beth_\kappa$。这是强极限基数且共尾性为 $\kappa$。若 $\lambda=\kappa$，可改为 $\lambda=\beth_{\kappa+\kappa}$，其中指标用序数加法，以保证 $\lambda>\kappa$。先用大小小于 $\lambda^+$ 的部分函数从 $\lambda^+$ 到旧 $2^\lambda$，按延伸排序，强迫加入一个满射。这种强迫小于 $\lambda^+$ 闭，保持 $\lambda^+$ 和全部长度至多为 $\lambda$ 的旧序数列，不增加这种长度的序数列。故强迫后 $2^\lambda=\lambda^+$。

再作一次下述通常的方块强迫。条件是以某个极限序数 $\delta<\lambda^+$ 为顶点的相干列

$$
         \langle C_\alpha:0<\alpha\le\delta,\ \alpha\text{ 为极限序数}\rangle .
$$

每个 $C_\alpha$ 是 $\alpha$ 的 club，序型至多 $\lambda$。若 $\beta$ 是 $C_\alpha$ 的真极限点，则 $C_\beta=C_\alpha\cap\beta$。较强条件将已有列在末端继续延长，不改已有值。

任一条件均可把顶点从 $\delta$ 延至 $\delta+\omega$，在新顶点取 $\{\delta+n:n<\omega\}$。在长度至多 $\lambda$ 的连续递增建造中，记各步顶点为 $\delta_j$，要求严格递增。在每个极限步 $i$，取以前诸条件的并，再给新顶点 $\delta_i=\sup_{j<i}\delta_j$ 指定

$$
                               C_{\delta_i}=\{\delta_j:j<i\}.
$$

它的序型至多 $\lambda$，其真极限点恰是以前极限步的顶点，故上述安排相干。这里连续性要求是在我们自己的建造中遵循这一极限规则，并未要求所有可能的条件链都已有下界。

对任一界 $\beta<\lambda^+$，把顶点提到 $\beta$ 以上是稠密要求。按 $\beta$ 归纳即可。后继步使用延长 $\omega$ 的方法，极限步沿长度至多 $\lambda$ 的共尾列逐一越过以前的界，在中间极限按上述规则继续，末尾如恰到 $\beta$ 就再延一次。同样的极限规则允许依次满足至多 $\lambda$ 个任意稠密开要求。故没有新的长度至多为 $\lambda$ 的序数列，$\lambda^+$ 仍是基数，$2^\lambda=\lambda^+$ 继续成立。

泛型并是覆盖全部极限点的相干列。它不可能有一条贯穿的 club，因为 $\lambda^+$ 中任一 club 都有某个真极限初段序型严格大于 $\lambda$，而所有指定的 $C_\alpha$ 都不允许这一点。这证明了 $\square_\lambda$。由 [Todorčević 的着色结果，见 Lemma 3.14(2)](https://papers.assafrinot.com/paper36.pdf#page=13)，在此扩张中有第 1 节需要的分离族。

两步强迫均不加实数，且保持所有至多 $\lambda$ 长的旧序数域游戏的普通策略，只要这些策略能由至多 $\lambda$ 长的序数列编码。这里反例的**规则本身**包含 $\lambda^+$ 多项，不需要是旧规则。此处结论是任一 ZFC 宇宙均有强迫扩张使任意新规则的全称确定性断言失败。
