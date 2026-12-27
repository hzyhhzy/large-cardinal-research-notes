# 43　每个足够大共尾度上的首次无界作用

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇只用 [30](30-hereditary-small-model.md)、[35](35-condensation.md) 和 [37 第三节](37-all-bounded-predicates.md) 所用的高图固定法。全部结论都在 $W'$ 中。证明用到的共同值域论证也见 [rank-forks 第 24 篇](../rank-forks/24-recursive-screen.md)。

## 一　有界结构的自图

设 $M\in H$ 是任意传递集合，$d\in M$。给 $M$ 加上有限个指定关系。再给定有限个 $H$ 的成员作外部标记及 $\xi<d$。有一张 $\mathfrak H$ 的外部自图固定 $M$、指定关系、各标记，临界点介于 $\xi$ 和 $d$ 之间。这里 $\mathfrak H$ 仍带 [36](36-the-seed-cut.md) 的类。

理由是每个关系作为小集的子集也在 $H$ 内。统一用 $E$ 读取有限个参数，然后在 $V_L$ 中如 37 一样取高处自图。其在 $M$ 上的限制属于 $H$，给出了 $W'$ 内相应的初等自图。故 $d$ 在不满足幂集公理的 $H$ 中，对所有集合大小的传递结构都有这种性质。

以下也可直接把高图作用于含序数论域的多类集合结构，再取其限制。若一张自图族连同值域交集本身都是 $H$ 的成员，便可同时令高图固定这些集合。外部图不需要属于 $W'$。

## 二　共尾度至少为 $d$ 时

取 $d<\theta<K$，$\operatorname{cf}(\theta)\ge d$。考虑集合结构 $\mathfrak M_\theta$，包含序数论域 $\theta$ 与 $X$ 论域及其自然关系，常元 $d$，以及表示各 $\beta<\theta$ 的全体序数二元关系的论域和求值关系。例如用标签 $(\beta,A)$，其中 $A\subseteq\beta^2$。整个结构在 $H$ 中，因 [32](32-uniform-coding.md) 给出每个相应幂集的小性，再用小并封闭性。加入序数论域与 $X$ 内 $d$ 以下序数的自然识别关系，并可另加任意给定的有限个关系。

固定 $\xi<d$。记 $\mathcal J_\xi$ 为这结构中序数临界点在 $(\xi,d)$ 的全部初等自图。它在普通复合下封闭。下文只论序数作用。由关系论域完整，若 $\alpha<\theta$ 是极限且 $j(\operatorname{cf}\alpha)=\operatorname{cf}\alpha$，则

$$
                         j(\alpha)=\sup j[\alpha].
$$

取一条共尾列的图沿 $j$ 搬运，使用下标论域的逐点像共尾即可。特别地在可数共尾点连续。

**命题。** 存在

$$
         h_\xi=\min\{\alpha<\theta:
                        \sup_{j\in\mathcal J_\xi}j(\alpha)=\theta\}.
                     \tag{1}
$$

若不成立，对每个输入取所有像的上确界加一。从任给的界以上起，反复取严格超过当前点和它的这个界的序数，做可数次取上确界。由 $\operatorname{cf}\theta\ge d$，得到小于 $\theta$ 的共同固定点。于是

$$
                 Y=\bigcap_{j\in\mathcal J_\xi}j[\theta]
$$

共尾，递增枚举 $e:\nu\to Y$ 的长度 $\nu\ge d$。$Y,e\in H$，这里不必假设 $\mathcal J_\xi$ 本身小。用第一节的方法取一张外图 $L_0$ 保持所用结构、$Y,e$，临界点在 $(\xi,d)$。其在该结构上的限制属于 $\mathcal J_\xi$，故 $Y\subseteq L_0[\theta]$。

任取 $\alpha<\nu$。存在 $\beta<\theta$ 使 $L_0(\beta)=e(\alpha)$。因 $L_0(Y)=Y$，有 $\beta\in Y$。写 $\beta=e(\gamma)$，则 $e(L_0(\gamma))=e(\alpha)$，从而 $\alpha=L_0(\gamma)$。这意味着 $L_0$ 在 $\nu$ 上满射，与其临界点小于 $d\le\nu$ 矛盾。

## 三　最低无界点的闭包和共尾度

写 $h=h_\xi$。有 $h>d$ 且

$$
                    j[h]\subseteq h\quad(j\in\mathcal J_\xi).
                       \tag{2}
$$

前者因全体图固定 $d$。若某个 $j(\beta)\ge h$，$\beta<h$，则 $r\circ j$ 在 $\beta$ 处的像随 $r\in\mathcal J_\xi$ 在 $\theta$ 无界，违反最小性。故 (2) 成立。由后继运算知 $h$ 为极限。

若 $\eta=\operatorname{cf}(h)<h$，则每张移动 $h$ 的图都移动 $\eta$。否则连续性和 (2) 迫使固定 $h$。因此

$$
                    \operatorname{cf}(h)>\xi,\qquad
                    \operatorname{cf}(h)\ne d .
                      \tag{3}
$$

前一式在 $h$ 正则时显然。后一式用到 $h>d$ 且全体图固定 $d$。

若结构额外含有非降函数 $g:\theta\to\theta$，则 $g[h]\subseteq h$。因 $\alpha<h$ 时，$j(g(\alpha))=g(j(\alpha))\le g(h)<\theta$，与 $g(\alpha)\ge h$ 时的无界性不相容。

## 四　走到小共尾度的边界

例如取任意 $K$ 上的闭无界集 $C$ 属于 $W'$，令 $g(\alpha)$ 为 $C$ 在 $\alpha$ 之后的首点。取首个大于 $d$、对 $g$ 封闭且共尾度至少为 $d$ 的 $\theta<K$。这样的点存在，例如在 $C$ 中取严格递增的 $d$ 长列的上确界。将 $g\restriction\theta$ 放入结构，则 (1) 对每个 $\xi<d$ 给出的 $h_\xi$ 均为 $C$ 成员，且

$$
                        \xi<\operatorname{cf}(h_\xi)<d .
$$

上界由 $\theta$ 的最小性得到。下界为 (3)。这些 $h_\xi$ 单调非降，因为随着 $\xi$ 增大允许的图族变小。它们不能终于常值，故上确界共尾度为 $d$，按最小性等于 $\theta$。

此例说明把高度直接降到首次无界点会遇到的具体障碍。新高度的共尾度可以低于 $d$，第二节的共同值域长度不再自动达到临界点所需的界。
