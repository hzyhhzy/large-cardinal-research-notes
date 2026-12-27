# 35　同一超滤下两种提升的相等范围

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[第 34 篇](34-fixed-measures.zh-CN.md)的 $e,H,S,K$。本篇区分两种要求。

* 对带任意新谓词 $P\subseteq V_H$ 的一个指定结构，把它的全部**可定义**判断同时保真。
* 把所有任意给定的关系 $Z\subseteq V_{h+1}$ 一起保真。

前者给下界。后者即使允许不同的 $Z$ 采用不同图，也被[第 29 篇](29-two-rows-no.zh-CN.md)排除。

## 35.1　只要求有限层时

任一包含 $S$ 和全部 $\Pi^1_n$ 反射测试的 $H$ 完备超滤 $W$ 给出提升

$$
Z^W=\{Y\subseteq V_H:\{\alpha\in S:Y\cap V_\alpha\in k_\alpha(Z)\}\in W\}
\qquad (Z\subseteq V_{h+1}).
$$

若 $Z$ 由 $p\subseteq V_h$ 和一个 $\Pi^1_n$ 或 $\Sigma^1_n$ 公式 $\varphi$ 定义，即

$$
x\in Z\iff (V_h,\in,p,x)\models\varphi,
$$

则

$$
\boxed{Z^W=e(Z).}
$$

对给定 $Y\subseteq V_H$，右侧测试 $(V_H,\in,e(p),Y)\models\varphi$。左侧测试所用的本地参数是 $k_\alpha(p)=e(p)\cap V_\alpha$ 及 $Y\cap V_\alpha$。

这里需稍加注意。若 $\Sigma^1_n$ 句子为真，不能仅因 $W$ 包含全部 $\Pi^1_n$ 反射测试就直接略过它。先在全高度取一次存在见证，把它也作为谓词随余下的 $\Pi^1_{n-1}$ 矩阵一起反射，可知这类真句子的反射点集也在 $W$ 中。对否定式同样如此。因此左右判断一致。没有同时为每个 $Y$ 取见证。

例如 $n=1$ 时，[第 50 篇](../main/50-two-lifts.zh-CN.md)使用的非平稳集理想在此处两个提升**相等**。该篇原子情形下则不同。区别正是这里的 $W$ 要求包含所有平稳集的反射点集。

## 35.2　对整个目标理论的要求

取 $\theta>\Theta(V_{h+1})+\omega\cdot10$，在 $D(h,\theta)$ 上追加下列一条。

给定任意 $P\subseteq V_H$，有 $\alpha\in S$，使

$$
(V_{k_\alpha(\theta)},\in,\alpha,P\cap V_\alpha)
\equiv_{V_\alpha}
(V_{e(\theta)},\in,H,P).
$$

下标表示对来自 $V_\alpha$ 的所有有限元参数、所有一阶公式判断一致。两处显示的高度标记分别是 $\alpha$ 与 $H$，不要求 $H$ 固定在较小结构内。所有满足关系都针对集合。记为 $\mathsf B(h,\theta)$，只作为试探条件。

可以先取一个 $W$，使每个 $P$ 对应的通过点集都在 $W$ 中。理由与[第 34 篇第 1 节](34-fixed-measures.zh-CN.md)相同。把长度小于 $H$ 的列表压入一份由 $V_\rho$ 的子集编号的小表，$\rho<H$，编码为单一谓词。额外用一个标签标记 $\rho$，从而强制通过点 $\alpha>\rho$，所有位置编号都属于 $V_\alpha$。由带低秩参数的理论相等可同时检验每个位置。得到 $H$ 完备滤子，再延伸为 $H$ 完备超滤。**此处未断言**每个 $k_i$ 固定该 $W$，因为测试本身提到了整张行和 $k_\alpha(\theta)$。

同一推理现在给出

$$
Z^W=e(Z)\quad\text{对每个由 }(V_\theta,\in,h,p)
\text{ 一阶定义的 }Z\subseteq V_{h+1},\qquad p\subseteq V_h.
$$

此时关于任意新 $Y\subseteq V_H$ 的判断在大结构直接用 $e(p),Y$ 合成一个 $P$ 测试，较小结构直接用 $k_\alpha(p),Y\cap V_\alpha$。这次不限制 $\varphi$ 的类量词层数，因为两边本来就是集合结构。

## 35.3　下界与禁区

将 $D(h,\theta)$ 的平稳端点改为 $E_n(H,S)$，记作 $D_n(h,\theta)$，对任意 $\theta>h+\omega$ 成立记作 $Y_n(h)$。再记 $D_*(h,\theta)$ 为同一 $D$ 加上每次对任意 $P\subseteq V_H$ 有 $\alpha\in S$，满足

$$
(V_{\alpha+1},\in,\alpha,P\cap V_\alpha)
\equiv_{V_\alpha}
(V_{H+1},\in,H,P).
$$

对应的全目标断言记为 $Y_*$。高度标记和谓词作为常元。每个有限 $E_n$ 都是这一要求的后果。

有

$$
\begin{aligned}
D_{n+1}(h,\theta)&\Longrightarrow V_H\models Y_n(h),\\
D_*(h,\theta)&\Longrightarrow V_H\models Y_n(h)\quad\text{对每个有限 }n,\\
\mathsf B(h,\theta)&\Longrightarrow V_H\models Y_*(h).
\end{aligned}
$$

第一行是以 $S$ 为谓词反射 $E_n(H,S)$ 本身，此为 $\Pi^1_{n+1}$ 句子。第二行由第一行。第三行对 $P=S$，在 $V_{e(\theta)}$ 判断整个 $D_*$ 中关于 $S$ 的附加条件，所需 $V_{H+1}$ 的满足关系已是该结构内的集合。于是较小结构对 $S\cap\alpha$、高度 $\alpha$ 保持这一附加条件。三个情形都按[第 32 篇末节](32-any-height.zh-CN.md)办理，只须一个这样的 $\alpha$，利用 $V_\alpha\prec V_H$ 将可能的坏目标压到 $\alpha$ 以下。每条还给出 $V_h$ 中有某个高度满足相应全目标断言，因为 $V_h\prec V_H$。

但 $\mathsf B$ 不可随意加强。若允许每次另点名任意 $Z\subseteq V_{h+1}$，把 $k_\alpha(Z)$ 和 $e(Z)$ 当作两边的新常元，并要求全部 $P$ 仍能分别通过，则同样可取 $W$，由直接测试成员关系得到 $Z^W=e(Z)$。对每个 $Z$ 允许更换 $W,e,K,\theta$ 仍然矛盾。理由是先用任意一份记录给出 $h$ 上全部 $h$ 完备超滤的一张良序，并得到 $V_{h+3}$ 非平凡自图（将目标行固定 $H$ 的首图限制到 $V_{H+3}$ 再沿 $e$ 拉回）。之后把每个 $Z$ 的表示分别沿相应 $e$ 拉回。使用[第 29 篇](29-two-rows-no.zh-CN.md)的计数时，把正规测度族换成全部 $h$ 完备超滤族即可，良序和秩界完全一样。

因此对一个有希望的版本而言，参数上界很关键。即使允许任意 $P\subseteq V_H$ 在目标处变化，也不能直接把任意高一阶的源关系 $Z$ 成对点名。本篇未给 $\mathsf B$ 的相容性证明。
