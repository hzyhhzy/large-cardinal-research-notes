# 44　最小可延伸的第二点，迫使一张图跨越自己的域高

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

只用 ZF。以下外向箭头允许源和靶高度相等，不要求全局类图。对 $\delta$ 和 $c<\delta$，称

$$
 p:V_\Gamma\longrightarrow V_{\Gamma'}
$$

合格，若它初等，$\Gamma>\delta+\omega$，固定 $\delta$，临界点为 $c$。于是 $\Gamma'\ge\Gamma$，且 $c<p(c)<\delta$。用 $Q_c$ 表示所有 $B>\delta+\omega$ 中，具有任意高合格**自图** $q:V_\nu\to V_\nu$ 固定 $B$ 的那些。

若 $\delta$ 是 rank Berkeley，则有无界多 $c<\delta$ 使 $Q_c$ 是无界序数类。确实，给定下界 $\alpha<\delta$ 和任一 $B$，按[第 27 篇](27-rank-berkeley-finite-obstructions.zh-CN.md)第一节固定 $B,\delta$，在任意高的秩段有临界点位于 $(\alpha,\delta)$ 的自图。若每个临界点各自可用高度有界，替代给出共同界。故每个这样的 $B$ 在至少一个 $Q_c$ 里。再次用替代得到无界类的断言。这里只用最小序数界，不选择一列图。

## 一　跨越定理

固定一个 $Q_c$ 无界的 $c$，设

$$
 d=\min\{v<\delta:\text{存在源高度任意大的合格箭头 }p\text{，且 }p(c)=v\}.
$$

$Q_c$ 非空和取共同界保证此值存在。固定 $K>\delta+\omega$，使每张源高度超过 $K$ 的合格箭头都满足 $p(c)\ge d$。

**定理。** 若 $B\in Q_c$，$B>K$，且有合格自图 $q:V_\nu\to V_\nu$ 固定 $B$，则每张满足 $p(c)=d$、$\Gamma>\nu+\omega$ 的合格箭头都满足

$$
 p(B)+\omega\ge\nu. \tag{1}
$$

反设 $p(B)+\omega<\nu$。图 $r=p(q)$ 是 $V_{p(\nu)}$ 的初等自图，临界点是 $d$，固定 $c,\delta,p(B)$。在 $V_{p(\nu)}$ 中，用后三个固定参数求以下最小值

$$
\min\{v:\exists\zeta\ \exists w:V_{p(B)}\to V_\zeta
\text{ 合格且 }w(c)=v\}.
$$

它恰为 $d$。下界由 $p(B)\ge B>K$ 和集合满足关系的绝对性给出。上界由 $p\restriction V_{p(B)}$ 给出，目标是 $V_{p(p(B))}$，且 $p(p(B))+\omega<p(\nu)$。为免去靠近顶层时的满足关系编码问题，可显式要求 $\zeta+\omega$ 仍在域中。因而 $r$ 固定 $d$，与临界点为 $d$ 矛盾。这证明 (1)。

特别地，固定任一这样的 $B$，在所有实现 $p(c)=d$ 的箭头中，$p(B)$ 随源高度最终超过任意预定序数。故任意高的、自身固定这个 $B$ 的合格自图，其第二点的最小反复值**严格大于** $d$。

## 二　可让跨越的终点恰为源高度

对任意给定下界取极限 $\Lambda$，使得 $\Lambda$ 以下有共尾多个 $\nu$ 满足第一节对 $q$ 的要求。这只需递归取严格更高的最小可用高度，再取 $\omega$ 次上确界。令 $\Lambda$ 大于 $B+\omega$。若存在合格箭头 $p:V_\Lambda\to V_{\Lambda'}$ 实现 $p(c)=d$，则

$$
 p(B)\ge\Lambda .
$$

否则可在 $\Lambda$ 以下取 $p(B)+\omega<\nu$ 和 $\nu+\omega<\Lambda$，与 (1) 矛盾。需要时在选取 $\nu$ 的递归中每一步留出 $\omega+\omega$ 的间隔。这样的 $p$ 确实存在，将足够高的实现 $d$ 的箭头限制即可。由此看出，即使原假设只提到自图，按所有外向箭头最小化也会引出固定临界点、固定第二点、能把给定高 $B$ 映到任意目标以上的箭头。

这个论证并未排除实现 $d$ 的高自图在某些高度出现。若 $\Gamma$ 不是可用 $\nu$ 的极限点，(1) 只给出先前各高度对应的下界，不能直接把它替换为 $p(B)\ge\Gamma$。
