# 83　把临界点的第一像钉在本层，第二像送到任意高处

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇研究另一条规则。它不要求在某个固定正规测度的大集内反复回应，也不把临界点限制在远低于整个可挑战区域的同一个小界内。全篇在 ZF 中给条件推导。

## 83.1　外移条件

称 $\lambda$ 封闭，若它是不可数正则基数，且任一 $\gamma<\lambda$ 和任一从 $V_\gamma$ 的子集出发、取值于 $\lambda$ 的函数，其值域都有界。

令 $N_0(\lambda)$ 表示 $\lambda$ 封闭，并满足以下条件。每给

$$
P\subseteq V_\lambda,\qquad C\subseteq\lambda\text{ 闭无界},\qquad \theta\ge\lambda+\omega,
$$

都有初等嵌入

$$
e:V_\theta\longrightarrow V_\eta,\qquad
\operatorname{crit}(e)=\kappa\in C,\qquad
e(\kappa)=\lambda,\quad e(\lambda)>\theta,\quad
e(P\cap V_\kappa)=P .
\tag{1}
$$

$\eta$ 可变。要求每个输入有一个见证，不给出跨输入的整张选择表。最后一式是精确相等，不只要求 $\kappa$ 下的截段正确。

## 83.2　外移条件自身蕴涵真正的 extendible

这里说 $\lambda$ 是 extendible，指每个 $\gamma>\lambda$ 都有初等嵌入 $f:V_\gamma\to V_\beta$，临界点为 $\lambda$，且 $f(\lambda)>\gamma$。

固定 $P,C$，由替换，有一个 $\kappa$ 使 (1) 在任意高的源高度出现。否则给每个 $\kappa<\lambda$ 取第一个再无更高见证的界，总上界与 (1) 冲突。这个论证还允许把 $e\restriction V_{\kappa+1}$ 一并钉住，因为其值全在 $V_{\lambda+1}$，可能的限制落在一个集合里。

先取一张这样的 $d:V_\alpha\to V_\zeta$，再取同临界点的 $e:V_\theta\to V_\eta$，使 $\theta$ 远大于 $\alpha,\zeta,\gamma$。则

$$
e(d):V_{e(\alpha)}\longrightarrow V_{e(\zeta)},\qquad
\operatorname{crit}(e(d))=e(\kappa)=\lambda,
\qquad e(d)(\lambda)=e(\lambda)>\theta.
$$

这是因为 $d(\kappa)=\lambda$ 且整个 $d$ 都在 $e$ 的源中。又 $e(\alpha)\ge e(\lambda)>\gamma$。把这张图限制到 $V_\gamma$ 即得。

## 83.3　一个实用的内外转换

若 $\lambda$ 是封闭且 extendible，$\alpha<\lambda$，则

$$
V_\lambda\models N_0(\alpha)\quad\Longleftrightarrow\quad N_0(\alpha).
\tag{2}
$$

证明由左到右时，取任意输入 $P,C,\theta$。用一张临界点为 $\lambda$ 的图 $f$ 使 $f(\lambda)>\theta+\omega$，源高于 $\lambda+\omega$。由初等性

$$
V_{f(\lambda)}\models N_0(\alpha).
$$

这些输入都在 $V_{f(\lambda)}$ 中，所以其中给出了一张真正的秩段间初等嵌入，外部仍成立。

反过来，若 $N_0(\alpha)$ 在外部成立，任取 $V_\lambda$ 中一份输入。先在外面取见证，再取 $f$ 使 $f(\lambda)$ 高到容下这一整份见证和真值核验。沿 $f$ 把该输入的存在性从 $V_{f(\lambda)}$ 拉回 $V_\lambda$。输入的每一项均不动。$\alpha$ 的封闭性同样绝对。

这段证明只利用具体的集合见证和有界秩段的绝对性，没有声称整个 $V_\lambda$ 对任意复杂度都正确。同一论证适用于下篇对 (1) 加局部自图的版本。

## 83.4　反过来，从一个超 Reinhardt 得到一个内部的外移点

令 $\lambda$ 封闭。假设对某个 $\kappa<\lambda$ 有

$$
\forall\gamma<\lambda\quad
\exists j:V_\lambda\to V_\lambda\text{ 初等},\qquad
\operatorname{crit}(j)=\kappa,\quad j(\kappa)>\gamma.
\tag{3}
$$

则 $V_\lambda\models N_0(\kappa)$。

给定 $B\subseteq V_\kappa$、闭无界 $D\subseteq\kappa$ 和 $\kappa+\omega\le\theta<\lambda$。取 (3) 中的 $j$ 使 $m=j(\kappa)>\theta$。在 $V_\lambda$ 中，要响应 $m$ 处的 $j(B),j(D),j(\theta)$，直接用

$$
r=j\restriction V_{j(\theta)} .
$$

其临界点是 $\kappa\in j(D)$，第一像为 $m$，且

$$
r(m)=j(m)>j(\theta),\qquad
r(j(B)\cap V_\kappa)=r(B)=j(B).
$$

这个限制是 $V_\lambda$ 的集合。把存在性沿 $j$ 拉回即可。封闭性由临界点的通常秩归纳给出。

因而[第 80 篇](80-predicate-window.zh-CN.md)的 $R(\lambda)$ 已经给出

$$
V_\lambda\models\mathrm{ZF}
+\text{“有无界多个 }N_0\text{ 基数”。}
$$

各点在 $\lambda$ 中甚至平稳。若 $\lambda$ 又 extendible，(2) 还把这些点全部升级为外部真正的 $N_0$。所以单独的 $N_0$ 是方便的比较标尺，本身不能冒充已经超过 $R$ 的新进展。
