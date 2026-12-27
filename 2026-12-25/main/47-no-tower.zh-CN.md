# 47　反证回溯到最早的一张保行图

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

**结论。** [吸收族的初等对称性](../early/absorption-symmetry.zh-CN.md)中的第一步 $T_1$ 已经矛盾。两个完整层、平稳性、共同测度、统一选图函数都不必假设。所有以此为底座的早期塔，包括自下标吸收塔、全塔对称、全参数平稳对称塔和平稳回应塔，一并排除。

发现线索来自 Goldberg 的 [Choiceless cardinals and the continuum problem，第 5 节](https://arxiv.org/pdf/2201.11557#page=7)。背景为 ZF。集合版在任一[封闭高度](00-baseline.zh-CN.md) $L$ 上工作。真类版在允许所述类作分离和替代参数的原背景上工作。以下把前者的 $V_L$ 或后者的 $V$ 简称为宇宙。仅在有界秩上使用满足关系。

## 一　只要这一点配置

$K=(k_i)$ 为一行临界点同为 $h$ 的初等自嵌入。另有一张对带 $K$ 谓词的宇宙初等的自嵌入 $\ell$。令 $d=\operatorname{crit}(\ell)$。仅用

$$
k_d(h)=d,\qquad k_0(d)=d .
$$

旧规则的同行吸收 $k_i k_d=k_d$ 对 $i<d$ 自动给出第二式。除该式外，第一节不再用同行吸收。

临界点 $h,d$ 均为封闭高度，且 $h<d$。对临界点的正则性，用假想的短共尾序列逐项固定即可。对更一般的低秩源共尾映射，定义域和值也逐点固定，故同样矛盾。

记 $X_r=V_{r+1}$，$\mathcal M_r$ 为 $r$ 上的全部正规测度。称 $Z\subseteq X_r$ 被捕获，是指存在 $D\in\mathcal M_r$ 和地方表 $(z_i:i<r)$，$z_i\subseteq V_{i+1}$，使

$$
x\in Z\ \Longleftrightarrow\
\{i<r:x\cap V_i\in z_i\}\in D
\qquad(x\subseteq V_r).
$$

**第一步，$h$ 处所有 $Z$ 都被捕获。** 给定任一 $Z\subseteq X_h$，定义

$$
f(i)=k_i(Z),\quad z_i=f(i)\cap V_{i+1}\quad(i<d),\qquad
U=\{A\subseteq d:d\in\ell(A)\}.
$$

$U$ 是 $d$ 上的正规测度。由于 $Z\in V_d$，$\ell$ 固定 $Z$。保持整行谓词给出

$$
\ell(f)(d)=k_d(Z),\qquad \ell(z)(d)=k_d(Z).
$$

第二式用 $k_d(Z)\subseteq V_{d+1}$。由于 $\ell(x)\cap V_d=x$ 对 $x\subseteq V_d$ 成立，$U,z$ 恰好在 $d$ 处捕获 $k_d(Z)$。沿 $k_d$ 拉回此存在命题，得到 $Z$ 在 $h$ 处被捕获。这里**没有**拉回指定的 $U$。这一步抽自[第 21.3 节](../extensions/21-crossed-point.zh-CN.md)，无需该篇的额外检验。

**第二步，$\mathcal M_h$ 能良序化。** 对 $D\in\mathcal M_h$ 令 $Y_D=\bigcap_{A\in D}k_d(A)$。按每个 $\beta<d$ 的型 $\{A\in D:\beta\in k_d(A)\}$ 分块。诸型按首现次序良序，数量小于 $d$，否则一个有界秩的集合 $\mathcal P(D)$ 已能部分满射到 $d$。每一块若型不等于 $D$，其补属于 $k_d(D)$，这是因为它避开了至少一个 $k_d(A)$。由 $d$ 完备性，$Y_D\in k_d(D)$。不同测度的 $Y_D$ 两两不交，故 $D\mapsto\min Y_D$ 可给出良序。此处未同时选择区分任意测度对的集合。详见[小源引理](../obstructions/02-small-source.zh-CN.md)。

**第三步，出现过长的序列。** 令 $X=X_h$，$\Lambda=\Theta(X)$ 为不能由 $X$ 的子集满射到的最小序数。地方表都可以编码为 $X$ 的元素，且 $X\times X$ 可单射到 $X$。捕获给出

$$
\mathcal M_h\times X\twoheadrightarrow\mathcal P(X).
$$

因此可良序的 $\mathcal M_h$ 必至少有 $\Lambda$ 项，否则就有从 $X$ 的子集到 $\mathcal P(X)$ 的满射。故存在 $\Lambda$ 长的不重复的 $V_{h+2}$ 元素列，每个元素是一个正规测度。

**第四步，出现排除该序列的自图。** $k_0$ 固定 $d$ 且移动 $h$。限制到 $V_{d+3}$ 得到非平凡初等自嵌入。沿 $k_d$ 拉回其存在性，得到 $V_{h+3}$ 的非平凡初等自嵌入。$h$ 是极限序数，特别是偶序数。Goldberg 定理 5.1 给出

$$
\operatorname{Hartogs}(V_{h+2})=\Theta(V_{h+1}).
$$

这里右侧是该文的 $\theta_{h+2}$。这恰好禁止第三步的序列。证毕。

## 二　原始情形的独立核查

原始行有 $k_0 k_d=k_d$。所以对给定的任何集合参数 $p$，在任何足够高的规定秩段 $V_\gamma$，均有非平凡初等自嵌入 $j$ 固定 $h,p$，临界点小于 $h$。取 $k_0$ 限制到 $V_{k_d(\gamma)}$，再沿 $k_d$ 拉回带参数 $k_d(p),d$ 的存在判断即可。利用这点可免去一般 Hartogs 定理。这里只用一份特定 $p$。

取 $p$ 为 $\mathcal M_h$ 的任一良序。由第三步前的捕获，所有 $X$ 上的部分预良序均可用 $p$ 的一个位置和 $X$ 的一个参数编码。对每个 $\eta<\Lambda$，选第一个能编码长度 $\eta$ 预良序的位置。在该位置**用全部有效编码**，以编码及其预良序定义域内的一点组成有序对，送到该点在相应商良序中的序号。这样给出一列统一的部分满射

$$
\phi_\eta:X\rightharpoonup\eta\qquad(\eta<\Lambda).
$$

若 $\eta=0$ 就用空函数。整列由 $h,p$ 定义，不需在每个位置再选一个编码。

任何 $b:X\to\Lambda$ 都有界，否则 $(x,y)\mapsto\phi_{b(x)}(y)$ 违反 $\Lambda$ 的定义。也不能有更短序数到 $\Lambda$ 的共尾函数，故 $\Lambda$ 正则。取 $\gamma$ 高于本文所需全部集合的秩并留出 $\omega$ 层，取固定 $h,p$ 的上述 $j$。则 $j$ 固定 $X,\Lambda,\phi$。

对每个 $a\in X$，如它编码一张 $V_h\to V_h$ 的图，按有界限制取并的公式写

$$
a^+(x)=\bigcup_{\rho<h}a(x\cap V_\rho)\qquad(x\in X).
$$

只考虑 $a^+$ 给出 $X\to X$ 函数的编码。称 $C\subseteq\Lambda$ 对 $a$ 合格，若无界，对严格递增的可数序列取上确界封闭，且

$$
\forall\eta\in C\qquad C\cap\eta=\phi_\eta[a^+[X]]
$$

其中右边只取部分函数定义域上的值。给定 $a$ 至多有一个合格集合，因为两个这样的集合交无界，且在每个共同点下截段相等。交无界只要交替取两集合的下一项、再取可数上确界。

$j\restriction V_h$ 的图有一个这样的编码。因 $j[h]$ 在 $h$ 中无界，$a^+=j\restriction X$。于是 $j[\Lambda]$ 是其合格集合。它无界且对可数上确界封闭，所需截段等式来自 $\phi_{j(\xi)}=j(\phi_\xi)$ 与 $\phi_\xi$ 的满射性。

令 $C_*$ 为所有合格集合的交。它仍无界。给定 $\beta<\Lambda$，对所有有效编码取相应合格集合中严格大于 $\beta$ 的首项，对这些值取上确界，所得仍小于 $\Lambda$。重复可数次再取上确界，便在每个合格集合内。整个 $C_*$ 从 $h,\phi$ 定义，故 $j(C_*)=C_*$。另一方面 $C_*\subseteq j[\Lambda]$，所以实际上 $j[C_*]=C_*$。良序的保序自同构必逐点不动。$C_*$ 的序型是 $\Lambda$，且其递增枚举被 $j$ 固定，因此 $j$ 固定 $\Lambda$ 之前全部序数，矛盾。

## 三　下探到什么位置

* 在早期全塔的第零层和第一层首张图上直接应用第一节即可。甚至不需要第一层有第二张图。
* 若只要求每个输入各自找到吸收行，端点集属于同一正规测度 $U$，取第一行 $K$，再以它作输入取第二行。两行端点集相交，第二行保持第一行的端点集，故第二行的临界点也在第一行端点集。由此直接排除[第 33 篇的 $N(h,U)$](33-readout.zh-CN.md)，不需要先做超积。
* 只要有一行 $K$ 和一张保持它的图 $\ell$，使 $k_{\operatorname{crit}(\ell)}(h)=\operatorname{crit}(\ell)$，就已足够。这个命中条件是首要检查项。
* 本篇没有排除单独一行、单独一行的平稳端点、保持它但临界点避开端点的图，也没有排除 club Berkeley 本身。
