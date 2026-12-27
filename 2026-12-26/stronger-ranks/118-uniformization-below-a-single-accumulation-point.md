# 118　把 116 的统一化移到一个自聚点以下

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[117](117-a-power-set-of-transitive-models-with-common-actions.md) 的无限长度结论其实只需 $\mathsf{Span}$。这里不需要证明首跳集在自己的自聚点处属于原来的临界点测度。只要把一张足够完备的测度转移到这些首跳上即可。

设 $\mathsf{Span}(d,L,H)$。给定 $\tau<L$，先按 115 第一节在必要时换一次起点，使 $\tau<d$。仍写 $S$ 为首跳集。因为 $S$ 平稳，可取

$$
                   B\in S\cap\operatorname{Lim}(S),\qquad
                   h_*(d)=B,\quad h_*\in H.
$$

$B$ 封闭，故 $S\cap B$ 有序型 $B$。记其递增枚举为 $r:B\to S\cap B$。令

$$
                        U_*=r_*(h_*(D)).
$$

这是 $B$ 上非主超滤，含 $S\cap B$ 和所有尾段，且对任意 $I\in V_B$ 编号的交封闭。后一项由 $D$ 在 $d$ 处的相应交封闭经 $h_*$ 搬运，再取推前得到。这里没有用到 $U_*$ 正规，也没有得出 $S\cap B\in h_*(D)$。

在 [116](116-uniform-control-for-many-disjoint-intervals.md) 中只改动第一节，改成在 $S\cap B$ 上取 $m_Q(A)$ 的 $U_*$ 常值。各张 $Q$ 仍作用于原来的完整 $V_L$，无需它们都保持 $U_*$。对每个 $\alpha<B$，取位于 $(\alpha,B)$ 内的首跳 $B'$。凡 $l(d)\le\alpha$ 的那些 $l,t$，仍可由 $V_{B'+\omega}$ 的子集编号。因为 $B'+\omega<B$，这个下标集合在 $V_B$ 内。因此 116 式 (2) 得到 $C_\alpha\in U_*$。接着按原递归取 $\tau$ 个区间，都在 $B$ 以下。此处 $\tau<d<B$，所以交的大小以及前面各端点的上确界都没有问题。

116 第二至四节、117 的全部模型构造和末尾的高处截断照旧进行。于是

$$
                 \boxed{\mathsf{Span}(d_0,L,H_0)
                         \quad\Longrightarrow\quad
                 V_L\models\text{117 的任意序数长度结论}.}
$$

原始临界点写成 $d_0$，以免同换起点后的 $d$ 混淆。输出中 $\tau<d$ 仍然成立。这个修正消除了 117 对于无限长度保留的 $\mathsf{Row}$ 上界要求。

更精确地，如果 107 中的第一族只要求首跳无界，同时有任意高的首跳自聚点，仍可完成以上证明。若只要固定的 $\tau$，则一个能容纳换起点和全部区间的自聚点就够了。
