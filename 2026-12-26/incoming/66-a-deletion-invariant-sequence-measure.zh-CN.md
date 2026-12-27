# 66　删除有限多项不改变的序列测度，及其不可分解性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [65](65-a-normal-measure-at-the-critical-limit.zh-CN.md)。记 $[d]^\omega$ 为严格递增函数 $x:\omega\to d$ 的集合。由于 d 正则，每条这样的序列都在 $V_d$。设

$$
          \vec d=(d_n:n<\omega),\qquad
          W=\{Y\subseteq[d]^\omega:\vec d\in h(Y)\}.
$$

这是一个 d 完备超滤，定义它无需取任一种可数乘积。下文的正规性只给坐标与上确界的边际。

## 一　所有有限删位和有限边际

令 $\partial_n$ 删去序列的第 n 项后保持递增次序。则

$$
             (\partial_n)_*W=W\quad(n<\omega),\qquad
             (x\mapsto x_i)_*W=U,\qquad (x\mapsto\sup x)_*W=D .
\tag{1}
$$

确实，给定 $Y\subseteq[d]^\omega$，$h(Y)$ 被 j 固定，因而被各 $j_n$ 固定。$j_n(\vec d)=\partial_n(\vec d)$，所以 $\vec d\in h(Y)$ 与 $\partial_n(\vec d)\in h(Y)$ 等价。首项边际是 U，刪去有限前缀即得每项边际，上确界直接按 D 定义读取。因此任一组有限删除都不改变 W。

每个长度为 k 的递增位置元组的边际恰是 U 的 k 重 Fubini 幂。这里按从左到右的下标顺序嵌套 U 量词。证明中只需以下普通正规性计算。若 $R\subseteq d^k$ 属于这个幂，就有 $Y\in U$ 使 $[Y]^k\subseteq R$。对 k 归纳，在前 $k-1$ 个位置取使末项截面在 U 中的集合，归纳得到一个同质集。对各 $\beta<d$，把 $\beta$ 以下的所有这些好前缀的末项截面取交，再对 $\beta$ 作对角交，与同质集及极限点集相交即可。前缀用有限个序数，可良序且数目小于 d。对偶情形用补集。

因为每一坐标边际都是 U，W 的可数完备性给出 $Y^\omega\cap[d]^\omega\in W$。故有限边际在每个属于相应 Fubini 幂的 R 上都取值一，证得等号。此处不能把“有限删除”直接写成“任意无限抽稀”。

## 二　沿 D 积分连局部真滤子都不行

记

$$
             L_\alpha=\{x\in[d]^\omega:\sup x=\alpha\}.
$$

不存在给 D 几乎每个 $\alpha$ 指定一个 $L_\alpha$ 上的可数完备真滤子 $F_\alpha$ 的表，使

$$
      Y\in W\quad\Longrightarrow\quad
          \{\alpha:Y\cap L_\alpha\in F_\alpha\}\in D
                        \qquad(Y\subseteq[d]^\omega).
\tag{2}
$$

甚至只要求 (2) 对首坐标尾段成立也不行。

在 $S_\omega^d$ 上，各个局部真滤子不可能包含全部集合

$$
                     \{x\in L_\alpha:x_0>\xi\}\qquad(\xi<\alpha).
$$

对单个 $\alpha$ 取一条可数共尾列即可看出，否则相应可数交为空。取第一个不属于 $F_\alpha$ 的 $\xi_\alpha$。这是从给定的滤子表唯一指定的退缩函数，不需选择各处的共尾列。D 正规，故 $\xi_\alpha=\xi$ 在大集上。可是 $x_0>\xi$ 属于 W，矛盾。

这个分解障碍只需首边际非主且含各个尾段、上确界边际正规并集中于可数共尾点。它与 [交叉核查 关于局部枚举破坏样本正规性的分析](../cross-checks/ad/02-set-base-obstruction.md) 所用的基集和检验不同。

## 三　大集上的抽稀和局部不可选择

若 $Y\in W$，可数完备性给出

$$
             \{x:\text{从 x 任删有限项所得序列都属于 Y}\}\in W .
\tag{3}
$$

因此 D 几乎每个 $\alpha$ 都有一个属于 $L_\alpha$ 的这种 x。若同时给定 $B\in U$，还可要求 $\operatorname{ran} x\subseteq B$。即使已经知道 (3)，仍然不能在 D 大集上选取其中一条 x，甚至不能逐点选出 [65 第二节](65-a-normal-measure-at-the-critical-limit.zh-CN.md) 的非空小族。

还有一项更局部的性质。令 $F:[d]^\omega\to V_d$ 满足在 W 大集上

$$
              F(x)\in V_{\sup x},\qquad F(\partial_0 x)=F(x).
$$

则 F 在 W 下有一个常值。把 F 的图作为 $V_d$ 的子集，$h(F)(\vec d)$ 为 $V_\delta$ 中的 j 固定点，秩小于 d，故是 h 固定的一项。特别地，无法在 W 大集上给每条序列的有限移位等价类指定一个与原序列同上确界的代表。逐项应用此计算并取可数交，会使上确界在 D 下为常数。

## 四　任意低谓词给出相同序列上的自图

给定 $A\subseteq V_d$，在 [65 式 (3)](65-a-normal-measure-at-the-critical-limit.zh-CN.md) 中可将“存在一条这样的列”加强为 **W 几乎每一条给定的 x 都是这样的列**，其中 $\alpha=\sup x$。证明直接在种子 $\vec d$ 上检验。同理对有限多个谓词和给定的低标签表。因而，(3) 所给的有限删位还可同时保证每条删位后的序列本身都实现这些自图要求。

第一节的有限边际没有指定这些可数长度上的性质。第二节也排除了用一族局部可数完备滤子来拼出它们。本文尚未由这些测度性质反推原来的两张图。
