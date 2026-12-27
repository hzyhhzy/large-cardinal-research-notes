# 可用的 $X$ 子集实际上都可用一个低码枚举

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这里补正 [104](104-common-constructible-actions.md)、[137](137-bounded-parameters.md) 留下的宽泛印象。对 $T\in M$，$T\subseteq X=V_{\lambda+1}$，有

$$
          J(T)=U(T)
           \iff I_0(T)=B(T)
           \iff |T|^M\le\lambda
           \iff |T|^V\le\lambda .                                 \tag{1}
$$

因此在**仅容许 $X$ 子集**时，按这种判据变更二阶底集不会得到任意大的内部满射界。137 的有界高序数关系参数不受此限制。

## 1. 从完美集到一个在 $M$ 内的嵌入

使用 [Cramer 原稿，定理 5.1](https://sites.math.rutgers.edu/~ssc127/papers/i0reflection.pdf#page=31)，亦见[其综述定义 32 和定理 35](https://sites.math.rutgers.edu/~ssc127/papers/i0history.pdf#page=17)。若 $|T|^V>\lambda$，则有闭的非空 $C\subseteq T$，每个与 $C$ 相交的基本开集都与 $C$ 有多于 $\lambda$ 个交点。

给相交的基本开集及任意 $\rho<\lambda$，在某个更长初段必能分出至少 $\rho$ 个不同截段。否则沿固定的 $\omega$ 长共尾列，交点数至多 $(|\rho|+\aleph_0)^\omega<\lambda$，因 $\lambda$ 是强极限。取 $V_\lambda$ 的一列递增共尾秩段 $V_{\alpha_n}$。按 $x\in X$ 的逐项截断 $x\cap V_{\alpha_n}$ 编码输入，在每个输出节点分出足够多的互斥延长，每个仍与 $C$ 相交，输出截断高度至少 $\alpha_n$。每个节点所需的分支数严格小于 $\lambda$。沿支取并由闭性落在 $C$，分支互斥保证单射。

这棵对应树可先在外层构造，节点由有限个 $V_\lambda$ 成员和小于 $\lambda$ 的序数组成，整树可编码为一个 $X$ 成员。因此 $M$ 中也有单射 $X\to T$，其定义对所有输入都使用同一棵树。此处没有用外层单纯的等势结论来代替内部单射。

## 2. 判据

若 $J(T)=U(T)$，则 104 排除 $M$ 中从 $T$ 的部分满射到 $X$。由第 1 节知 $|T|^V\le\lambda$。任意外层长 $\lambda$ 的 $X$ 成员列可用一个 $X$ 成员扁平编码，所以这个界在 $M$ 内成立。反向，非空时取满射 $f:\lambda\to T$。$J$ 与 $U$ 在这张图上相同，由低码及定义传递，或直接用 $J(\lambda)=U(\lambda)=\lambda$、$E$ 逐点固定 $B(i_0)$ 及 $\lambda$ 以下序数。故两个值域相同。空集显然。

因此 137 的 $Z$ 实际有 $\theta_Z=\nu=(\lambda^+)^M$。而

$$
      \bigcup_{T\subseteq X,\ J(T)=U(T)} L(V_\lambda,T)
                          =\bigcup_{z\in X} L(V_\lambda,z).
$$

向右用上述枚举的单个低码，向左用单点集。特别，$M$ 中任何 $\lambda$ 长的可用 $T_i$ 的并也可用，这由 $\mathrm{AC}_\lambda$ 或外层计数直接得到。不能据此断言任意长的 $K_{T_i}$ 成员列也落在同一个低码构造模型内，因为给出成员的序数参数还可能逐项变化。
