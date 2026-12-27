# 用闭点替代标记，以及一条可在 ZF 中递归的反射阶梯

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

设存在最小 rank Berkeley 基数 $\delta$。预先取足够高的起始参数 $h$，要求所用自图固定 $h,\delta$、临界点小于 $\delta$、域高于 $h+\omega$。依[有限标记](../obstructions/27-rank-berkeley-finite-obstructions.zh-CN.md)，$h$ 可取得使这些图的临界列都共尾于 $\delta$。本文只陈述必要条件。

## 1. 允许仅保持一个闭点

记 $R_i$ 为高于 $h$ 的第 $i$ 个无限正则基数，从零起编号。存在任意高的正则基数是 rank Berkeley 的已知推论，见 [Goldberg，Theorem 2.20](https://arxiv.org/pdf/2106.05916#page=11)。令 $d(\alpha)$ 为所有满足

$$
p:V_\eta\longrightarrow V_\eta\ \text{初等},\qquad
\eta>\alpha+\omega,\qquad p[\alpha]\subseteq\alpha
$$

以及开头几项约束的图的最小临界点。空时填 $\delta$。由可点名 $\alpha$ 保证这一最小值小于 $\delta$。对每个 $i$，令 $c_i$ 是使 $d(\alpha)=c_i$ 在共尾性 $R_i$ 的 $\alpha$ 中无界反复的最小值。取界的替代论证保证其存在。

若 $i<j$，在任意高的 $\alpha$ 取 $\operatorname{cf}\alpha=R_j,\ d(\alpha)=c_j$，令 $p$ 见证。$\alpha$ 下的 $p$ 闭点包含一个闭无界集，因为可迭代上界可数次。闭点中有任意高的共尾性 $R_i$ 的点，做一条长 $R_i$ 的递增列再取上确界即可。故

$$
c_i\le c_j.
$$

于是存在末平台，记其最小起点 $\sigma$、终值 $\kappa$。这里后者是不可数正则基数。

设 $j>\sigma$，在充分高的 $\alpha$ 处取 $\operatorname{cf}\alpha=R_j,\ d(\alpha)=\kappa$，并令 $p$ 如上。则

$$
\boxed{p(\sigma)\ge j.}
$$

给定这个 $j$，可先要求在所有 $i\in[\sigma,j]$ 上，真实值 $d(\beta)$ 对充分高的共尾性为 $R_i$ 的 $\beta$ 均至少为 $\kappa$。这是集合多个界，只须让 $\alpha$ 超过它们。

令 $\widehat d$ 为 $V_\eta$ 局部计算的版本，找不到见证时仍置 $\delta$。只接受再有额外 $\omega$ 余量的记录，以令相关见证真值绝对，必要时一律将初等性用逐公式满足关系作直接编码。则 $\widehat d(\beta)\ge d(\beta)$。对于 $\alpha$ 以下充分高的 $p$ 闭点 $\beta$，又有 $\widehat d(\beta)\le\kappa$。确实，$p$ 在 $\alpha$ 以下的不动点无界，取一个 $\beta+\omega\cdot 3$ 以上的不动极限高度，限制即可。

对每个相关的 $i$，令

$$
M_i=\liminf_{\beta\to\alpha,\ \operatorname{cf}\beta=R_i}
\widehat d(\beta).
$$

空缺时置 $\delta$。对 $\sigma\le i<j$，有 $M_i=\kappa$。对 $i=\sigma$ 和 $p(i)$，有 $p(M_i)=M_{p(i)}$。这一点不能简单依赖 $p(\alpha)=\alpha$，这里允许 $\alpha$ 被移动。严格做法是先固定下端 $\xi<\alpha$，在每个上端 $\nu<\alpha$ 求区间 $[\xi,\nu)$ 内的相应最小值。上端趋向 $\alpha$ 时，递减的最小值终于恒定。由于 $p[\alpha]$ 在 $\alpha$ 内共尾，像端在 $[p(\xi),p(\nu))$ 上给出相同变换。再令 $\xi$ 增至 $\alpha$，此次最小值非降且至多为 $\delta$，由 $\operatorname{cf}\alpha>\delta$ 再次终于恒定。故若 $p(\sigma)<j$ 就有 $p(\kappa)=\kappa$，矛盾。

更一般地，$\alpha$ 以内不可能有无界多闭点的共尾性等于 $R_{p(\sigma)}$。否则利用局部限制，$M_{p(\sigma)}\le\kappa$。特别地，若 $\alpha$ 本身为正则基数，则 $R_\sigma<\alpha$ 给出 $R_{p(\sigma)}=p(R_\sigma)<\alpha$，立刻违反上式。

注意不能从一个较高的正则不动点直接推出其上方任意共尾性较小的 $\alpha$ 都含有这种无界多闭点。闭点数足够多时仍可能集中在 $\alpha$ 的某个真初段。

## 2. 反射阶梯

这一节不用共尾性的分类。称 $\theta$ 上的图合格，如果它是 $V_\theta$ 的初等自图，满足开头各条件。取 $D_0$ 为所有足够高的极限高度。若某一步只取单位余量会使外部真值编码有歧义，下述定义统一要求下方测试高度追加 $\omega\cdot 3$ 后仍在上限以下。

递归定义递减类 $D_i$ 和其上出现的颜色集

$$
P_i=\{c<\delta:\text{任意高的 }D_i\text{ 成员上有临界点 }c\text{ 的合格图}\}.
$$

$D_{i+1}$ 在 $D_i$ 上加条件

$$
\forall c\in P_i\quad
\{\nu\in D_i\cap\theta:\nu\text{ 上有临界点 }c\text{ 的合格图}\}
\text{ 在 }\theta\text{ 共尾}.
$$

极限取交。在所有 $D_i$ 的定义内也可先要求各高度自身为 $h$ 以上的极限基数，以便给低记录留足余量。

每个候选高度都有合格图。在高处取固定 $\theta,h,\delta$ 的图再限制至 $V_\theta$ 即可。此后具体取 $D_0$ 为所有足够大的极限基数。

上述递归可在 ZF 内作任意集合长。给定 $P\restriction i$ 后，$D_j\cap(\theta+1)$ 对 $j\le i$ 是普通的集合长有界递归，不需要求真类真值。然后用同一固定公式量化所有 $\theta$ 来判定 $P_i$。由替代递归得所需的 $P$ 序列。每一层候选类都包含闭无界类，因为加入的每个条件是某个可定义无界类的极限点条件。给定集合多的这种条件，可从任一界开始，逐个取每一类里高于当前界的第一点，把所得集合的上确界再增大，重复可数次。不使用选择。于是每个 $P_i$ 非空，实际在 $\delta$ 中无界，因为各处可预先要求任意小于 $\delta$ 的临界点下界。

递减的 $P_i$ 序列最终恒定，写 $P_*$ 为终值，$\tau$ 为最早达到终值的指标。只须对每个被排除的序数取最早排除阶段，再由替代取共同界。

对于给定 $i$，取充分高的 $\theta\in D_i$，则 $V_\theta$ 由同一递归计算的 $P_j$ 对所有 $j<i$ 都正确。确实，正实例在 $\theta$ 下有无界多见证，负实例有全宇宙的共同界可置于 $\theta$ 以下。对 $j$ 归纳，下方 $D_j$ 判断与见证都绝对。为免 $V_\theta$ 处理长递归时的替代问题，可把有界递归写成小秩的表格，逐个 $\nu<\theta$ 判定 $D_j$，只量化真值码的每一有限公式。取 $\theta$ 为大于 $i$ 的极限基数即可使所有所需表格属 $V_\theta$。

于是当 $p$ 是 $\theta$ 上的合格图，$j<i$ 且 $p(j)<i$ 时，

$$
p(P_j)=P_{p(j)}.
$$

这里 $i$ 本身不必被固定，只分别使用两个阶段的正确性。令 $m=\min P_*$。对任意 $i>\tau$，在任意高的 $\theta\in D_i$ 都可找到临界点 $m$ 的合格图，且在充分高处必有

$$
p(\tau)\ge i.
$$

否则 $p$ 固定 $P_*$，与移动其最小元矛盾。

## 3. 对角后发生严格跳跃

另取闭无界类 $D^\star$ 中的高度 $\theta$，要求 $\theta\in D_i$ 对所有 $i<\theta$ 同时成立，且超过此前每一阶段的负实例界。精确地写成对所有 $i<\theta$ 都有 $b(i)<\theta$，其中 $b(i)$ 是 $P_i$ 负实例的统一上界。这种 $\theta$ 无界，按上节在当前界以下加入各项要求，反复可数次即可。

在充分高的 $D^\star$ 成员上，$V_\theta$ 从自身递归得到的最终值就是 $P_*$。所以该域中所有合格自图都固定 $P_*$，临界点严格大于 $m$。最小值从 $m$ 跳升。不能用各个 $D_i$ 上 $m$ 无界反复，就断言它在 $D^\star$ 上也有实例。

可把 $D^\star$ 又作下一轮起始类。在固定有限轮的讨论中各轮都是可定义类。这里没有给出一条统一的真类迭代公理，亦没有证明 rank Berkeley 矛盾。
