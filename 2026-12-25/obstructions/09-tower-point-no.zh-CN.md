# 单次塔端点检验的直接反证

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

**结论。** 在 ZF 中，[第 38 篇](../main/38-tower-point.zh-CN.md)的 $\mathsf D(L)$ 不成立。无需统一回应表，也不用假设有第二个通过检验的点。

沿用该篇的塔 $B$、临界点 $d_\xi$、第一层 $k_i=K_i^0$、第一层导出的正规测度 $U$ 以及共同端点集 $A_B$。若检验成立，就有

$$
\lambda\in A_B,\qquad A_B\cap\lambda\in k_\lambda(U).
$$

取 $\nu=\min A_B$，这个序数是不可数正则基数。因为 $\nu\in A_B$，$k_\nu(U)$ 是 $\nu$ 上的正规测度。

对 $1\le\xi<\nu$，令

$$
C_\xi=\{\tau>0:\ \tau<L,\ \forall\eta<\min(\xi,\tau)\
K^\eta_\tau(d_\eta)=\tau\}.
$$

这个集合只读前 $\xi$ 层。特别地，$A_B\subseteq C_\xi$。考虑一个只有序数变量 $\tau$ 的断言

$$
R_\xi(\tau)\quad\Longleftrightarrow\quad C_\xi\cap\tau\in k_\tau(U).
$$

它在带有前 $\xi$ 层图的 $V_L$ 中可用参数 $\xi,U$ 一阶表示。$C_\xi$ 自身未必属于 $V_L$，但每个 $C_\xi\cap\tau$ 都是有界秩中的集合。第 $\xi$ 层各图固定 $\xi$ 和 $U$，因为 $d_\xi>\xi$ 且 $d_\xi>d_0$ 为封闭高度。故这些图保持 $R_\xi$。

由原检验有 $R_\xi(\lambda)$。先沿 $K^\xi_\lambda(d_\xi)=\lambda$ 拉回，再沿 $K^\xi_\nu(d_\xi)=\nu$ 搬运，得到

$$
R_\xi(\lambda)\ \Longrightarrow\ R_\xi(d_\xi)\
\Longrightarrow\ R_\xi(\nu).
$$

所以 $C_\xi\cap\nu\in k_\nu(U)$ 对每个 $1\le\xi<\nu$ 同时成立。由正规性取这些集合的对角交，另与 $\nu$ 中非零极限序数组成的闭无界集相交。所得集仍属于 $k_\nu(U)$。

若 $\tau$ 在此交中，任意 $\eta<\tau$ 均有 $\eta+1<\tau$。取 $\xi=\eta+1$，由 $\tau\in C_\xi$ 得 $K^\eta_\tau(d_\eta)=\tau$。故 $\tau\in A_B\cap\nu$。这与 $\nu=\min A_B$ 矛盾。

反证只使用每一层对严格较低层的保持。它没有使用某层保持自己，亦没有把任何一整座塔的像当作同一座塔。若只知道 $S_0\cap\lambda\in k_\lambda(U)$，第一步只给出 $R_1(\lambda)$，还不能把所有 $C_\xi$ 同时放进该测度。
