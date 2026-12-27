# 43　终点固定以后，前驱序号上的源颜色

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

承接[第 42 篇](42-counting-by-target.zh-CN.md)。全篇只需 ZF。这里的 $\rho>\delta$ 是原始位置的共尾性。与原始预测函数的另一个区别是，不再把一张图的临界点直接视作当前选出的标签，而是按终点的整个入边序列重新计数。

给定 $a<\delta$ 满足 $C_a$ 在序数中无界。令 $h(i)$ 是 $C_a$ 的第 $i$ 个位置的源。所有 $i$ 均从零计数。第 42 篇的 (1) 意味着每次 $h(i)=x$，就有合格图 $e$ 和一条序列 $W$，满足

$$
\operatorname{crit}(e)=x,\quad e(x)=a,\quad e(\rho)=\rho,\quad
W:u\to x,\quad e(u)=i,\quad e(W)=h\restriction i. \tag{1}
$$

这里的 $W$ 是该原始位置以前，另一个终点 $x$ 的源序列。于是 $j<u$ 总给出

$$
h(e(j))=W(j)<x. \tag{2}
$$

## 一　同一张图约束所有落在值域中的共尾性

对无穷正则基数 $\mu\le\rho$，记

$$
d_\mu=\min\{y<a:\{\xi:\operatorname{cf}\xi=\mu,\ h(\xi)=y\}\text{ 无界}\}.
$$

存在性只用替代公理。如果 $\mu<a$，那么 $d_\mu>\mu$。事实上在 $\operatorname{cf}i=\mu$ 处有 $\mu=e(\operatorname{cf}u)$，而 $e$ 的值域中小于 $a$ 的每个序数均小于 $x$。

**结论。** 若 $i$ 充分大，$\operatorname{cf}i=\rho$，在 (1) 的图上，对所有无穷正则基数 $\bar\mu<\rho$ 有

$$
d_{e(\bar\mu)}<h(i).
$$

先取一个 $K$，超过所有 $\mu<\rho$、$y<d_\mu$ 所对应的 $\{\xi:\operatorname{cf}\xi=\mu,\ h(\xi)=y\}$ 的上确界。每个集合均有界，故能一起取界。现在令 $i>K$。由 (1)，$\operatorname{cf}u=\rho$，而且 $e[u]$ 在 $i$ 中共尾。确实若 $g:\rho\to u$ 递增共尾，则 $e(g)$ 递增共尾于 $i$，$e[\rho]$ 在 $\rho$ 中共尾，故其在 $e[\rho]$ 上的值也共尾。取 $j<u$ 使 $e(j)>K$ 且 $\operatorname{cf}j=\bar\mu$，用 (2) 即证。

特别地，选取 $h(i)=d_\rho$ 的充分高位置，则所有 $\mu<d_\rho$ 的无穷正则基数均有 $d_\mu<d_\rho$，并且 $d_a<d_\rho$，因为 $a=e(x)$。这里未声称 $d_x<d_\rho$，因为 $x$ 不在 $e$ 的值域。

## 二　一条由序数乘法给出的递降判据

用普通序数幂和乘法。对任意序数 $\alpha$ 令

$$
J_\alpha=\{\,\rho^\alpha\cdot\nu:\operatorname{cf}\nu=\rho\,\},\qquad
b_\alpha=\min\{y<a:\{i\in J_\alpha:h(i)=y\}\text{ 无界}\}.
$$

各类都是无界的序数类，随 $\alpha$ 增大而缩小，故 $b_\alpha$ 单调非降。

若 $i\in J_{\alpha+1}$ 充分大且 (1) 中 $\alpha\in\operatorname{ran}e$，则

$$
b_\alpha<h(i).\tag{3}
$$

设 $\alpha=e(\bar\alpha)$，写 $u=\rho^{\bar\alpha+1}\cdot\nu$，$\operatorname{cf}\nu=\rho$。这只是对 (1) 使用初等性。任取 $\zeta<\nu$，令 $j_\zeta=\rho^{\bar\alpha+1}\cdot(\zeta+1)$，则 $j_\zeta\in J_{\bar\alpha}$。同第一节，$e[\nu]$ 共尾于 $e(\nu)$，故 $e(j_\zeta)$ 在 $i$ 中共尾。这些序数属于 $J_\alpha$，且按 (2) 都是颜色小于 $h(i)$ 的位置。只要 $i$ 超过 $J_\alpha$ 中标签小于 $b_\alpha$ 的所有位置，便有 (3)。

由此得到

$$
b_\alpha>\alpha\quad\Longrightarrow\quad b_{\alpha+1}>b_\alpha.
$$

理由是在 $J_{\alpha+1}$ 中选充分高且 $h(i)=b_{\alpha+1}$ 的位置，此时 $\alpha<x$。另有 $b_{a+1}>b_a$，因为在任何这样的位置都能以 $a=e(x)$ 作标记。只要下标由 $a,\rho,\delta$ 和小于 $x$ 的参数用相应秩段都可计算的绝对运算得到，同样能用 (3)。

## 三　第一次等号会强迫长平台

存在首个 $\xi$ 满足 $b_\xi\le\xi$，因为各个值都小于 $a$。第二节给出 $b_\xi=\xi<a$。此时

$$
\boxed{b_\alpha=\xi\quad(\xi\le\alpha\le a),\qquad b_{a+1}>\xi.}
$$

事实上任意 $i\in J_\xi$ 且 $h(i)=\xi$ 的位置都已经属于 $J_a$。这里 $\xi$ 是临界点，故为无穷极限序数，且 $\xi<\rho$。对于每个 $\eta<\xi$，因为 $e(\eta)=\eta$，由 $i\in J_\eta$ 反推 $u\in J_\eta$。因而 $u$ 是 $\rho^\xi$ 的左倍数，即 $u=\rho^\xi\cdot\tau$。否则除法所得的非零余数严格小于某一 $\rho^\eta$，和 $u\in J_\eta$ 不相容。又 $\operatorname{cf}u=\rho$，而 $\operatorname{cf}(\rho^\xi)=\operatorname{cf}\xi<\rho$，所以 $\tau$ 是极限且 $\operatorname{cf}\tau=\rho$。于是 $u\in J_\xi$。沿 $e$ 得 $i\in J_a$。这就证明了平台，末一步用 (3)。

在非零 $\alpha$ 上，判断 $i\in J_\alpha$ 时如果 $\alpha$ 已在域中，可用对 $i$ 截断的幂递归，以 $i+1$ 为溢出标记。所有有关图均有足够的有限秩余量。上面只需给定固定下标后取足够晚的位置，不会在域内使用整个序数类。

## 四　尚留的情形

这个判据反复消去能从图的值域中读出的下标。但在 $b_\xi=\xi$ 处，$\xi$ 就是临界点本身。第三节表明仅由“每个较早下标固定”不能再推出这个下标固定。相反，它会把该位置强迫到更深的 $J_a$ 中。这里没有得到 rank Berkeley 不存在的结论。
