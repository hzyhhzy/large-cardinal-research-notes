# 24　高处扩张能同时固定哪些参数

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 ZF 中假定 $10(d)$。固定其一张长图 $p$ 及测度 $D$，写 $L=p(d)$。先在 $V_L$ 中给出一条新规则，再证明 $V_L$ 的确满足它。若 $L$ 是 10 在 $d$ 的最小目标，这条规则就在 $V_L$ 中与 $\neg 10(d)$ 共存。

## 一　同一个高处高度容纳全部输入

沿用 [21](21-stationary-families-and-closure.md) 的 $\mathcal R_d,\mathcal S_d$，两者现在都在所论的 ZF 模型内计算。对 $d$ 上非主正规 $d$ 完备超滤 $B$ 以及有限个序数 $\vec\beta$，写 $J(d,B,\vec\beta)$ 表示下列断言。

对无界多个封闭高度 $H>d$ 且 $H$ 超过 $\vec\beta$ 的每项，每个 $X\subseteq V_d$ 都有一族 $V_H$ 的初等自图，满足

1. 各图固定 $d,X$ 和 $\vec\beta$ 的每项，共同临界点 $a<d$。
2. 在整个 $V_H$ 上满足 [07](07-stationary-equations.md) 的两条方程。
3. 全体首跳之集属于 $B$。这些首跳自动都小于 $d$。

先确定 $H$ 再任取 $X$。不要求给每个 $X$ 选择一族。限制到 $V_d$ 即知 $B\in\mathcal R_d$。高处族的跳点在 $d$ 中平稳，并没有在 $H$ 中无界。

考虑规则

$$
  J(d)\quad\Longleftrightarrow\quad
     \forall\vec\beta\in\mathrm{Ord}^{<\omega}\quad
     \exists B\in\overline{\mathcal S_d}\quad J(d,B,\vec\beta).
$$

这里 $\mathrm{Ord}^{<\omega}$ 只表示对所有有限序数元组的量词。

## 二　逼近定理

设 $\mathcal A$ 是在 $V_L$ 里用 $d$ 和固定有限个 $V_{d+1}$ 中的参数定义的一族非主正规 $d$ 完备超滤，且 $D\in\mathcal A$。则对 $V_L$ 内任何有限序数元组 $\vec\beta$，有

$$
          D\in\overline{\{B\in\mathcal A:J(d,B,\vec\beta)\}}.
$$

这里的 $J$ 也在 $V_L$ 中解释。特别地，可取 $\mathcal A=\mathcal R_d\cap\overline{\mathcal S_d}$，因为 [21 第二节](21-stationary-families-and-closure.md) 的逼近证明对任何见证 10 的目标都适用。

**先取一组共同固定的高度。** 在外部令

$$
       I=\{i:V_d\prec V_d\mid F_i\in D\},
       \qquad q_i=p(i)\quad(i\in I).
$$

每张 $q_i$ 是 $V_L$ 的初等自图，固定 $d$，限制到 $V_d$ 为 $i$。每个 $F_{q_i}=p(F_i)$ 都属于 $p(D)$。这些固定点集的交仍在 $p(D)$。具体地，按各点属于哪些 $F_{q_i}$ 分型。型是 $I$ 的子集，按首个出现位置良序，且 $I\subseteq V_{d+1}$，故型数小于 $L$。每一坏型都不在 $p(D)$，由 $L$ 完备性即可。无需给各型选择一个见证 $i$。

$D$ 含封闭高度集，因为在 $p$ 的种子处 $d$ 是封闭高度。故 $p(D)$ 也含封闭高度集。因而有无界多个封闭 $H<L$ 被所有 $q_i$ 固定。这些高度和这些图可在外部先取好，使用时只需有界的限制，全部属于 $V_L$。

**再排除最小的坏元组。** 固定 $Y\in D$。若结论不成立，就在 $V_L$ 中取长度最小、该长度下字典序最小的 $\vec\beta$，使不存在 $B\in\mathcal A$ 含 $Y$ 且满足 $J(d,B,\vec\beta)$。这个元组由 $d,Y$ 及 $\mathcal A$ 的定义参数唯一确定。

