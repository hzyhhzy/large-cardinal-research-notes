# 24　任意输入读出给出恰达满射界的测度链

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇可直接用于[第 21 篇](21-crossed-point.zh-CN.md)的 $V_L$。这里只假设 $Y^\circ_{\rm read}(h)$，始终在满足这条原则的 ZF 宇宙中推导。把非主正规测度 $D$ 称为可用，若对任意高目标都有[固定像记录](../main/34-self-measure.zh-CN.md)导出它。可用测度满足 $N(h,D)$。设

$$
X=V_{h+1}=\mathcal P(V_h),\qquad
\Theta(B)=\min\{\alpha:\text{$B$ 的子集不能满射到 $\alpha$}\}.
$$

后一个数也叫 Lindenbaum 数，其一般背景见 [Goldberg，第 2 节](https://arxiv.org/pdf/2106.05916#page=10)。$X$ 和 $\mathcal P(h)$ 都能编码自己的带有限标签的有限乘积，故各自的 $\Theta$ 是极限序数。

## 24.1　定理

有

$$
\boxed{\Theta(\mathcal P(h))=\Theta(X)=:\Lambda,\qquad
\operatorname{cf}(\Lambda)=\Lambda.}
$$

有一列可用测度 $(D_\xi:\xi<\Lambda)$。对任意 $\xi<\eta<\Lambda$，

$$
D_\xi=\Sigma_{D_\eta} z,\qquad o(D_\xi)<o(D_\eta),
\qquad o(D)=\operatorname{otp}({}^h h/D).
$$

可使 $z_i$ 在 $D_\eta$ 几乎处处是 $i$ 上的非主正规测度，并且当地的 $Q_{z_i}={}^i i/z_i$ 良序。这里每一对均有直接求和表示，不仅有传递闭包。序型 $o(D_\xi)$ 在 $\Lambda$ 中共尾。任何要求这些序型严格上升的链都不能再多一项。

## 24.2　先固定可用测度的良序

取一份高目标记录 $e$，写 $H=e(h)$。所有 $h$ 上的 $h$ 完备超滤 $D$ 都可按

$$
b_D=\min\bigcap_{A\in D}e(A)
$$

排序。交集非空可直接用[小源引理](../obstructions/02-small-source.zh-CN.md)的分块法。为完整起见，对 $\beta<H$ 按型 $\{A\in D:\beta\in e(A)\}$ 分块。各型按首个出现下标排序，且都是 $V_H$ 内一个有界秩集合的成员，因 $H$ 封闭，序型小于 $H$。对每个非全型的块，至少有一个 $A\in D$ 的 $e(A)$ 避开此块，故块的补集在 $e(D)$ 中。对全部此类补集取交就得所求。不同超滤在某个集合及其补上判断相反，故 $b_D$ 两两不同。

同一论证用 $[f]_D\mapsto e(f)(b_D)$ 说明 $Q_D={}^hh/D$ 良序。由于 $h\to h$ 的函数可用 $h$ 的子集编码，$o(D)<\Theta(\mathcal P(h))$。这里不需要超积的一般 Łoś 定理。

## 24.3　一次读出能汇总任意 $X$ 编号的旧测度

给定 $a:X\rightharpoonup\{D:D\text{ 可用}\}$，把整个函数作为一个输入。由任意输入读出，可固定一个可用的 $W$，使对无界高的 $\theta$ 有相应记录 $e$ 导出 $W$，并有 $e(f)(h)=a$。若没有这样的 $W$，对每个可能测度取可回答高度的最小严格上界，再用替代公理取统一上界即矛盾。这里固定的是同一输入的测度，不是所有输入共同的测度。

对每个 $x\in\operatorname{dom}(a)$，令

$$
z_i=f(i)(x\cap V_i)
$$

在无定义处填空集。因 $e(x)\cap V_h=x$，得到 $e(z)(h)=a(x)$。于是对每个 $A\subseteq h$，

$$
A\in a(x)\quad\Longleftrightarrow\quad
\{i<h:A\cap i\in z_i\}\in W .
$$

沿 $e$ 在 $h$ 的判定也说明对 $W$ 几乎所有 $i$，有 $z_i$ 为当地非主正规测度且 $Q_{z_i}$ 良序。良序性检查只量化该商集合及其子集，有有限层秩余量即可。

这就推出 $o(a(x))<o(W)$。具体按[有界商比较](../obstructions/05-reindex-collapse.zh-CN.md)的证明，令 $b(i)=o(z_i)$，在无效处填零。在有效处 $b(i)<h$，否则低秩函数集的子集可以满射到 $h$。对任一 $g:h\to h$，在有效且 $g[i]\subseteq i$ 的点用 $p_g(i)$ 记录 $[g\restriction i]_{z_i}$ 在当地商中的位置，其他处填零。闭包点包含闭无界集，故 $[g]_{a(x)}\mapsto[p_g]_W$ 是到 $[b]_W$ 严格前段的保序单射。所有输入仅要求同一次存在的 $W$，不依赖同时为 $x$ 选取任何外图。

## 24.4　长链与满射界

沿 $\alpha<\Theta(X)$ 递归。此前已有 $(D_\xi:\xi<\alpha)$，取一张到 $\alpha$ 的部分满射 $q:X\rightharpoonup\alpha$。上一节用于 $x\mapsto D_{q(x)}$，给出一个可用测度 $W$ 严格高于全部旧项，并逐一给出所需直接表示。按第 2 节的固定良序取**满足这些结论的首个测度**作为 $D_\alpha$，不把 $q$ 放入递归数据。故不要求有一列预选满射。

严格递增序列 $\langle o(D_\xi):\xi<\Theta(X)\rangle$ 落在 $\Theta(\mathcal P(h))$ 内。由 $\mathcal P(h)\subseteq X$，得定理中的等号和共尾性。

此外，每个 $\alpha<\Lambda$ 都有一张**由同一列统一给出**的部分满射 $s_\alpha:\mathcal P(h)\rightharpoonup\alpha$。只需把输入解码成函数 $g:h\to h$，输出其在 $Q_{D_\alpha}$ 中的位置，超过或等于 $\alpha$ 的输出舍去。由于 $o(D_\alpha)\ge\alpha$，这确为部分满射。

因此所有 $f:X\to\Lambda$ 在 $\Lambda$ 中有界。否则用 $(x,y)\mapsto s_{f(x)}(y)$，便从 $X\times\mathcal P(h)$ 的子集满射到 $\Lambda$，矛盾。若 $\Lambda$ 有较短的共尾序列，将它与定义 $\Theta(X)$ 给出的一张部分满射复合就违反此界。正则性得证。

## 24.5　层级范围

此结论在 $V_L$ 中给出的链是集合，且 $h$ 上超滤、函数商及相应的 $\Theta$ 对封闭高度 $L>h$ 绝对。可用测度指对 $V_L$ 内任意高目标可用，不能自动换成对外部宇宙任意高目标可用。

与[第 41 篇](../main/41-target-tower.zh-CN.md)的比较须区分两点。这里得到的是长度达到满射界的链，链上**每一项**都支持任意高目标的单行回应。没有给出每一项能支持整塔的结论。这里的良序也没有替每个输入指定一整行图或一张图的序数轨迹。
