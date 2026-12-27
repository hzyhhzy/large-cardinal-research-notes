# 41　小参数集上的全部同时取值可以良序

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇使用 [34](34-uniform-seed-prediction.md)、[35](35-simultaneous-promotion.md)、[37](37-local-wellfoundedness-test.md)。$\delta$ 是最小 rank Berkeley 基数，$c=m(x)$，$b>\delta+\omega$。记 $\mathcal W^+$ 为所有充分高的局部上图给出的 $W_e$，固定一个共同的高度下界，使 [34](34-uniform-seed-prediction.md) 的结论可用。下文的 $d$ 不要求是某个指定 $W_e$ 对应的下图。

## 1　完备性

每个 $W\in\mathcal W^+$ 对任意 $Z\in V_c$ 索引的交封闭。取一张给出 $W$ 的 $e$，则 $e(Z)=Z$ 且 $e$ 逐点固定 $Z$。一族 $(A_z:z\in Z)\subseteq W$ 的像在每个下标处都包含种子 $x$，所以 $x\in e(\bigcap_{z\in Z}A_z)$。

由 [35 (3)](35-simultaneous-promotion.md)，给定任意 $\xi<\delta$，都有 $d\in\mathcal H_x$ 使

$$
               \operatorname{crit}(d)=c,\qquad d(c)>\xi .
$$

对每个 $W\in\mathcal W^+$，$d(W)$ 是 $x$ 上的超滤，对任何 $Z\in V_{d(c)}$ 的交封闭。转移的是对所有低秩下标集的断言，诸图和涉及 $x$ 的幂集都在 $V_{G(x)}$ 内。

## 2　任意一张低下标表

给定 $Y\in V_\delta$ 和任意表 $\vec A=(A_z:z\in Y)$，$A_z\subseteq x$。则

$$
         \boxed{\,\mathcal T_{\vec A}
                =\{\{z\in Y:A_z\in W\}:W\in\mathcal W^+\}
                \text{ 可良序，且势严格小于 }\delta.\,}          \tag{1}
$$

不要求 $Y$ 可良序，不要求 $\vec A$ 是 OD 的。

确实，取单个 $d$ 如第 1 节使 $Y\in V_{d(c)}$。固定任一 $W$，则 $d(W)$ 对每个 $z\in Y$ 恰在 $A_z\in W$ 时含 $d(A_z)$，否则含其补集。对整个 $Y$ 同时取交，得到 $d(W)$ 大集

$$
                 \{v<x:\forall z\in Y\quad
                       v\in d(A_z)\ \longleftrightarrow\ A_z\in W\}.
$$

特别地，所有取值型都出现在下面这张以序数作下标的表中

$$
                   v\longmapsto \{z\in Y:v\in d(A_z)\}.
$$

按第一次出现的位置得到良序。这里用 $d(A_z)$，不能改写成 $d(\vec A)_z$。

该良序的底集与关系都属于 $V_\delta$，因为各项是 $Y$ 的子集。取高度充分大、临界点高于两者的秩而低于 $\delta$ 的真图。它固定整个良序也固定各点，从而固定其序型及以下每个序数，所以序型低于该临界点。

## 3　三个特别情形

1. 对任何 $Z\in V_\delta$ 和任意 $s:x\to Z$，整个
   $\{s_*W:W\in\mathcal W^+\}$ 可良序，且势小于 $\delta$。取 $Y=\mathcal P(Z)$，令 $A_T=s^{-1}[T]$。
2. 对所有充分高见证，将其配对下图在临界点 $c$ 上导出的正规测度收集起来，所得族可良序。取 $s(v)=m(v)$，若 $m(v)$ 未定义或不小于 $c$ 则补零。由 $e(m)(x)=c<e(c)$，有 $e(s)(x)=c$。因此
   $s_*W_e=\{T\subseteq c:c\in e(T)\}$，也正是配对下图的相应测度。
3. 所有 $W\cap\mathrm{HOD}$，$W\in\mathcal W^+$，组成一个在 $V$ 中可良序的集合，势小于 $\delta$。只用 [40](40-hod-labels.md) 的规范表 $(A_i:i<\mu)$ 就能区分全部不同的迹，因为每个 OD 子集在 $\mathcal W^+$ 上与某个 $A_i$ 等价，且 $\mu<\delta$。由 (1) 即可。

第 3 项并未证明每个迹是 HOD 的元素。取最早实现时用了 $d$ 作参数，不能预设该参数可消去。

## 4　区分表出现的位置

上述共同取值是在 $d(W)$ 上得到的。不能在 (1) 的证明中无条件地将它换为 $W$。更确切地，若 $d$ 的临界点为 $c$，则

$$
             \{v<x:c\le m(v)<d(c)\}\in d(W)
                       \qquad(W\in\mathcal W^+).
$$

因为 $m$ 是在 $V_{G(x)}$ 内由 $p,x$ 正确计算的低表，$d(m)=m$，而 $m$ 在 $W$ 下集中于 $c$ 以下且在 $c$ 中共尾，由第 3 节的正规测度计算即得。应用 $d$，可将界 $c$ 放在 $d(c)$ 以下。

每张临界点为 $c$ 的 $d'\in\mathcal H_x$ 都移动 $[c,\delta)$ 上的每个序数。如果 $d'(v)=v$ 且 $m(v)$ 有定义，则 $d'(m(v))=m(v)$。所以

$$
                \operatorname{Fix}_x(d')\notin d(W)
$$

对所有这些 $d'$ 同时成立。相反，每个 $W\in\mathcal W^+$ 均包含它们。故不能直接在旧超滤上用 $d(W)$ 的取值点构造区分列。
