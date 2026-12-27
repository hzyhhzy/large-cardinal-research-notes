# 101　到达 a 层时所有较早正规测度合并，同一个 a 的秩上界骤降

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

前面的比较有一个锐利端点。设 $N=N_a$，$\bar a=i_{0a}(a)$，$\kappa=k_a$，仍用[93](93-a-long-chain-with-one-external-cardinality.zh-CN.md) 的下标。写 $K_z^M$ 表示模型 M 按参数 z 算出的完备超滤秩上界。本篇不再用同一个下标同时指参数和阶段。

## 一　两种不同的秩上界

有

$$
 \boxed{\quad
  a<K_a^N<\bar a<(a^+)^V<K_a^V
    <\kappa<K_{\bar a}^N<(K_a^V)^{+V}.
 \quad}
\tag{1}
$$

说明每一步。原临界点 c 满足 $c<K_c^V<a$。上界因 a 封闭，c 上的全部超滤和秩计算已在 $V_a$ 内。这里 c 处有真图 q 的限制移动 c，由[早期稿 25 第一节](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 所有 c 完备超滤均有比较秩。下界只需 q 导出的正规测度 B。主超滤 $\delta_\gamma$ 在 B 之下，通过在 $\xi>\gamma$ 处取局部主超滤 $\delta_\gamma$ 即得。各主超滤又以同一方法按下标严格递增，故 $\rho(B)\ge c$。沿 $i_{0a}$ 搬运 $c<K_c^V<a$，即得前两个严格不等式。

$\bar a$ 的外部基数为 a。因为在 a 以前 $i_{0\xi}(a)=a$，$\bar a$ 的所有前驱都可由 $a\times a$ 编号，而 $\bar a>a$。$K_a^V$ 是外部大于 a 的一列严格递增正则基数的上确界，故超过外部 $a^+$。由 93 的连续性，

$$
                   \kappa=\sup_{\xi<a}K_a^{N_\xi}
                           =\sup_{\xi<a} k_\xi.
$$

它严格高于 $K_a^V$，又严格小于 $i_{0a}(K_a^V)=K_{\bar a}^N$。最后一项仍用 93 第三节的有限下降代表编号。

所以当参数固定为 a，原来逐段升高的数值在终点降到外部基数只有 a 的区间。较高那条曲线搬运的是参数本身，终点的参数变成了 $\bar a$。N 仍认为所有较早的 $K_a^{N_\xi}$、$\xi<a$ 及 $\kappa$ 正则。

## 二　全部较早正规测度有相同的末端限制

记 U、D 为[97](97-two-external-club-filters-inside-one-model.zh-CN.md) 的两张投影。对每个 $\xi<a$，

$$
\begin{array}{ll}
  B\in N_\xi,\quad N_\xi\models
     \text{“B 是 a 上含所有 club 的超滤”}
                   &\Longrightarrow B\cap N=U,\\
  E\in N_\xi,\quad N_\xi\models
     \text{“E 是 }\kappa\text{ 上含所有 club 的超滤”}
                   &\Longrightarrow E\cap N=D.
\end{array}
\tag{2}
$$

确实 $N_\xi$ 从本层的 $q_\xi$ 和两处起始序数 $c_\xi,k_\xi$ 出发，能计算到 a 为止的有界迭代，因而含有两条序列从 $\xi$ 起至 a 以前的尾段。两条序列在 $N_\xi$ 中的值域仍分别是 a、$\kappa$ 的 club。对 N 中的每个子集，97 给出它或其补集包含相应序列的一个尾段。于是早期超滤只能按 (2) 判定。

第一行包括**全部较早的正规测度**。第二行也有实际对象可用。把 $N_\xi$ 中 a 上的一张正规测度沿 $k$ 列的尾段作推前，得到一张含 $\kappa$ 上全部 club 的超滤。这里尾段按长度 a 连续递增枚举，反拉 club 仍是 club。早期的 a 上有正规测度，由原先的正规测度沿 $i_{0\xi}$ 搬运即可。第二行没有断言 $\kappa$ 在早期已正则。

在严格早于 a 的任何阶段间，[94](94-a-second-comparison-and-exact-traces-through-limits.zh-CN.md) 保证含 club 的 a 完备超滤作限制仍是单射。按[95](95-cofinally-many-ranks-for-each-first-extension-stage.zh-CN.md)，任意指定的较早长度内，各个不同首次延长下标都已经在旧 $K_a^V$ 下给出共尾多个不同秩。现在 (2) 将这些测度全部送到同一 U。这里超滤有相同限制和超滤在原处相同是两件事。

用 94 第三节的证明看这一界线也很直接。到极限层 $\lambda<a$，有一列长度小于 a 的逐点稳定域覆盖 a，可用完备性选一项大集。到 $\lambda=a$ 已不能这样做。事实上对每个 $\xi<a$，原临界列从 $\xi$ 起包含在相应稳定域的补集，因为每个 $c_\eta$ 都被本层的 $q_\eta$ 移动。故这些稳定域全都不属于任意外部正规测度。
