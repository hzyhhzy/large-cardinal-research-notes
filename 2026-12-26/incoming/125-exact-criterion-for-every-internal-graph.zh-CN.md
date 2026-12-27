# 125　哪些集合上能取完整限制图，恰由一条大小条件决定

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 $A=A_\eta^d$，$\eta>0$ 可为 $\infty$，取非平凡 $j:A\prec A$，令 B 为[124](124-the-first-obstruction-to-an-internal-restriction-graph.zh-CN.md) 的首次障碍。称 $X\in A$ 在 B 以下可编号，若有 $Y,h\in A$，$\operatorname{rank}(Y)<B$ 且 $h:Y\to X$ 满射。允许空域。

**定理。** 对每个 $X\in A$，下列条件等价。

1. $j\restriction X\in\mathfrak L_d$。
2. $j\restriction X\in A$。
3. X 在 B 以下可编号。
4. A 中没有从 X 的子集满射到 B 的函数。

特别地，该域族只取决于 j 的首次障碍，而不取决于它在更高处的逐点细节。

## 一　从图恢复大域上的作用

第一项推出第二项，因为图包含于 $X\times j(X)$，秩在界内。若 $h:Y\to X$ 是第三项的编号，124 给出 $j\restriction Y\in A$。于是

$$
           j\restriction X
              =\{(h(y),j(h)(j(y))):y\in Y\}
$$

在含这些集合参数的一个低模型内存在，且秩在界内。故第三项推出第二项。

若有 $p:X'\to B$ 是第四项所禁的满射，$X'\subseteq X$，并有 $j\restriction X\in\mathfrak L_d$，则同理

$$
             j\restriction B
                 =\{(p(x),j(p)(j(x))):x\in X'\}
                       \in\mathfrak L_d ,
$$

与 124 矛盾。因此第一项推出第四项。

## 二　无选择地得到低编号

设第四项成立。取 $\beta<d$ 使 $X\in L(V_\beta)$。若当前层有集合高度 $C_\eta$，则由它在此低模型中封闭及[104 第三节](104-a-low-diagram-and-absoluteness-for-relative-constructibility.zh-CN.md) 的凝聚，X 和所有成员都已出现在一个低于 $C_\eta$ 的构造层。真类处也可取某个共同的集合层。

在 $L(V_\beta)$ 内，每个 $x\in X$ 都可从一个有限公式树、一个有界的有限序数列和有限多个 $V_\beta$ 参数给出。把公式树和序数部分合称为形式码，按最大序数、有限长度及字典序固定一个良序。具体编码同 104 第三节。对每个 x 取能给出它的最小形式码 $a(x)$，不选低参数。所得 $a$ 及其像都在所取的低模型内，且在有集合高度的情形秩低于 $C_\eta$。这是因为可将码内所用序数限制在已选的那个构造层以下。

把值域的次序改为其序型 $\delta$。由第四项 $\delta<B$，否则按前 B 个值便有一个被禁止的部分满射。现在用一个 $\delta$ 以下的编号和一列有限低参数，按对应形式码取实际结果。只保留结果存在且属于 X 的输入。这就给出一个定义在

$$
                         \delta\times(V_\beta)^{<\omega}
$$

的某个子集上的满射。其域秩低于 B，函数图的秩在当前界内，二者都在同一低模型中。得到第三项。

整个论证只良序了有限公式及序数资料，没有预设任何 $V_\beta$ 可良序。尤其第三项不能一般地简写为 X 的基数小于 B。
