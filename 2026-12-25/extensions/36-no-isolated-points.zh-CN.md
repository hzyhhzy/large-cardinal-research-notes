# 36　若整段理论能下传，必有一族没有孤立点的超滤

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇给出[上一条原则 $\mathsf B(h,\theta)$](35-agreement.zh-CN.md)的一个结构性必要条件。在一个具体的超滤空间内，必须存在非空完美核。更强地，直接由 $e$ 导出的正规测度也在此核中，且它的每个邻域内都有严格多于 $h$ 个核成员。这里的“完美核”仅指没有孤立点的闭子空间，不附加可分、紧致或可度量的含义。

## 36.1　定义空间

令 $r=h$ 或 $H=e(h)$。对 $Q\subseteq V_r$，定义

$$
R^r_Q=\{\nu<r:\nu\text{ 是封闭高度，且 }
(V_{\nu+1},\in,\nu,Q\cap V_\nu)
\equiv_{V_\nu}(V_{r+1},\in,r,Q)\}.
$$

$\mathcal D_r$ 取 $r$ 上所有非主 $r$ 完备超滤中包含每个 $R^r_Q$ 的那些。没有要求正规。对 $A\subseteq r$ 记

$$
N_A=\{D\in\mathcal D_r:A\in D\}.
$$

这些集合是拓扑的一组开闭基，因有限交和取补分别对应底集的交与补。

由 $\mathcal D_r^0=\mathcal D_r$ 开始，每一步删去在当前余部中有某个基本邻域只含它一个点的成员，在极限步取交。记稳定后的余部为 $K_r$。这里全部 $r$ 完备超滤都可良序化，理由是在 $h$ 用[小源引理](../obstructions/02-small-source.zh-CN.md)，在 $H$ 沿 $e$ 搬运。故删除过程必在集合阶段稳定，否则沿区分阶段会有长于其 Hartogs 数的点列。整个余部的定义不需要把任何良序作为参数。

这个过程及以下运算在 $V_\theta$ 和 $V_{e(\theta)}$ 中都可计算。按[第 29 篇](29-two-rows-no.zh-CN.md)，$V_{h+3}$ 存在非平凡自图，所以所有 $h$ 完备超滤的集合基数低于 $\Theta(V_{h+1})$。若 $\mu$ 是该基数，删除步骤可沿良序关系编码在其任一 $\mu$ 大的子集上。也可以直接取实际稳定序数，因它的基数至多为 $\mu$，故严格低于 $\Theta(V_{h+1})$。按原假设 $\theta$ 有足够余量。相应秩界也沿 $e$ 搬到 $H$。因此 $e(\mathcal D_h)=\mathcal D_H$，$e(K_h)=K_H$。

## 36.2　所有被删点有统一的低秩代码

给 $A\subseteq r$，考察 $N_A\cap\mathcal D_r^\xi$。当存在某一级该集合恰为单点时，定义 $c_r(A)$ 为其中唯一成员。不同的级不会给出矛盾答案，因为这些集合按包含关系递减。反过来，任何被删去的点都在某一级成为这样的单点。所以

$$
c_r:\mathcal P(r)\rightharpoonup\mathcal D_r\setminus K_r
$$

是部分满射。定义只用 $r$，没有同时为各个被删去的点选代码。

设 $x\subseteq V_r$ 编码一对 $(A,z)$，其中 $A\subseteq r$，$z=(z_i:i<r)$ 且 $z_i\subseteq V_{i+1}$。各 $z_i$ 均在 $V_r$，故这种编码可用固定标签完成。记

$$
L_r(D,z)=\{Y\subseteq V_r:\{i<r:Y\cap V_i\in z_i\}\in D\}.
$$

定义一个 $Z_r\subseteq V_{r+1}$，只对有效编码且 $c_r(A)$ 存在者规定

$$
x\in Z_r\quad\Longleftrightarrow\quad x\notin L_r(c_r(A),z),
$$

无效情形一律判不属于。于是每个被删点 $D$ 和任意表 $z$ 都有 $Z_r\ne L_r(D,z)$。同时 $Z_h$ 在 $V_\theta$ 可由 $h$ 一阶定义，且 $e(Z_h)=Z_H$。

