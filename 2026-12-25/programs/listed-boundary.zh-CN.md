# 一张图能看见多少旧图

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[统一列举障碍](../extensions/104-no-listed-rows.zh-CN.md) · [可数检测](../main/63-countable-test.zh-CN.md) · [保留闭合并削减可见范围](weave.zh-CN.md)

## 一　足以排除的条件

取 $\mathsf{ZF}(J)$，其中的 $J$ 列出若干自嵌入。假设有一个索引 $t$，$e=j_t$ 在某个局部谓词 $A$ 的语言下非平凡初等。若可由 $A$ 和 $e$ 固定的参数，统一读出以序数 $\alpha$ 为索引的自图 $p_\alpha$，且各临界点 $\kappa_\alpha$ 无界，就有矛盾。为统一处理，下面包括一个对证明强度有用的简化。

只需任一**单个**可从 $A$ 和固定参数唯一读出的临界点 $i$ 与高图 $p:V_{i+1}\to V_{L+1}$，满足

$$
i>\sup_{n<\omega} e^n(\operatorname{crit}(e)).
$$

当仅有参数化表、未必有无参数的单个 $i$ 时，改用整张表并让低图尾项固定 $i$。具体地，把每个出现过的临界点 $i$ 对应到最小的那个 $\alpha$，取 $p_\alpha$ 限制到 $V_{i+1}$，这给出在 $A$ 中统一定义的表。所有这些集合大小限制的完整初等性均由固定的满足关系公式得到。一个自图把 $V_{i+1}$ 送到 $V_{L+1}$，固定内部自然数，故公式码逐点正确搬运。即使在非标准模型内，也没有把外部初等模式误用成全宇宙真值。

由第 63 篇，对每个 $i$ 唯一制成超滤列 $\vec D_i$。它排除任何临界点小于 $i$ 且固定 $i,\vec D_i$ 的足够高非平凡初等自图。取一个 $i$ 高于上式的可数上确界。再取 $e$ 固定的极限高度 $\gamma>i+\omega$，以 $Q=e\restriction V_\gamma$ 作首图。每张 $Q_n=e^n(Q)$ 都固定由 $A$ 在 $V_\gamma$ 内保留下来的记录集 $\{(i,\vec D_i)\}$，其临界点仍小于 $i$。在此处记录集应该先用全域的定义形成，再截入 $V_\gamma$。无需较小高度正确算出所有超滤秩。

若某序数被无穷多 $Q_n$ 移动，取最小者。$e$ 把序列送到尾列，故固定该序数，首图随即固定它，沿 $e$ 搬运得到全部各图都固定它，矛盾。特别地某个尾项同时固定 $i$ 及相应的 $\vec D_i$，与可数检测冲突。

这个反证使用保留表的关系能读出一张临界点无界的表。单有每个下标都存在各自的图，没有联合的表，还不满足前提。

## 二　逐版代入

下表中 $p_\alpha$ 表示已知观察者能读出的行。第一列的观察者及相关索引形式均可在局部谓词内直接指明。每个 $p_\alpha$ 的临界点都大于 $\alpha$。

| 原规则 | 观察者 $t$ | 可读的 $p_\alpha$ |
| --- | --- | --- |
| [Rim](rim.zh-CN.md) | 后段第 0 行 | 前段第 $\alpha$ 行 |
| [Facet](facet.zh-CN.md)，$k\ge2$ | $(1,0,\ldots,0)$ | $(0,\ldots,0,\alpha)$ |
| [Scatter](scatter.zh-CN.md) | 长度 2 的全零词 | 长度 1 的词 $(\alpha)$ |
| [Canopy](canopy.zh-CN.md) | 零元树 | 原子 $\bar\alpha$ |
| [Glyph](glyph.zh-CN.md) | 空节点 | 原子 $\bar\alpha$ |
| [Rib](rib.zh-CN.md) | 空列、标签 $\bar0$ | 原子 $\bar\alpha$ |

因此这些理论不相容。只须用各版回读方向，得到有证书的输入有界。Facet 随输入增加宽度的版本也在此内，因为只须读回宽度 2。双分组试验 [Duet](duet.py) 中空标记行看见全部原子行的做法也存在这个问题。各版的小图样本都只证明有限多个具体输入有解。

## 三　未被这个论证排除的情形

在 [Prism](prism.zh-CN.md) 中，第 $\tau$ 行在初等性条件中仅见 $\alpha<\tau$ 的图。对 $\theta=\kappa_\tau$，有 $\tau<\theta$、$\kappa_\alpha<\theta$ 和 $j_\alpha[\theta]\subseteq\theta$。由 $\theta$ 正则，已列出的这些行的临界点甚至有一个共同的严格小于 $\theta$ 的界。限制到 $V_\theta$ 后，$\tau$ 也仍小于 $\theta$。这不直接满足上述禁令。这里并未排除经其他定义从先前谓词中制造额外高图的可能。

特别要当心两张图之间的作用方向。设 $p$ 保持 $q$ 作为谓词，$\operatorname{crit}(p)=h$，$\operatorname{crit}(q)<h$，且 $q[h]\subseteq h$。取低图应用尾项可令 $q(h)=h$。此时 $pq=qp$，若 $\beta<p(h)$ 也由 $q$ 固定，则

$$
D_\beta=\{A\subseteq h:\beta\in p(A)\}
\quad\text{满足}\quad
A\in D_\beta\ \Longleftrightarrow\ q(A)\in D_\beta .
$$

这仅约束落在逐点像内的集合。$q(D_\beta)$ 对额外子集的判断仍可能与 $D_\beta$ 不同。故无法由上式递推 $q$ 保留可数列的全部超滤。相关移位行为见[主线第 75 篇](../main/75-shift.zh-CN.md)。
