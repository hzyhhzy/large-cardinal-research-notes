# 71　全体可良序子族都有上界

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

本篇得到单个 club Berkeley 的一个很强的局部必要条件。它把[第 69 篇](69-no-scale.zh-CN.md)的递增性要求也消掉，不用一般的 pcf 定理。与通常选取共尾子列不同，这里对任意良序长度、任意排列的函数都成立。

## 一　局部配置

采用[第 25 篇](../obstructions/25-canonical-regular-ladder.zh-CN.md)和[第 67 篇](67-high-seeds.zh-CN.md)的配置，高处由 $p:V_a\to V_b$ 见证，临界点为 $h$，$L=p(h)$，$a>L+\omega$。另给定一个不可数基数 $\kappa<h$，使得对每个序数 $\gamma<L$ 有

* $\gamma$ 上的 $\kappa$ 完备超滤可良序。
* $\gamma$ 上的 $\kappa$ 完备真滤子可以延伸成 $\kappa$ 完备超滤。

在这里，完备性针对长度 $<\kappa$ 的序数列。最后一节直接从单个 club Berkeley 导出满足全部前提的配置。

## 二　单个超滤不能在太多正则基数上无界

取 $\gamma<L$，$U$ 为 $\gamma$ 上的 $\kappa$ 完备超滤。对任一正则 $\lambda\in[h,K_h)$，若有 $f:\gamma\to\lambda$ 使

$$
\{x<\gamma:f(x)\ge\xi\}\in U\qquad(\xi<\lambda),
$$

称 $\lambda$ 可由 $U$ 读出。则所有这些 $\lambda$ 的上确界小于 $K_h$。

证明。取源中一份 $\gamma$ 上所有 $\kappa$ 完备超滤的枚举 $R$。其长度 $\theta<L$，因为这些超滤都在 $L$ 下的一个有界秩集合里。令

$$
W=(p\restriction\gamma)_* U
$$

为 $p(\gamma)$ 上的像超滤。因 $\kappa<h$，有 $p(\kappa)=\kappa$，故 $W$ 是 $p(R)$ 的某一项 $p(R)(\eta)$。这一步选定的 $\eta$ 与随后的 $\lambda,f$ 无关。

在目标中，满足

$$
\{y<p(\gamma):p(f)(y)<z\}\in W
$$

的最小序数 $z$ 恰是 $\sup p[\lambda]$。右端是可行界，因为 $W$ 集中在 $p[\gamma]$ 上。若 $z<p(\xi)$ 且 $\xi<\lambda$，拉回原超滤就会给出 $\{x:f(x)<\xi\}\in U$。而 $\operatorname{cf}(z)=\lambda$。

所以在源中取 $v:\theta\to h$，对 $i<\theta$ 计算使 $\{x:f(x)<z\}\in R(i)$ 的最小界，取它的共尾性，不小于 $h$ 时填零。由初等性，$p(v)(\eta)=\lambda$。这里在目标使用的截断界是 $L$，且 $\lambda<L$。因此所有这些 $\lambda$ 同在一张 $J_\eta$ 中，由第 67 篇即得结论。

## 三　对任意可良序族取一个最终上界

设 $K=K_h$，取任意严格递增、共尾于 $K$ 的正则基数列 $\lambda_n\ge h$。我们的结论是，对每个可良序的

$$
A\subseteq\prod_{n<\omega}\lambda_n
$$

都存在一个 $g$ 在积中，使每个 $f\in A$ 都有 $f(n)<g(n)$ 对充分大的 $n$ 成立。

枚举 $A=(f_\xi:\xi<\gamma)$，则 $\gamma<L$，因为整个积在 $L$ 下按秩有界。若断言为假，令 $I$ 为所有 $X\subseteq\gamma$ 使 $\{f_\xi:\xi\in X\}$ 有严格最终上界。$I$ 是真理想，并对长度小于 $\kappa$ 的并封闭。为此对给定一列 $X_i\in I$ 收集每个 $X_i$ 的全部可用上界，按第 67 篇第一节，以某个 $V_\rho$ 的子集为指标同时取得一族上界，遇到每个位置的上界集合，这里 $\rho<h$。这一步只用全部候选上界的集合在 $L$ 以下按秩有界。逐坐标对这族上界取上确界，仍小于对应的 $\lambda_n$，因为它正则且不小于 $h$。所得函数界住整列的并。

将对偶滤子延伸为 $\kappa$ 完备超滤 $U$。由第二节，从某个 $n_0$ 起，没有 $\lambda_n$ 可由 $U$ 读出。于是对每个 $n\ge n_0$ 有最小 $g(n)<\lambda_n$ 使

$$
\{\xi:f_\xi(n)<g(n)\}\in U.
$$

前面有限处任填零。可数完备性使这些集合的交仍在 $U$ 中，但该交在 $I$ 中，矛盾。

## 四　由单个 club Berkeley 推出局部前提

设 $\delta$ 是 club Berkeley 基数。在任意足够高的指定极限秩段上，固定 $\delta$ 和有限个参数后，存在无界多个 $r<\delta$，对应临界点为 $r$ 的合格自图在 $r$ 的取值于 $\delta$ 共尾。这里给出证明，以明确使用 club 条件的地方。

若断言失败，在某个尾段上对每个 $r$ 取所有这些值的一个统一严格上界 $F(r)<\delta$，可取上确界的后继，尾段以前填零。$F$ 的封闭点包含一个闭无界集。取一张保持 $F$ 和这个封闭点集的图 $j$，其临界点 $r$ 落在该尾段的闭无界集内。可以要求保存这两个额外参数，只需在给定秩段之上编码，再限制回来。则 $j(r)$ 也是封闭点，从而 $F(r)<j(r)$，矛盾。

在这些 $r$ 中先取一个 $\kappa$。再在更高处取一张固定该无界集、$\kappa,\delta$ 的自图 $q$。其临界点以上的第一个固定点 $\lambda$ 低于 $\delta$，因为 $\delta$ 正则。令 $h$ 为该无界集里首个超过 $\kappa,\lambda$ 的成员，便有 $q(h)=h$。取临界点为 $h$ 的原秩段自图 $p$，其 $L=p(h)<\delta$。这给出了第一节的高图和低图。

给定 $\gamma<L$，取临界点为 $\kappa$ 的原秩段自图 $u$，使 $u(\kappa)>\gamma+\omega$。$u(\kappa)$ 是封闭高度。设 $D$ 是 $\gamma$ 上的 $\kappa$ 完备真滤子。在 $u(\gamma)$ 中按

$$
\xi\longmapsto\{X\in D:\xi\in u(X)\}
$$

分型。类型按首现位置良序，数量小于 $u(\kappa)$，因为类型集合在 $u(\kappa)$ 下按秩有界。对每个非全型，其对应部分的补集属于 $u(D)$，逐个用一项缺失的 $X$ 即可证明。由完备性知属于全型的点集在 $u(D)$ 中。

以首个全型点为种子导出的 $\kappa$ 完备超滤延伸 $D$。若 $D$ 本来就是超滤，该种子便唯一确定 $D$，从而全体这些超滤可良序。取交方法可对照 [Goldberg，第 3 节](https://arxiv.org/pdf/2106.05916) 和[小源图引理](../obstructions/02-small-source.zh-CN.md)。

所以单个 club Berkeley 已迫使无界多个这样的 $h$ 及第三节的有界性。这里没有得出单个 club Berkeley 与 ZF 矛盾。
