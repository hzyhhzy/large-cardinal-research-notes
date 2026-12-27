# 一个主规则，两种高度

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这是[图的移动](worlds.zh-CN.md)、[固定范围](cuts.zh-CN.md)、[平稳加强](stationary.zh-CN.md)三篇的统一写法。以下是未获相容性上界的候选，不声称已有定理支持它的一致性。

对正则不可数 $\kappa\le\lambda$，其中 $V_\lambda$ 是[宇宙](worlds.zh-CN.md)，记

$$
\kappa\Rightarrow\lambda
$$

表示对 $V_\lambda$ 上任意有向图和 $\kappa$ 中任意闭无界集 $C$，都有一个保边单射 $f:V_\lambda\to V_\lambda$，使

$$
\min\{\xi<\lambda:f(\xi)\ne\xi\}\in C .
$$

只追踪图中本身是序数的顶点。没有要求在保边单射的定义里提到集合隶属关系。

**第一种候选**是对任意高的 $\kappa$ 都有某个 $\lambda>\kappa$ 满足 $\kappa\Rightarrow\lambda$。这给出任意高的传递模型

$$
V_\lambda\models \mathrm{ZF}+\text{有 club Berkeley 基数 }\kappa,
$$

同时外界没有任何 proto-Berkeley 序数。

**第二种候选**是存在 $\Delta$ 使

$$
\boxed{\quad
\Delta\Rightarrow\Delta,\qquad
\{\kappa<\Delta:\exists\lambda\in(\kappa,\Delta)\
\kappa\Rightarrow\lambda\}\text{ 在 }\Delta\text{ 内平稳}.\quad}
$$

它会让 $V_\Delta$ 成为第一种候选的模型，且[平稳加强第 3 节](stationary.zh-CN.md)所述任意类良基关系的递归测试在 $V_\Delta$ 中成立。目前并未排除更高处再出现这样的 $\Delta$。这与“同一个模型内有很多 Berkeley 基数”有根本的区别。

### 一个边界处的编码细节

第一篇的图编码在 $\kappa<\lambda$ 时直接使用。两者相等时，要把每个序数都留在主点的位置，不能取高度 $\lambda$ 当内部标签。改用有序对标签即可。Kuratowski 有序对永远不是序数，因为它非空，而它的任何元素都非空。于是对全部序数 $x$ 取主点 $x$，其余主点和辅助点取有不同标签的有序对，再做第 2 篇的 Cantor–Bernstein 调整。这保留每一个序数顶点。故两种情况下都能对任意外部谓词求完全初等自图，且最先移动的序数正是题设要求的那个。

### 立即可以排除的误加强

若 $\kappa\Rightarrow\lambda$ 且 $\kappa<\lambda$，实际高临界点集 $H$ 在 $[\kappa,\lambda]$ 内为空。特别地不能同时有 $\lambda\Rightarrow\lambda$。而 $\kappa\Rightarrow\kappa$ 自动成立，取上级图固定 $\kappa$ 并限制到 $V_\kappa$ 即可。

在第二种候选中，$\kappa$ 和 $\lambda$ 的位置不能对调。第一坐标取平稳集是待检验的新假设，第二坐标取平稳集已由 $H$ 的极限点构成的闭无界集反证。第一坐标也不能放宽成包含一个闭无界集，因为 $\Delta\Rightarrow\Delta$ 保证 $H\cap\Delta$ 平稳。

在两侧端点之间插入任意宇宙高度 $\mu$，$\kappa<\mu<\lambda$，都有 $\kappa\Rightarrow\mu$。所以可以只考虑 $\lambda$ 是 $\kappa$ 上方第一个宇宙高度的情况，见证再高对这条比较没有必要。
