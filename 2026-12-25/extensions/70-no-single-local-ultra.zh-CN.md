# 70　反射顶点不能靠给每个较低高度预分配一张超滤

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这是[第 69 篇](69-top-in-the-image.zh-CN.md)的一个备选加强及反证限制。令 $\mathscr C$ 恰为某个正规非主 $L$ 完备超滤 $U$ 中只含封闭高度的那些成员，要求全体合格高度集本身属于 $U$。$K$ 的其余规则不变。这样会把所有足够大的挑战集都纳入反射。尚未证明这个加强相容。

## 70.1　反射算子

沿用 $G(\delta,\mu,B)$ 表示 $B\subseteq\mu$ 对自由延拓为正。只在 $\mu$ 为合格高度时允许成立。对 $D\subseteq L$ 记

$$
D^\dagger=\{\mu<L:G(\delta,\mu,D\cap\mu)\}.
$$

有

$$
D\in U\quad\Longrightarrow\quad D^\dagger\in U .
$$

否则 $D\setminus D^\dagger$ 与合格高度集之交 $E$ 仍属于 $U$。用[第 69 篇第三节](69-top-in-the-image.zh-CN.md)取 $\mu\in E\cap E^\dagger$。正性关于集合包含向上封闭，故 $\mu\in D^\dagger$，矛盾。

## 70.2　不能改为一张下层超滤表

若有预先给出的超滤 $W_\mu$（$U$ 几乎处处定义，底集为 $\mu$）满足 $G(\delta,\mu,B)\Rightarrow B\in W_\mu$，那么对每个 $D\subseteq L$，

$$
D\in U\quad\Longleftrightarrow\quad
\{\mu:D\cap\mu\in W_\mu\}\in U .
$$

正向是上一节，反向用补集。按 $\mu$ 递归令

$$
\mu\in D\quad\Longleftrightarrow\quad
D\cap\mu\notin W_\mu
$$

并在未定义的地方随意补零，立即矛盾。

因此若要用正常的超滤求和解释，不能给这些位置预分配固定的超滤再对所有挑战不加改变地使用。

## 70.3　低层正集必须分裂得很开

实际上可以同时在 $L$ 构造两两不交的 $D_i\subseteq L$（$i<L$），使得 $U$ 几乎所有 $\mu$ 满足

$$
\forall i<\mu\quad G(\delta,\mu,D_i\cap\mu).
$$

按序数 $\mu<L$ 逐步构造。若存在 $i<\mu$ 使 $G(\delta,\mu,D_i\cap\mu)$ 失败，就把 $\mu$ 放入第一个这样的 $D_i$。否则不放入任何集合。检验只需已分配完的严格初段。

每个 $D_i$ 均与 $D_i^\dagger$ 不交，故由 70.1 得 $D_i\notin U$。若所有已放入的点组成一个 $U$ 大集，其分配下标是一个退行函数，正规性会使某一 $D_i$ 属于 $U$。所以几乎处处没有分配，从而全部较小下标都通过正性检验。

每个正集都平稳。因此在这些 $\mu$ 处，至少有 $\mu$ 个两两不交的平稳集，还要求各自对任意高谓词都能给出自由延拓。这里只是推导出必要的分裂规模，没有把它和一般正则基数上的平稳集分裂定理混在一起，也不使用选择公理。

## 70.4　同一个守卫的最小临界点也会受到影响

另有一条不需要 $U$ 的限制。对固定 $D\in\mathscr C$ 和高谓词 $P$，把所有可能响应 $T$、所有对应的低处守卫 $R$、一切允许的低处 $u$ 一并考虑。在某个 $\lambda$ 能如此响应时，记其最小临界点为 $c_P(\lambda)$，其余地方填零。这是一个序数函数，不需要为每个位置选图。

令 $P'=P\oplus c_P$。任一 $P'$ 的响应也可以当作 $P$ 的响应。在任何给 $P'$ 的 $T'$ 上，$c_P$ 必为常值。给定 $\lambda<\nu$ 属于 $T'$，由第一条可选一张低处 $u$ 固定 $c_P(\lambda)$，再由第二条延拓使 $\lambda$ 移到 $\nu$。这张图保持 $c_P$ 的图像关系，于是 $c_P(\nu)=c_P(\lambda)$。

因此每一个按新守卫允许的 $u$ 都必须固定 $c_P(\lambda)$。由于旧最小值仍然是下界，在新可响应的位置有

$$
c_{P'}(\lambda)>c_P(\lambda).
$$

这可以逐次迭代。到长极限层时不能只把全部旧谓词按序数打包，就当作每一步的下标都会逐点固定。
