# 57　从有界改写到同时改写平稳多块

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

沿用[多部字典](56-many-dictionaries.zh-CN.md)。下标 $\lambda$ 为封闭高度。下面的引理只用序数的良基性和复合规律，不用依赖选择。

## 一　一份动作可同时跨越平稳多处

设 $J$ 是高度 $L$ 的作用，$\lambda<L$。给定一列两两不相交的平稳子集 $T_n\subseteq\lambda$，其元素均为封闭高度。则除有限多个 $n$ 外，**任意**严格递增自映射 $g:L\to L$，只要在下列区域外恒等，就有 $J_g(\lambda)=\lambda$：

$$
\bigcup_{\alpha\in T_n}[\alpha,\alpha^+).
$$

$\alpha^+$ 是下一个初始序数。允许 $g$ 同时改动全部这些区间。特别包括同时移动所有 $\alpha\in T_n$ 的改写。

证明。每个 $\alpha$ 使用稍长的区间 $[\alpha,\alpha^+\cdot\omega)$。这些区间仍两两不交，因为更大的封闭高度严格超过 $\alpha^+\cdot\omega$。令 $p_n$ 在这些区间上各作平移

$$
\alpha+\eta\longmapsto \alpha+\alpha^++\eta
\qquad(\eta<\alpha^+\cdot\omega,\ \alpha\in T_n)
$$

而其余位置恒等。这是递增自映射，值域避开上式所有短区间。于是 $gp_n=p_n$。只要 $J_{p_n}$ 固定 $\lambda$，这些 $J_g$ 便同时固定 $\lambda$。

若有无限多个坏 $p_n$，按自然数顺序列成 $p_{i_m}$。令 $q_m$ 同时做各个 $p_{i_k}$、$k\ge m$ 的改动。分离的区间给出

$$
q_m=p_{i_m}q_{m+1}=q_{m+1}p_{i_m}.
$$

所以 $J_{q_m}(\lambda)\ge J_{q_{m+1}}(\lambda)$，而第二个复合式和单射性排除相等。这是严格下降的序数列，矛盾。

## 二　哪里取得不相交的平稳集

对封闭高度组成的 $D\subseteq\lambda$，令

$$
R_0=D,\qquad R_{n+1}=R_n\cap\operatorname{Tr}(R_n),\qquad
T_n=R_n\setminus R_{n+1}.
$$

$\operatorname{Tr}(R)$ 指 $R$ 在其下平稳反射的封闭高度。只要每个 $R_n$ 平稳，各 $T_n$ 都平稳。若闭无界 $C$ 避开 $T_n$，取 $R_n$ 中首个 $C$ 的极限点 $\alpha$。因其属于 $R_{n+1}$，会在 $\alpha$ 以内已有一个这样的点，矛盾。

一个充分条件是[二阶反射](../extensions/33-second-order-reflection.zh-CN.md) $E_1(\lambda,D)$。已知 $R_0,\ldots,R_n$ 平稳，给定任一闭无界集 $C$，把这些集合和 $C$ 同时点名。反射各自平稳和 $C$ 无界的判断到 $\alpha\in D$，则 $\alpha\in C$ 且 $\alpha\in R_{n+1}$。归纳完成。这一条件没有要求某个测度集中在 $D$ 上。

## 三　任意高表的一个加强

在第 56 篇的条件 $A$ 中，若每个 $\xi<\lambda$ 的 $D_\xi\cap\lambda$ 都满足第二节有限次反射平稳，则搬运时可逐行取一个平稳 $T^\xi\subseteq D_\xi\cap\lambda$。原先每行只保证最终恒等的改写。现在可补入第一节的全部改写，以及这些改写与最终恒等改写生成的整个幺半群。

具体而言，按第二节取得 $T_n$，用第一节取首个合适的 $n$，再删去第 56 篇中 $s_\xi$ 及以前的下标。这不涉及分别给各行作任意选择。因为 $s_\xi+\alpha=\alpha$ 对留下来的每个 $\alpha$ 成立，在相应短区间内作的全部改写经过第 56 篇的坐标平移后都没有变化。整行因而仍逐点固定外图的像，各个新增的 $T^\xi$ 及作用记录也由后行保持。第零行始终允许全部严格增改写。

这一结果已经允许同时移动平稳多个不动下标，还没有放开跨块的任意改写。
