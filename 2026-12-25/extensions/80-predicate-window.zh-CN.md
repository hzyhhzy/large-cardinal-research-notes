# 80　把吸收停在谓词这一层

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[第 79 篇](79-a-fork.zh-CN.md)击中的是一条有固定上界的临界点要求。这里改用一个封闭高度内部的图，允许临界点靠近整个高度。还把两图相乘后的等式限制在精确的一层之内。下文只给出公理的条件推论，未证明这条新公理一致。

## 80.1　一个现有的强度标尺

假定 $\Lambda$ 是不可数正则基数，且 $\gamma<\Lambda$ 时从 $V_\gamma$ 的子集到 $\Lambda$ 的函数都有界，简称封闭。于是 $V_\Lambda\models\mathrm{ZF}$，且把 $V_\Lambda$ 的任意子集作为类参数，替换仍成立。

对 $A\subseteq V_\Lambda$，称一张图保持 $A$，指它是 $(V_\Lambda,\in,A)$ 的初等自图。于是对 $\xi<\Lambda$，

$$
j(A\cap V_\xi)=A\cap V_{j(\xi)}.
$$

所以它也满足文献中按有界截段取并的类保持条件。

$R(\Lambda)$ 表示每给一个 $A\subseteq V_\Lambda$ 及一个闭无界集 $C\subseteq\Lambda$，都有保持 $A$ 的自图，临界点属于 $C$。

这已经足以让 $\Lambda$ 成为文献意义的 totally Reinhardt 基数。术语与 $A$-super Reinhardt 的定义参见 [R. Cutolo，Definition 2.1.8 附近](https://www.fedoa.unina.it/11570/1/cutolo_raffaella_29.pdf#page=14) 和 [J. Bagaria，*Large Cardinals beyond Choice*，第 10 页](https://events.math.unipd.it/aila2017/sites/default/files/BAGARIA.pdf#page=10)。

准确地，对每个 $A$，平稳多个 $\kappa<\Lambda$ 满足

$$
\forall\alpha<\Lambda\quad\exists j:\ (V_\Lambda,\in,A)\to(V_\Lambda,\in,A)
\quad\operatorname{crit}(j)=\kappa,\quad j(\kappa)>\alpha.
\tag{1}
$$

若有闭无界集 $E$ 全不满足，令 $F(\kappa)$ 为在 $E$ 中相应位置所有可能像的一个统一上界，无图或在 $E$ 以外处填零。取 $F$ 的极限封闭点集 $D$，它在 $\Lambda$ 闭无界。把 $D$ 和 $A$ 编入同一谓词，令临界点 $\kappa$ 落在 $D\cap E$。于是 $j(\kappa)\in D$ 且 $j(\kappa)>\kappa$，故 $j(\kappa)>F(\kappa)$，矛盾。取上界时不需给各个临界点选图。

## 80.2　两个图只在最低一个谓词高度相互约束

令 $S_2(\Lambda)$ 表示，对每个 $A\subseteq V_\Lambda$ 和闭无界 $C\subseteq\Lambda$，有保持 $A$ 的两张图 $k,j$，满足

$$
\operatorname{crit}(k)=\operatorname{crit}(j)=\kappa\in C,\qquad
\forall X\subseteq V_\kappa\quad k(j(X))=j(X).
\tag{2}
$$

两个图都作用在同一整个 $V_\Lambda$。最后一式只关心低处的谓词被 $j$ 搬上来以后会怎样。取 $X=\kappa$ 知 $k(j(\kappa))=j(\kappa)$，故

$$
\kappa<k(\kappa)<j(\kappa)<\Lambda.
$$

这是严格截短的吸收要求。特别地，$j$ 不会因此把自己作为集合参数交给 $k$ 固定。两图的临界点在挑战以后产生，没有另给一个小于 $\Lambda$ 的统一上界。

## 80.3　每个实际的共同临界点都承接整层 $R$

对 (2) 中的 $\kappa$，有 $R(\kappa)$。

首先 $\kappa$ 是封闭高度。$j$ 逐点固定 $V_\kappa$，由秩归纳即可。若某个低秩域到 $\kappa$ 有共尾函数，沿 $j$ 搬运后其值域完全不变，不能在 $j(\kappa)$ 共尾。此论证也给出正则性和基数性。有限序数与 $\omega$ 均被固定。

任取 $B\subseteq V_\kappa$ 和闭无界 $E\subseteq\kappa$。由 $j$ 在 $\kappa$ 以下逐点不动，$\kappa\in j(E)$。由 (2)，$k$ 固定 $j(B)$ 和 $j(\kappa)$，故

$$
k\restriction V_{j(\kappa)}
$$

是保持 $j(B)$ 的自图，临界点 $\kappa$ 在 $j(E)$ 中。该限制与相应的真值检验都在 $V_\Lambda$ 内。沿 $j$ 把这一存在性拉回，恰得到 $R(\kappa)$ 对 $B,E$ 的要求。

所以 $S_2(\Lambda)$ 给出

$$
V_\Lambda\models
\mathrm{ZF}+\text{“有无界多个 totally Reinhardt 基数”。}
$$

这些位置在外部 $\Lambda$ 中平稳。还可把 80.1 的闭无界论证用于两图中较小的像 $k(\kappa)$，让同一批低处高度兼任高处指定 $A$ 的 $A$-super Reinhardt 基数，两个像同时越过任何给定的高界。

## 80.4　范围再加一阶一定失败

若把 (2) 换成固定所有 $X\in V_{\kappa+2}$ 的 $j(X)$，则立即矛盾。用 [主线第 63 篇](../main/63-countable-test.zh-CN.md) 对 $j\restriction V_{\kappa+1}$ 构造测试列 $(D_n:n<\omega)$。每个 $D_n$ 都是 $\kappa$ 上的超滤，所以 $D_n\in V_{\kappa+2}$。于是 $k$ 固定每个 $j(D_n)$，也固定整列 $j((D_n:n<\omega))$。

限制 $k$ 到 $V_{j(\kappa)+\omega}$，沿 $j$ 对存在性拉回，就得到一张临界点低于 $\kappa$ 的 $V_{\kappa+\omega}$ 自图，同时固定 $\kappa$ 和整列 $D_n$。由第 63 篇的对角取色和可数测试，这是不可能的。

原式中只要求固定 $j(X)$ 当 $X\subseteq V_\kappa$。每个 $D_n$ 的成员都在该范围内，但 $D_n$ 本身通常不在。不能从成分在像中各自被固定，推出超滤整体的像被固定。即使只要求 (2)，尚须独立检查是否存在绕过这个秩差的反证。