## 36.3　目标与源处都有核成员

取[第 35 篇](35-agreement.zh-CN.md)使所有通过点集同时为大的 $H$ 完备超滤 $W$，它包含 $S$。把高理论限制到其中可定义的 $V_{H+1}$ 及满足关系，可知 $R^H_Q\in W$ 对全部 $Q$ 成立。因此 $W\in\mathcal D_H$。

由第 35 篇的相等结论，

$$
Z_H=e(Z_h)=Z_h^W=L_H(W,z),
$$

其中 $\alpha\in S$ 时取 $z_\alpha=k_\alpha(Z_h)$，别处填空。因此 $W$ 不可能是任何一个被删点，得到

$$
\boxed{W\in K_H.}
$$

令 $U=\{A\subseteq h:h\in e(A)\}$。每个 $R^h_Q$ 都在 $U$ 中，因为 $e(Q)\cap V_h=Q$，而 $e$ 逐点固定 $V_h$ 并在相关秩段上初等。故 $U\in\mathcal D_h$。若 $A\in U$，则 $h\in e(A)$，对每个 $\alpha\in S$ 有 $k_\alpha(h)=\alpha$、$k_\alpha(e(A))=e(A)$，故 $S\subseteq e(A)$。于是 $W\in K_H\cap N_{e(A)}$，沿 $e$ 拉回得 $K_h\cap N_A\ne\varnothing$。$K_h$ 在 $\mathcal D_h$ 中闭，故

$$
\boxed{U\in K_h.}
$$

## 36.4　借任意参数行隔离一个正规点

本节只用 $U\in K_h$、$U$ 正规，以及[任意参数的高目标单行](../main/32-range.zh-CN.md)在 $h$ 处成立。后者由给定的 $D(h,\theta)$ 拉回到只高于 $h$ 有限多层的目标就够。

任取 $A\in U$。反设 $(K_h\cap N_A)\setminus\{U\}$ 可由某个 $\nu\le h$ 编号，记为 $(D_\xi:\xi<\nu)$。取一行 $j_i$ 共同固定该列、$U$ 与 $h$，其临界点为 $d$。记

$$
B=\{\alpha<h:\forall i<\alpha\ j_i(\alpha)=\alpha\}.
$$

有 $B\in U$。事实上每张 $j_i$ 都在 $U$ 几乎处处逐点不动，否则在移动点上用 $p_\alpha=\{X\subseteq\alpha:\alpha\in j_i(X)\}$ 可得 $U=\Sigma_U p$，违背对角线。再用 $U$ 正规性取对角交。详见[第 16 稿第 2 节](../obstructions/16-common-fixed-and-traces.zh-CN.md)。

现在有一个 $C\in U$，满足 $C\subseteq A\cap B$ 且 $C\notin D_\xi$ 对所有 $\xi<\min(d,\nu)$ 成立。为此，对较短的列 $U\setminus D_\xi$ 用[第 48 篇第 4 节](../main/48-normal-but-not-derived.zh-CN.md)的小范围收集得到 $\sigma\subseteq U$，遇到每一个差集，且由某个 $V_\rho$ 的子集编号，$\rho<h$。这些集合的交仍在 $U$ 中。理由是按对 $\sigma$ 中全部集合的归属型对 $h$ 分块，按首现次序排序，型数小于 $h$，而 $U$ 完备，故取中某一整块。所取块包含在每个 $\sigma$ 成员中。将交与 $A\cap B$ 再取交即可。空列时直接取 $A\cap B$。

若还有某个 $D_\xi$ 含 $C$，取最小的这种 $\xi$。每张 $j_i$ 固定列，且逐点固定 $C$ 的尾部。故 $D_\xi$ 含 $j_i(C)$，由最小性得 $j_i(\xi)\le\xi$。这迫使 $\xi<d$，与 $C$ 的选取冲突。于是 $K_h\cap N_C=\{U\}$，违反 $K_h$ 没有孤立点。故

$$
\boxed{\forall A\in U\quad |K_h\cap N_A|>h.}
$$

这段论证适用于 $K_h$ 中的每一个正规成员，给出了不使用逐项选择的隔离判准。本篇只给候选的必要条件，未给出相容性结论。
