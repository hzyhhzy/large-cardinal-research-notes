# 92　高处世界的一条闭无界集就足以排除所有非平凡自图

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[第 91 篇](91-many-images.zh-CN.md)给出的 $V_\delta$ 有许多同临界点自图。若把“允许任意给定的一个闭无界集”也放在这个高处世界，情况则完全相反。本篇在 ZF 中证明该障碍。外加谓词是实际的 $C\subseteq\delta$，不要求它属于 $V_\delta$。

## 92.1　一个局部判据

设 $V_\tau\models\mathrm{ZF}$，其中有初等嵌入

$$
p:V_{h+1}\longrightarrow V_{L+1},\qquad\operatorname{crit}(p)=h .
$$

则有一列序数 $(a_n:n<\omega)\in V_\tau$，使得任何初等自图 $u:V_\tau\to V_\tau$ 若固定 $h$ 和每个 $a_n$，就逐点固定 $V_h$。

在 $V_\tau$ 中应用[主线第 63 篇](../main/63-countable-test.zh-CN.md)，取其测试列 $D_n$，令 $a_n=\rho_h(D_n)$。若 $u$ 固定 $h$ 与各 $a_n$，则它固定每个 $D_n$。这里 $\rho_h$ 是由 $h$ 定义的集合秩函数。比较引理同样适用，因为证明只计算 $h$ 上的超滤及取值于 $h$ 的函数商，所需的 $u$ 片段是 $V_\tau$ 中的集合。若 $u$ 在 $V_h$ 上非平凡，则对角取色给出每个 $D_n$ 都含该限制的不动点集，与测试结论矛盾。

这个判据还可在两模型间搬运，不必在对象语言中量化 $V_\tau$ 的类自图。具体地，只搬运“有一列 $D_n$，其秩列为 $(a_n)$，没有非平凡的 $V_h$ 自图的不动点集属于每个 $D_n$”。这是关于集合的一阶断言，适用于全部外部的 $V_h$ 自图。

## 92.2　逐点固定一条共尾轨道的自图

设 $V_\lambda,V_\delta$ 都满足 ZF，

$$
G:V_\lambda\longrightarrow V_\delta
$$

初等且 $G[\lambda]$ 在 $\delta$ 共尾。再设 $V_\lambda$ 中有无界多个满足 92.1 前提的 $h$。若初等自图 $u:V_\delta\to V_\delta$ 逐点固定 $G[\lambda]$，则 $u$ 恒等。

事实上，给定这样的 $h$，在 $V_\lambda$ 中取一列 $a_n$，把相应一阶断言沿 $G$ 搬运。$u$ 固定 $G(h)$ 和每个 $G(a_n)$，故 $u$ 逐点固定 $V_{G(h)}$。这些 $G(h)$ 共尾，结论成立。这里只逐次使用一个 $h$，没有同时选择无界多列测试。

## 92.3　单个闭无界集

再假定 $\lambda<\delta$，且 $V_\delta$ 中的 $\lambda$ 本身也满足 92.1 的前提。令 $(b_n:n<\omega)$ 为 $\lambda$ 的那列测试秩。取

$$
B=\{\omega\cdot\xi+1:\xi\in G[\lambda]\}
 \cup\{\omega\cdot\lambda+2\}
 \cup\{\omega\cdot b_n+n+3:n<\omega\}.
$$

各值都小于 $\delta$，因为 $V_\delta\models\mathrm{ZF}$。取 $C$ 为 $B$ 在 $\delta$ 内的闭包。它是闭无界集，新增的点全是极限序数，因此由后继位置可无损读回三项数据。

**定理。** $(V_\delta,\in,C)$ 没有非平凡初等自图。

若 $u$ 是这样一张图，它保持由谓词定义的 $G[\lambda]$，也固定 $\lambda$ 和每个 $b_n$。由 92.1 它逐点固定 $V_\lambda$。现在对任意 $\xi<\lambda$，$G(\xi)$ 由条件“在 $G[\lambda]$ 中位于其之前的点的序型是 $\xi$”唯一定义。这里每个有界初段是真集合，其序型在 $V_\delta$ 中可计算。故 $u$ 固定每个 $G(\xi)$。由 92.2 它恒等。

反证中不需要自图在 $\delta$ 上的临界点预先有任何上界，甚至不需要它在 $V_\delta$ 以上延伸。

## 92.4　应用范围

[第 90 篇](90-fixed-bounds.zh-CN.md)中的每个 $G$ 和 $\delta$ 都满足本篇条件。因为 $V_\lambda$ 中有无界多个 extendible 高度，$V_\delta$ 中由 $G$ 的初等性有同样结论。$\lambda$ 本身在外部是 extendible，故由 90.2 在 $V_\delta$ 内也是。

因此即使 [91.1](91-many-images.zh-CN.md) 那些自图把临界点 $\lambda$ 送得任意高，仍有同一个闭无界集排除所有保持它的自图。特别是 $e(j_i)\restriction V_\delta$ 把轨道 $G[\lambda]$ 映入自身，并不保持这条轨道作为一阶谓词。前者仅为正向包含，后者连“某点是第 $\xi$ 个元素”也一并保持。
