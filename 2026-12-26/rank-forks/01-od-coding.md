# 01　低秩参数给短表编号

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 ZF 中设 $\delta$ 为 rank Berkeley，$b>\delta$ 为极限序数，$B=V_b$，$X=V_{b+1}=\mathcal P(B)$。记 $\mathrm{OD}(Y)$ 为可用有限多个序数及有限多个 $Y$ 成员定义的对象，$\mathrm{HOD}(Y)$ 为遗传地在 $\mathrm{OD}(Y)$ 中的对象。本稿中 $Y$ 只取 $B$ 或 $X$。写

$$
\theta=\min\{\xi:\text{没有 OD 的部分满射 }X\rightharpoonup \xi\}.
$$

这是[旧稿 105](../../2026-12-25/main/105-exact-od-cut.zh-CN.md)在低界 $b$ 所用的截点。本文的编码论证独立于该稿的分歧结构。思路来自 [Goldberg 的 coding lemma，第 4 节](https://arxiv.org/pdf/2201.11557#page=6)。这里仅处理外界 $\mathrm{OD}(X)$，因而可直接用保持整份序数可定义资料的一张高图，无需在内模型中找两张图。也直接处理 $\eta\to X$ 的表。

## 1　约定与结论

$B$ 对按通常配对编码的有限元组封闭，$X$ 中一个成员可以用标签打包有限多个 $X$ 成员以及自然数。定义代码可以取为秩段高度、公式号及有限序数元组。统一在集合结构中算满足性。因为 ZF 的有限公式反射，这给出的可定义性正是通常的 $\mathrm{OD}(Y)$。代码可以依最大序数、长度再依字典序作类良序，每个代码之前只有集合多个代码。取最小有用代码不必选择其成功输入。

对无序数界的任意有限批 OD 对象，在任意高处能取得同时固定它们及 $b,\delta$ 的秩段初等自嵌入，临界点在 $\delta$ 以下。只需点名定义中的序数以及正确计算定义的某个高度。有限标记论证见[旧稿 106 §1](../../2026-12-25/Rank-Berkeley-Mahlo.md)。在下文，遇到一族 OD 映射或表时，总是先把整族作为一件 OD 集合固定。

$\theta$ 由 Hartogs 上界存在，$\eta<\theta$ 时可统一取 OD 部分满射 $\pi_\eta:X\rightharpoonup\eta$，取首个可用代码即可。即使定义满射时允许再用一个 $X$ 成员，截点也不变。将所有成功参数与输入打包成一个 $X$ 成员再求值即可。

**短表引理。** 存在统一 OD 的表 $\langle C_\eta:\eta<\theta\rangle$，满足

$$
 C_\eta:X\rightharpoonup {}^\eta X\cap\mathrm{OD}(X)
 \quad\text{为部分满射。} \tag{1}
$$

特别地每个输出都可以由一个 $X$ 成员和整族 $C$、下标 $\eta$ 恢复。预先不需要给组成该输出的各行选出一组定义。

## 2　弱编码

固定 $0<\eta<\theta$ 及 $\pi=\pi_\eta$。称 $R\subseteq\operatorname{dom}(\pi)\times X$ 共尾，若每个 $i<\eta$ 都有 $(u,z)\in R$ 且 $i\le\pi(u)$。此约定也包括后继 $\eta$。

存在一张 OD 部分映射 $W:X\rightharpoonup\mathcal P(\operatorname{dom}(\pi)\times X)$，使每个共尾的 $R\in\mathrm{OD}(X)$ 都有一个仍共尾的子关系属于 $\operatorname{ran} W$。

反设不然。递归构造 $\delta$ 长的 OD 家族 $\langle\Gamma_i:i<\delta\rangle$，每个 $\Gamma_i$ 都是一批关系。第 $i$ 步，在先前各族中没有共尾子关系的共尾 $R$ 中，选能用某个 $X$ 输入给出这样的 $R$ 的首个定义代码，收进该代码下所有成功输入给出的 $R$。再收进它们的所有如下逐点像。任取图 $s:B\to B$，令

$$
s^+(u)=\bigcup_{\xi<b}s(u\cap V_\xi)\qquad(u\in X).
$$

图 $s$ 由一个 $X$ 成员编码。把 $R$ 的每个有序对两项都送经 $s^+$，保留第一坐标在 $\operatorname{dom}(\pi)$ 的对。这些像与原关系合并成 $\Gamma_i$。

递归能够继续，因为在第 $i$ 步先前全部关系由一张 OD 的 $X$ 上部分映射覆盖。每个前步只用其序号、成功输入、可选的 $s$ 和有限标签，前步序号小于 $\delta<b$。前步所选的代码序列由唯一递归给定，代入后无需作为输入。递归法本身仅用固定的定义代码检验及集合满足关系。若没有下一项，先前的覆盖映射就是所求 $W$。

取一张充分高的初等自嵌入 $j$ 固定 $b,\delta,\eta,\pi,\vec\Gamma$，令 $c=\operatorname{crit}(j)<\delta$。取第 $c$ 步的一份原始 $R$。关系 $R$ 没有共尾子关系属于任何 $\Gamma_i$，$i<c$。此断言只检查已经给定的关系族及包含、共尾等集合条件。故 $j(R)$ 没有共尾子关系属于任何 $\Gamma_i$，$i<j(c)$。

另一方面 $s=j\restriction B$ 时有 $s^+(u)=j(u)$，因为 $j[b]$ 共尾于 $b$。因此逐点像

$$
 \{(j(u),j(z)):(u,z)\in R\}
$$

恰属于 $\Gamma_c$，是 $j(R)$ 的子关系，且共尾。最后一点由 $\pi(j(u))=j(\pi(u))\ge\pi(u)$ 得出。这与 $c<j(c)$ 矛盾，证明弱编码。

## 3　从共尾子关系恢复一张表

按 $\eta<\theta$ 归纳证明 (1)。空表平凡。后继步，将前一步的代码与最后一项打包即可。对非零极限 $\eta$，先为每个 $\xi<\eta$ 用首个成功的 OD 代码统一取 $C_\xi$。取第 2 节给出的 $W$。

给 $f:\eta\to X$ 属于 $\mathrm{OD}(X)$。关系

$$
 R=\{(u,z):u\in\operatorname{dom}\pi,\ C_{\pi(u)}(z)=f\restriction\pi(u)\}
$$

也属于 $\mathrm{OD}(X)$，且每个 $\pi$ 标签都命中。取共尾子关系 $S=W(x)\subseteq R$。那么

$$
 f=\bigcup_{(u,z)\in S} C_{\pi(u)}(z).
$$

因 $\eta$ 是极限，该并覆盖每个坐标。对 $x\in X$ 做同一运算，限于各项有定义、并确为 $\eta\to X$ 函数的输入，给出一张 OD 部分满射。最后对所有 $\eta<\theta$ 取首个成功的代码，得到统一的 $C$。

## 4　两个直接推论

若 $d,e$ 为足够高的初等自图，固定 $b,\theta,C$，在 $B$ 上相同，且在 $\kappa$ 以下的序数上相同，其中 $\kappa\le\theta$，则

$$
 d(f)=e(f)\qquad
 (\eta<\kappa,\ f\in{}^\eta X\cap\mathrm{OD}(X)).
 \tag{2}
$$

事实上 $d,e$ 也在 $X$ 上同作用，按第 2 节的并式即可。取 $x$ 使 $f=C_\eta(x)$，两图均将右边送到 $C_{d(\eta)}(d(x))$。不要求它们各自固定 $f$、$x$ 或 $\eta$。

另一推论是每个 $\eta<\theta$ 都有某个 $\alpha<\theta$，使得 $\mathcal P(\eta\times B)\cap\mathrm{HOD}(B)$ 可由 $\alpha\times B$ 的 OD 部分满射覆盖。把子集看作一张 $\eta\to X$ 的表。只保留属于 $\mathrm{OD}(B)$ 的表，按其首个成功的定义代码分组。每组可由 $B$ 的输入枚举，全部出现的代码按固定良序排列，序型 $\alpha$ 是 $X$ 的 OD 部分满射像。只要把 (1) 的每个合格输出送到其组位置即可。于是 $\alpha<\theta$。这些子集的遗传可定义性自动成立，因为 $\eta$ 是序数，$B$ 传递且逐点包含于 $\mathrm{HOD}(B)$。

这里不把 $X$ 和 $B$ 当成同一个参数集。一个 $X$ 输入未必能由一个 $B$ 输入和序数定义。
