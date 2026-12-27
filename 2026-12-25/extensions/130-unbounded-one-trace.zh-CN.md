# 130　若第一处崩溃迟于 Berkeley，同一组序数轨迹必须容纳真类多商长

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

工作于前几篇的 $T_{\rm ord}$。本篇从[主线第 102 篇](../main/102-exact-quotient-gaps.zh-CN.md)的第二分支继续。这里“无界”指对整个序数类无界。量词只涉及给定公式与集合参数。

设 $\delta$ 是 proto-Berkeley，而 $\Theta(\mathcal P(\delta))$ 存在。给定任意参数 $p$。于是对某个固定的 $\eta>\delta$、$i<\eta$、严格递增的序数列 $b:i\to\mathrm{Ord}$，有传递集上的初等自嵌入 $v$，固定 $p,\eta,\delta$，临界点低于 $\delta$，且有

$$
i<v(i)<\eta,\qquad v(b)\restriction i=b,\qquad
r(v):=v(b)(i)
=\operatorname{otp}\left(\left(\prod_{j<i}b(j)\right)/D_v\right),
\qquad
D_v=\{A\subseteq i:i\in v(A)\}.
$$

所有充分大的序数都能作为 $r(v)$ 出现。以下限制只用这些值无界。

## 一　同一轨迹的自由度

给定任意序数 $\xi$、函数 $s:\xi\to\mathcal P(i)$ 和满足 $B(h)$ 的高度 $h$。可同时规定下列各项，使满足规定的 $v$ 仍有无界多 $r(v)$。

1. 整张 $v\restriction\eta$ 的序数轨迹。
2. 全部 $\alpha<\xi$ 对应的 $v(s(\alpha))\subseteq\eta$。不要求 $s$ 本身在嵌入的定义域中。
3. 若 $\tau<h$，还可规定 $v$ 在任何一组给定输入上的取值，但此项要求这些取值所成的**整张图有共同的秩界** $\tau$。例如可取给定 $j<\eta$，若前两步留下的轨迹把 $j$ 送至 $h$ 以下，则 $v\restriction\mathcal P(j)$ 可以完全相同。

前两项的值可编码成某个固定序数的子集，故构成集合。若每个可能的值只支持有界多商长，替代给出统一的序数界。最后一项即使全部可能的图未必形成集合，仍然可用[第 101 篇](../main/101-low-classes.zh-CN.md)的低秩类论证。若每张图 $q$ 只支持有界多商长，记其界为

$$
c(q)=\sup\{r(v)+1:v\text{ 有所要求的轨迹和低处限制 }q\}.
$$

一旦这些界无界，按序数递归取其值域中最小的 $h$ 项，再用一次收集取得覆盖这 $h$ 个值的一批 $q$。这批图的秩仍小于 $h$，而按 $c(q)$ 的序号可以映满 $h$，违反 $B(h)$。若不无界，则得到所有剩余 $r(v)$ 的统一界，也矛盾。故有一张 $q$ 保留无界多值。

可把有限多段合成一段。每次只得一组固定区域上有相同数据的图，不能据此沿着一条递增的区域序列无条件取交。

## 二　只需排除真类多商长

给定 $\eta$。若某一类自图在 $\mathcal P(\eta)$ 上的所有限制可由

$$
Y\times\{x:\operatorname{rank}(x)<\tau\}
$$

中的参数经固定公式给出，$Y$ 是集合，$\tau<h$ 且 $B(h)$，则对任何固定 $i\le\eta$、任意预定的序数列 $b:i\to\mathrm{Ord}$，由这些自图及任意 $\beta<\eta$ 导出的 $D_{v,\beta}=\{A\subseteq i:\beta\in v(A)\}$ 所产生的全部有定义的商长有界。事实上可将 $\beta$ 并入 $Y$，按第一节的两次取界即可。全体 $D_{v,\beta}$ 甚至全体低参数都未必是集合。

特别地，若存在固定参数 $p$，使对所有 $\eta>\delta$，固定 $p,\eta,\delta$ 的所有充分完备回应在 $\mathcal P(\eta)$ 上都有上述编码，则 $\mathcal P(\delta)$ 部分满射到每个序数。这里的充分完备可以取成各图包含 $\mathcal P(\eta)$ 和预定的一批实际运算表，表须由 $\eta$ 和固定参数统一给出，使实际取外层自图时可预先指定包含并保留它们。每个 $\eta$ 所用的 $Y,\tau,h$ 可不同。编码的存在性只在得到一个失败点之后使用，故无需沿 $\omega$ 同时选择见证。

更一般地，对任一给定的 $i,b$ 可以直接要求商长的类有上述编号，甚至不需要编号整个限制。第 102 篇的反证依然有效，因为该篇能从失败直接提出**一个**反例 $i,b$。

## 三　最早截断与低处排除

固定第一节获得的序数轨迹 $e=v\restriction\eta$，在这批仍支持无界长的图上令

$$
 c=\min\{j\le i:e(j)\ge i\}.
$$

则 $e(c)>i$。若 $e(c)=i$，必有 $c<i$，此时 $D_v$ 为 $c$ 处的主超滤，商长恰为 $b(c)$，不可能无界。

所以 $D_v$ 集中于 $c$，且对任何 $j<c$ 都不集中于 $j$。它在 $c$ 上的限制包含每个尾段。若 $c$ 是后继，将得到主超滤，故 $c$ 是极限。全部 $r(v)$ 都已经来自同一较短的乘积 $\prod_{j<c}b(j)$ 与该尾部超滤。若将所有可数序数列及其函数表预先纳入第 102 篇的要求，则 $e[c]\subseteq i$ 但 $e(c)>i$，所以 $\operatorname{cf}(c)>\omega$。同理，当全部较短序数列及取值表都在内时，$\operatorname{cf}(c)\ge\operatorname{cp}(e)$。

若 $\delta$ 是普通 Berkeley，则 $c>\delta$。若 $c<\delta$，由 $e(\delta)=\delta$ 有 $e(c)<\delta$。在 $\delta$ 下取 $B(h)$ 使 $e(c)+\omega<h$。由第一节同时固定 $v$ 在 $\mathcal P(c)$ 上的完整限制后，$D_v$ 在 $c$ 上的限制固定，商长也固定，矛盾。再由 $e(\delta)=\delta$，不可能 $c=\delta$。故

$$
 \delta<c\le i<\eta .
$$

## 四　一个直接的编码障碍

仍取任一支持无界长的固定轨迹，记 $\kappa=\operatorname{cp}(e)$。在规定出发域至少包括全部需要的取值表时，下面的情形不可能发生：某个序数 $\zeta$ 给出覆盖

$$
 \mathcal P(c)=\{S_{\alpha,x}:\alpha<\zeta,\ x\in Y\},
 \qquad \operatorname{rank}(Y)<\kappa,
$$

并且每张 $v$ 都固定这张表以及 $Y,\zeta$。因为此时 $v$ 逐个固定 $Y$ 的成员，$v\restriction\zeta$ 属于一固定集合，因而决定 $v\restriction\mathcal P(c)$ 的全部值。这里对 $Y$ 的点态固定需要在出发域中保留 $Y$ 的传递闭包和秩函数。这条只是给同一组高图的局部约束。[第 98 篇](../main/98-no-small-name.zh-CN.md)对普通 Berkeley 已经排除了更强的低参数覆盖。

尚未证明的是第一节得到的自由度在任意 $T_{\rm ord}$ 宇宙中必然不可能。特别地，能规定任意长序数列上的取值，并不等于能对未给出良序的整个 $\mathcal P(c)$ 同时规定取值。
