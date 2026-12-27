# 84　同一个临界点的两种尺度

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[第 83 篇](83-height-change.zh-CN.md)的外移允许高秩上的图没有统一目标。[第 82 篇](82-weak-projection.zh-CN.md)则留下更弱的截段吻合，不再要求一张图把另一张图的整组像固定住。这里把两种做法放在同一份见证里。见证的低处图只见本层，向外图可见任意高处。

## 84.1　候选 $N_1$

对每个 $P\subseteq V_\lambda$、闭无界 $C\subseteq\lambda$ 及 $\theta\ge\lambda+\omega$ 取一张 [83.1](83-height-change.zh-CN.md) 中的图，即

$$
e:V_\theta\to V_\eta,\quad
\operatorname{crit}(e)=\kappa\in C,\quad
e(\kappa)=\lambda,\quad e(\lambda)>\theta,\quad
e(P\cap V_\kappa)=P.
$$

$\lambda$ 仍要求封闭。增加的条件是无界多个 $i<\lambda$ 分别有初等自图

$$
j_i:(V_\lambda,\in,P)\longrightarrow(V_\lambda,\in,P),\qquad
\operatorname{crit}(j_i)=\kappa,\quad j_i(\kappa)=i,
$$

使得

$$
\forall X\subseteq V_\kappa\qquad j_i(X)=e(X)\cap V_i.
\tag{1}
$$

不要求全图同时选择，不要求 $j_i(j_m(X))=j_m(X)$，也没有给出任何共同测度上的重启权。

$e$ 将第一像钉在 $\lambda$，再把 $\lambda$ 推过输入给出的任意高界。$j_i$ 则把第一像留在 $\lambda$ 内，沿无界多种高度复现 $e$ 的低处信息。从任一份合格的 $e$ 都可以读出同一低处 $\kappa$ 对这两个要求的回答。

## 84.2　逐层的模型与外部结论

下列均为条件推论。

1. $\lambda$ 是外部 extendible，且满足[第 80 篇](80-predicate-window.zh-CN.md)的 $R(\lambda)$。前者用 $N_0(\lambda)$，后者随取一张 $j_i$。
2. 每个实际共同临界点 $\kappa$ 都满足外部 $N_0(\kappa)$。因为内侧的图给出了 83.4 的 (3)，所以 $V_\lambda\models N_0(\kappa)$。由 83.3 可把这一点带到外面。
3. 每个这样的 $\kappa$ 还有 $R(\kappa)$。只需把 $e$ 限制到 $V_{\kappa+\omega}\to V_{\lambda+\omega}$。目标准确看到 $R(\lambda)$，源便准确看到 $R(\kappa)$。所有谓词、自图以及相应满足关系的秩都留在这些层中。
4. 进一步，$\kappa$ 下面有无界多个外部真正的 $N_0$。把 83.4 再用于 $R(\kappa)$，再用 $\kappa$ extendible 和 83.3 即得。

因此

$$
\boxed{
 V_\lambda\models
 \mathrm{ZF}
 +\text{“有无界多个同时是 extendible 和 totally Reinhardt 的基数”。}
}
$$

把这里的 extendible 换成 $N_0$，把 totally Reinhardt 换成 $R$，结论仍成立。这些点在外部 $\lambda$ 中平稳，并在外部也有这两项性质。

还有一个局部结论。给定 $P,C$ 后，有某个 $\kappa\in C$ 和某个 $F:V_{\kappa+1}\to V_{\lambda+1}$，使任意高的外移都可以取同样的低限制 $F$，且保留同一套可实现的内侧目标。用 83.2 的集合大小论证即可。内侧目标可直接定义为所有能按 (1) 实现的 $i$，无须对每个 $i$ 选择见证。

## 84.3　多加吸收会碰到什么问题

作为对照，把内侧条件加强成存在一个无界集 $T$ 及其上一整行 $j_i$，还满足

$$
i<m\text{ 在 }T\text{ 中},\quad X\subseteq V_\kappa
\quad\Longrightarrow\quad j_i(j_m(X))=j_m(X).
\tag{2}
$$

记为 $N_{\rm abs}$。如果有最小的 $N_{\rm abs}$ 高度 $\lambda$，则在它处，**每一份这样的行中 $T\cap\lim T$ 都有界**。

否则取一份有无界多极限目标的行，证明 $V_\lambda\models N_{\rm abs}(\kappa)$。给定 $B\subseteq V_\kappa$，闭无界 $D\subseteq\kappa$ 和 $\kappa+\omega\le\gamma<\lambda$。选 $m\in T\cap\lim T$ 高于 $\gamma$。在 $V_\lambda$ 中响应 $m$ 处的 $j_m(B),j_m(D),j_m(\gamma)$ 如下。

* 外图为 $j_m\restriction V_{j_m(\gamma)}$。如 83.4，它把 $\kappa$ 送到 $m$，并把 $m$ 送到 $j_m(\gamma)$ 以上。
* 内图是各 $j_i\restriction V_m$，$i\in T\cap m$。由 (2) 各图固定 $m$ 和 $j_m(B)$，所以是所要求的自图。截段吻合由 $j_i(j_m(X))=j_m(X)$ 与 $j_m(X)\cap V_\kappa=X$ 推出。更低两图间的 (2) 也逐字保留。

沿 $j_m$ 拉回，便得到任意低处输入的回答。再按 83.3 把内部 $N_{\rm abs}(\kappa)$ 变成外部结论，违反最小性。

这个限制不能写成 $N_{\rm abs}$ 的无条件反证。只有无界性时，$T\cap\lim T$ 可以为空。若原规则要求 $T$ 平稳，则 $T\cap m$ 又未必在 $m$ 平稳，以上论证只给低处的无界版。对本篇的 $N_1$，更早就少了两项信息，既不能断言 $j_i$ 固定 $m$，也不能断言它保持所有的 $j_m(B)$。

这几条差别只是解释一条具体反证为何没有直接完成，不构成相容性证据。