任取 $X\subseteq V_d$。在原高度用 10 取得一族 $K$，保持 $X,Y$ 和 $\mathcal A$ 的定义参数，跳点集 $S\in D$。每个 $i\in K$ 固定 $S$ 的一段尾巴，故属于 $I$。于是 $q_i$ 固定上述参数。这里对 $Z\subseteq V_d$ 用的是 $q_i(Z)=i^+(Z)$。因此 $q_i$ 固定最小坏元组的每一项。

取前面任一足够高的共同固定高度 $H$。全族

$$
                 \{q_i\restriction V_H:i\in K\}
$$

属于 $V_L$，满足第一节的全部要求，且使用的是 $D$ 本身。方程在 $V_L$ 上先由 $q_i\in p(K)$ 得出，再限制到共同固定的 $V_H$。首跳未改变，因为 $q_i\restriction V_d=i$。任意 $X$ 均可如此处理，所选 $H$ 不随输入而变。由此 $V_L\models J(d,D,\vec\beta)$，与 $Y\in D\in\mathcal A$ 及最小坏元组的定义矛盾。定理得证。

最小化用在“没有任何合格的 $B$”上。对一个先给定、未列入定义参数的 $B$，不能照此推出 $J(d,B,\vec\beta)$。

## 三　高处还可以固定哪些对象

由[旧稿 63 的移动引理](../../2026-12-25/main/63-countable-test.zh-CN.md)，若 $d$ 和 $\rho_d(C)$ 都固定，$d$ 上的 $d$ 完备超滤 $C$ 就被固定。此处的函数商良序见 [20 第三节](20-virtual-support-at-the-first-target.md)。给定有限多个这样的 $C$，把秩列入 $\vec\beta$，便得到同时固定它们的扩张，且对低图 $i$ 有 $F_i\in C$。事实上同一秩层内的所有超滤都同时固定。

也可在 $V_L$ 中固定一个公式，要求扩张固定由 $d$、有限个 $V_{d+1}$ 参数和给定有限个序数唯一定义的另一个对象 $Z$，并把 $H>\operatorname{rank}(Z)$ 写入检验。对序数参数作第二节相同的最小化，若有坏元组，原 $q_i$ 就会固定整个 $Z$，把共同固定高度取足够高仍得矛盾。对一个固定公式的这项结论也可用于一列超滤。若这列长小于 $d$，可以另要求响应的临界点高于列长，做法是在求原族时标记该列长作为序数对象。对参数化的列长，可将“列长小于 $d$ 时临界点高于列长”一并放入最小化的结论。此时整列逐项固定。

这并不许可任取可数列。对 $d$ 处任一真实短图，[旧稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 都给出一列可数多个测度，禁止非平凡低图的固定点集同时属于它们。这里在 $V_L$ 中也有这种短图，见 [20 第二节](20-virtual-support-at-the-first-target.md)。于是有限个任意序数参数和任意可数序数列之间确有区别。

## 四　模型推导与界限

由第二节取 $L$ 为最小实现目标，

$$
   V_L\models J(d)\wedge\neg 10(d),\qquad
   V_d\models\mathrm{ZF}+\text{“无界多个高度满足 }J\wedge\neg 10\text{”}.
$$

第二个结论由 $V_d\prec V_L$ 得出。规则 $J(d)$ 直接包含 21 的 $C(d)$。没有证明从 $J(d)$ 可以得到更小高度的 $C$，也没有给出 $J$ 或 10 的无条件相容性。

若要求响应的高图固定所用的 $B$ 自身，需要在 $J(d,B,\vec\beta)$ 中额外固定 $\rho_d(B)$。第三节只处理先指定的测度或可按规定参数定义的对象。选择见证 $B$ 以后再把其秩加到参数中，会更换允许使用的 $B$。本文没有作此交换。
