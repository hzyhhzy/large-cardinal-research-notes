# 106　把预测问题的颜色降到临界列上确界以下

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[105](105-history-prediction.zh-CN.md)用比较秩给出正则颜色，界在 $h$ 上方。这里仅使用[主线第 63 篇](../main/63-countable-test.zh-CN.md)的限高禁令，得到严格小于 $h$ 的颜色，预测上界就足够产生矛盾。未获得无条件的上界预测法。

## 1　可读的历史，下一项由一张图移动

假设 $\Lambda$ 封闭，$q:V_\Lambda\to V_\Lambda$ 是初等自图，临界点 $c<h$，且 $q(h)=h$。假设

$$
S=\{L<\Lambda:\exists p:V_{h+1}\to V_{L+1}\ \text{初等},\ \operatorname{crit}(p)=h\}
$$

无界。置 $\delta=\sup_{n<\omega}q^n(c)$。由于 $S$ 非空，$h$ 封闭，故 $\delta<h$。本篇用 $\delta$ 表示临界列上确界，目标位置改用 $\xi$。

对 $L\in S$ 令 $C_L\subset\delta$。其成员为下列条件下所有可能的 $\operatorname{crit}(t)$。

* 取任一如上 $p$，$U_p=\{A\subseteq h:h\in p(A)\}$。
* $t:V_h\to V_h$ 是非平凡初等自图，$\sup_{n<\omega}t^n(\operatorname{crit}(t))=\delta$，且 $\operatorname{Fix}(t)\in U_p$。

**事实一。** $C_L$ 包含 $q^n(c)$ 的一条尾列。更强地，对每张单独给定的 $p$ 都成立，但尾列从何处开始可随 $p$ 而变。

对给定的 $p$，在足够大的 $q$ 不动高度 $\Gamma<\Lambda$ 取 $Q_n=q^n(q\restriction V_\Gamma)$。充分晚的 $Q_n$ 固定 $h$ 和 $\rho_h(U_p)$，故固定 $U_p$。由可数测试的对角引理，$t=Q_n\restriction V_h$ 满足 $\operatorname{Fix}(t)\in U_p$。其临界列就是 $q^m(c)$ 从 $m=n$ 起的尾列。

**事实二。** 对每个 $d\in C_L$，有一张 $V_L$ 初等自图 $s$ 固定 $h,\delta$，临界点为 $d$，且在 $[d,\delta)$ 没有不动点。

取定义见证 $t,p$ 并置 $s=p(t)$。它延伸 $t$，由固定点条件 $s(h)=h$。对 $x<\delta$，若 $s(x)=x$ 且 $x\ge d$，则 $s^n(d)\le x$ 对一切 $n$ 成立，矛盾。$s$ 固定 $\delta$，因为它把自身临界列送到这一列的尾列。

以下将 $S$ 中序号为后继的成员按递增枚举为 $L_\xi$。如第 105 篇，历史 $(C_{L_\zeta}:\zeta<\xi)$ 是 $V_{L_\xi}$ 内从 $h,\delta$ 唯一确定的集合。定义

$$
a(\xi)=\min C_{L_\xi}.
$$

对任意 $\xi$，在 $V_{L_\xi}$ 中由 $h,\delta$、上述历史以及有限多个小于 $a(\xi)$ 的序数唯一定义的每一个小于 $\delta$ 的序数都严格小于 $a(\xi)$。否则事实二中的图既固定它又移动它。这里连 $\delta$ 本身也可作已知参数。

## 2　固定在一条实际尾列上的常颜色

把 $c_n=q^n(c)$。第一节只要求逐点取 $p$，已经给出

$$
\forall\xi\quad\exists n\quad\forall m\ge n\quad c_m\in C_{L_\xi}.
\tag{1}
$$

对任何无界位置集 $A\subseteq\Lambda$，有一个 $n$ 使下式的集合在 $\Lambda$ 中无界。

$$
\{\xi\in A:\forall m\ge n,\ c_m\in C_{L_\xi}\}
$$

否则每个 $n$ 有一个最小上界，取可数个上界的上确界即与 (1) 矛盾。这是只用了临界列的、真实存在的共同颜色。它不能马上用于事实二中的定义障碍，因为 $\langle c_n:n<\omega\rangle$ 不能作为被保护的额外参数。事实上任何临界列上确界为 $\delta$ 的图都不可能固定这张共尾列。

## 3　更稠密的必要条件

固定 $b<\delta$，取位置集 $A=\{\xi:a(\xi)>b\}$。若 $A$ 有界，在充分大的位置 $a(\xi)\le b$。由事实二，每个这样的 $\xi$ 所给的自图不能固定 $b$。这并不违背 (1)，因为 $b$ 未必能从 $h,\delta$ 和早期历史定义。若 $b$ 恰能如此一致定义，则 $A$ 必含所有充分大的位置。这说明只靠有限多个预先指定的低序数作预测时遇到的障碍。

也可以直接照第 105 篇，以小于 $\delta$ 的颜色 $a(\xi)$ 作闭点筛选。记 $B_\alpha$ 为第 $\alpha$ 轮仍无界出现的颜色集。由 (1)，每个 $B_\alpha$ 至少有一个成员小于某个 $c_n$。若 $\mu\in B_{\alpha+1}$ 且 $\alpha<\mu$，则

$$
\sup(B_\alpha\cap\mu)=\mu .
$$

因为对任意 $\zeta<\mu$，在 $B_\alpha$ 中取大于 $\zeta$ 的最小者，取足够晚的第 $\alpha+1$ 轮 $\mu$ 色位置，第一节表明这个最小者严格小于 $\mu$。同理，只要 $\alpha<\mu$，集合 $B_\alpha$ 必须在 $\delta$ 中无界，否则其上确界本身即为禁止的预测值。

最后一个条件比只排除 $a(\xi)$ 本身可定义强。但在筛选下标达到 $\mu$ 时，不能无条件继续带着下标 $\alpha$ 作参数。即使颜色已从 $K_h$ 降到 $\delta<h$，这个下标障碍仍在。
