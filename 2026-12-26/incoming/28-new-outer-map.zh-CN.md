# 28　新超滤实际来自一张完整的泛型向外图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

保留 [27](27-full-bounded-order.zh-CN.md) 的假设和 b、B、C。与其只记函数的序数值，还可以在每一站保留一张真正的初等图。结论如下。

**定理。** 存在地面集合力迫，给出

$$
        \Pi:(V_{b+1})^M\longrightarrow(V_{C+1})^M,\qquad
        \operatorname{crit}(\Pi)=b,\qquad
        D=\{Y\in\mathcal P(b)^M:b\in\Pi(Y)\}\notin M.
\tag{1}
$$

$\Pi$ 全初等，两个结构都是地面的完整秩段。此外，若 $I\in V_b^M$，且 $(Y_x:x\in I)$ 是地面中给定的 $V_{b+1}$ 元素族，则 $(\Pi(Y_x):x\in I)$ 是地面集合。

更强，固定 $i,c\in K$，$i(\beta)=b$，$c(\beta)=C$。对于任意一族如上的 $(Y_x:x\in I)$，可在某个条件以下同时要求

$$
                      \Pi(Y_x)=E_{i,c}(Y_x)\qquad(x\in I).
\tag{2}
$$

因此即使先同意这一整族上的给定实际转移图，仍可以使在 b 处导出的超滤区别于每一张地面候选。

## 一　每一站记录到 C 的初等图

使用 [25 第一节](25-new-normal-trace.zh-CN.md) 的节点。把 27 的序数表换成

$$
      Q_j:V_{g_j+1}\longrightarrow V_{C+1}
        \quad\text{初等},\qquad \operatorname{crit}(Q_j)=g_j .
$$

保留 $p_j=h_j(P_b)$，$N_j=\mathrm{ran}(p_j)$。要求

$$
 \begin{split}
      &Q_j(X)\cap V_b=p_j(X)\qquad(X\subseteq V_{g_j}),\\
      &b\in Q_j(X)\quad\Longleftrightarrow\quad
                   g_j\in p_j(X)\qquad (X\subseteq g_j),\\
      &p_j(X)=p_l(Y)\quad\Longrightarrow\quad Q_j(X)=Q_l(Y).
 \end{split}\tag{3}
$$

追加后全部旧图不变。

实际节点的第 j 项来自 $a\in K$，$a(\beta)=g_j<b$。取

$$
                     p_j=E_{a,i},\qquad Q_j=E_{a,c}.
$$

由三角等式 $Q_j=E_{i,c}p_j$，立得截段及相容性。成员判定由 $a\cdot i$ 固定 $E_{a,c}(X)$ 且把 $g_j$ 送到 b 给出。

## 二　为何高图可以放入节点

对 $b<d=k(\beta)<C$ 和 $r=i\cdot k$，有

$$
                     r(Q_j)=Q_j \tag{4}
$$

对每个实际旧项成立。事实上，其定义域被 r 逐点固定，全部函数值是 $E_{i,c}$ 的值，由 [27 式 (4)](27-full-bounded-order.zh-CN.md) 被 r 固定。特别地，这里是固定**一张高图作为集合**。它的临界点 $g_j$ 严格低于 r 的临界点 b，因而没有要求一个低临界点图固定临界点更高的整张向外图。

照 27 第三节对每个节点单独建立稳定禁表。若一个实际节点被要求排除 $U_b$，则这个值可用 $b,\beta,P_b,C$、低节点码及这组有限高图唯一定义。由于 C 及这些高图都被 r 固定，将低节点码按秩截段，在 t 处计算同一唯一定义，便得某个 z 使 $r(z)(b)=U_b$。种子对角排除这个等式。

于是实际节点的任一失败挑战搬到 d 后，仍可追加实际 i，配上 $Q_{\mathrm{new}}=E_{i,c}$。该项的 $p_{\mathrm{new}}$ 是 $r|V_{b+1}$，能排除要求排除的像候选。旧 $Q_j$ 在转移中依 (4) 完全不变。照 27 第五节的共同终点失败秩比较，空列及所需实际列都留下。稳定后没有节点能决定一张地面候选。在此力迫下，[24](24-full-ground-limit.zh-CN.md) 的直极限结论及 25 的逐段地面测度结论均保持。

## 三　并合到整个后继秩

按 24，泛型给出递增初等子结构 $N_j$，其并是 $(V_{b+1})^M$。定义

$$
                        \Pi(p_j(X))=Q_j(X).
$$

由 (3) 良定义。任意有限组参数落在同一个 $N_j$，由 $p_j,Q_j$ 的元素性可在该站比较任一公式，故 $\Pi$ 初等。每个 $x\in V_b^M$ 在充分晚的站都被 $p_j,Q_j$ 逐点固定，而 $\Pi(b)=C$。由第二行 (3) 得 (1) 的种子公式。逐节点的禁表保证任何地面候选都能被有限追加排除，故 $D\notin M$，特别地 $\Pi\notin M$。

对第一段所说的低秩索引族，按 24 第四节，整族落在同一站，原像均为 $Y_x\cap V_{g_j}$。所以只需在地面使用一张 $Q_j$ 即可计算全体 $\Pi(Y_x)$，无需把整条泛型列放进地面。

## 四　可以先同意给定的实际图

把存在一项追加、捕获全部 $Y_x$ 且 $\Pi$ 在其上具有 (2) 所给读数的要求沿 r 搬到 d。这里把关于 $\Pi$ 的要求直接写成存在 X 使 $p_{\mathrm{new}}(X)$ 及 $Q_{\mathrm{new}}(X)$ 分别取指定值。由于 r 逐点固定 I，右边各个 $E_{i,c}(Y_x)$ 被 r 固定，高处目标为

$$
           p_{\mathrm{new}}(X_x)=r(Y_x),\qquad
           Q_{\mathrm{new}}(X_x)=E_{i,c}(Y_x).
$$

在 d 处从空列追加实际 i，取 $X_x=Y_x$ 即可。拉回便得所需条件。若希望首跳越过预定 $\eta<b$ 或另行登记一个固定谓词，也一并沿 r 搬运即可。

## 五　对 27 的解释及边界

每个地面 $f:b\to V_b$ 的图都在 $\Pi$ 的定义域。定义

$$
                        [f]_D\longmapsto\Pi(f)(b)\in V_C^M .
$$

它保真且反映成员关系和相等。更一般地，对地面 $f_1,\ldots,f_n:b\to V_b$ 及固定公式 $\varphi$，

$$
 \{\xi<b:V_b^M\models\varphi(f_1(\xi),\ldots,f_n(\xi))\}\in D
 \ \Longleftrightarrow\
 V_C^M\models\varphi(\Pi(f_1)(b),\ldots,\Pi(f_n)(b)).
$$

这是将该公式限制到 $V_b$ 后沿 $\Pi$ 搬运。没有从中使用选择公理推出值域为初等子结构。特别地，序数值函数正得到 27 的良序。

$\Pi$ 的定义域是地面后继秩。它不是新宇宙的 $V_{b+1}$，也没有延长到包含地面 $U_b$ 的下一个幂集。通用列在 b 中可数共尾，D 在新宇宙中仍不对外部可数列完备。
