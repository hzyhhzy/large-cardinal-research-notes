# 把单列规则改成两张图，再允许任意有限长度

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[基础程序](vault.py) · [新增检查](seal.py) · [基础证明](vault.zh-CN.md) · [双图公理原笔记](../extensions/80-predicate-window.zh-CN.md)

只改 [Vault](vault.zh-CN.md) 的最后一项。在同一指定列取两张合格图 $k,j$。对成员全在这一列前面的行 $x$，要求只要 $j(x)$ 还在旧区，就有

$$
k(j(x))=j(x).
$$

另加一项局部检查，保证指定列以前的点恰好能给出临界点以下的整个秩段。下文给出条件等价，不断言相应公理相容。

## 1. 理论

对正整数 $l$ 和强不可达高度 $\lambda$，令 $S_l(\lambda)$ 表示如下原则。任取 $A\subseteq V_\lambda$ 及闭无界 $C\subseteq\lambda$，有 $\kappa\in C$ 和 $l$ 张图

$$
j_p:(V_\lambda,\in,A)\longrightarrow(V_\lambda,\in,A)
\qquad(p<l)
$$

均初等，具有同一临界点 $\kappa$，且

$$
p<q<l,\quad X\subseteq V_\kappa
\quad\Longrightarrow\quad j_p(j_q(X))=j_q(X).
\tag{1}
$$

代入 $X=\kappa$ 可知 $j_p(\kappa)<j_q(\kappa)$。$l=2$ 即[第 80 篇](../extensions/80-predicate-window.zh-CN.md)的双图版本。记

$$
T_l=\mathsf{ZF}+\exists\lambda\, S_l(\lambda).
$$

把 $l$ 固定，令 $D_l(n)$ 为 `seal.size(n, l)` 的值。下文证明

$$
\boxed{
D_l(1)=6,\quad D_l(2)=257,\quad
D_l\text{ 处处有定义}\ \Longleftrightarrow\
T_l\text{ 对具体停机断言可靠}.
}
$$

若处处有定义，$D_l$ 最终严格支配 $T_l$ 加全部真 $\Pi^0_1$ 算术句可证全的每个数值程序。

甚至令 $D_*(n)=D_n(n)$，也有同一形式结论。相应理论 $T_*$ 在 ZF 的语言中增加一个常元 $\lambda$，对每个外部标准正整数 $l$ 分别列出 $S_l(\lambda)$。这要求各条公理用同一高度。没有从这里推得一个模型内任意非标准长度的图列，更没有预设可同时选择无穷多张图。

## 2. 关于 club 的两个转换

**一次同时跳得任意高。** 在 $S_l(\lambda)$ 下，固定谓词和闭无界集 $C$ 后，有 $\kappa\in C$ 使最小像 $j_0(\kappa)$ 能任意高。若不然，对每个 $\xi\in C$ 取同一谓词下所有合格图列最小像的最小上界 $F(\xi)<\lambda$。无图及 $C$ 以外填零。由不可数正则性，

$$
B=\{\gamma<\lambda:\gamma\text{ 为极限序数且 }(\forall\xi<\gamma)\ F(\xi)<\gamma\}
$$

为闭无界集。把 $B$ 和原谓词打包，要求临界点落在 $B\cap C$。新图列仍对原谓词合格。其最小像 $j_0(\kappa)$ 在 $B$ 内又大于 $\kappa$，故 $F(\kappa)<j_0(\kappa)$，矛盾。该论证没有给各 $\xi$ 同时选图。

**单图精确对应 totally Reinhardt。** 一个方向是上段。反向，给定谓词 $A$ 和 $C$，把结构 $(V_\lambda,\in,A)$ 的满足关系、$C$ 及函数 $\alpha\mapsto\min(C\setminus(\alpha+1))$ 的图按有限标签打包。对这个谓词采用 [Vault 第 2 节](vault.zh-CN.md) 中的 (1)。所得每张图保持这些关系。公式码与有限赋值的通常编码由初等性保持，因而也有扩张结构的初等性。对 $\alpha<\kappa$，每张图都固定 $\min(C\setminus(\alpha+1))$。这些图的临界点都是同一个 $\kappa$ 且 $\kappa$ 的像可任意高，因此此固定值必小于 $\kappa$。由闭性 $\kappa\in C$。这里使用了**同一临界点可以任意高跳跃**。单张图固定某个值时，该值完全可能高于它的临界点。

## 3. 有限检查

仍用 [Vault 第 1 节](vault.zh-CN.md) 的 $c=u_{i+1}$，$V=Y\cap H$，$U=Z\cap H$ 以及 $Q=P_{i+2}$。先取全部合格的单图 $f:V\to U$。对每张图记

$$
B_f=\{Q(x,x):x\in V,\ f(x)=x\},\qquad E_Z[x]=E[x]\cap Z .
$$

保留满足下式的图。对每个 $y\in V$，

$$
\left(\forall z\in E_Z[y]\quad Q(z,z)\in B_f\quad\land\quad E_Z[z]\subseteq E[y]\right)
\quad\Longrightarrow\quad E_Z[y]\subseteq E[c].
\tag{2}
$$

这就是上面提到的局部检查。它说一个传递行的成员若全都表现为不动点，这些成员就都须在 $c$ 之前。由于 $h$ 是满行，$y\in H$ 时有 $E_Z[y]\subseteq U$。

在保留下来的图中取长度 $l$ 的有序列，允许重复。要求

$$
p<q<l,\qquad x\in V,\qquad
E_Z[x]\subseteq E[c],\qquad f_q(x)\in V
\quad\Longrightarrow\quad
f_p(f_q(x))=f_q(x).
\tag{3}
$$

代码中 $f$ 是以 $V$ 为键集的字典，写 `x in f` 就表示 $x\in V$。这里不必为刚搬入的新点立即提供下一次的像。

## 4. 从公理到有限表

逐轮沿用 [Vault 第 3 节](vault.zh-CN.md) 的抽样。取 $C$ 为低处已有界以后的尾段，用第 2 节选出可使最小像任意高的 $\kappa$，令 $c=V_\kappa$。先看第 $c$ 列的旧颜色所需的有限多个代表秩，再使最小像高于它们。给每张图各加一个高处标记，至迟在 $A_n$ 补齐全部 $V$ 中点的像。所有图都满足单列检查。

在最后从 $Y$ 扩充到 $Z$ 时，给每个 $x\in V$ 和相关的 $c$，若 $x\not\subseteq c$，加入一个 $x\setminus c$ 中的点。若 $x$ 不传递，再加入见证 $t\in z\in x$ 且 $t\notin x$ 的两个点。

若 $x$ 传递又 $x\not\subseteq V_\kappa$，则每张图 $f$ 都至少移动 $x$ 中一点。否则由基础归纳，逐点固定的传递集的所有成员秩都小于 $\kappa$，与选法矛盾。给每张图把这样一个成员 $z$ 加入 $Z$。即使 $z$ 后来才出现而不属于 $V$，始终有 $Q(z,z)\notin B_f$。理由是高处标记在整个真实 $H\times H$ 识别函数图，移动点的对角色不能和任何不动点的对角色相同。这就验证 (2)。而 $E_Z[x]\subseteq E[c]$ 若成立，补过见证后必有真实的 $x\subseteq V_\kappa$，故 (1) 给出 (3)。

## 5. 从有限表回读图列

仍从任意大输入上的证书得到 [Vault 第 4、5 节](vault.zh-CN.md) 的 $W\models\mathsf{ZF}$ 和 $H=V_\lambda$。取任意 $W$ 中的 $A\subseteq H$、闭无界 $C\subseteq\lambda$。定义

$$
G(\xi)=\min(C\setminus(\xi+1)).
$$

取足够晚的固定轮 $i$，使 $P_i$ 能识别 $G$ 的图和 $z=V_{G(\mathrm{rank}(x))+1}$ 的关系，以及基础证明所需的所有谓词，把真值表换成 $(H,\in,A)$ 的真值表。选满足全部条件的图列。对每个固定 $p<l$ 由单列证明，得到模型内保持 $A$ 的初等自图，临界点都等于 $\kappa=\mathrm{rank}(c)$，且 $f_p(\kappa)>G(\kappa)$。

若 $\kappa\notin C$，因为 $\kappa$ 是极限且 $C$ 闭，某个 $\alpha<\kappa$ 满足 $G(\alpha)=G(\kappa)$。图固定 $\alpha$ 并保持 $G$，故固定 $G(\kappa)$。但 $\kappa<G(\kappa)<f_0(\kappa)$，矛盾。因此 $\kappa\in C$。

**从 (2) 得到 $c=V_\kappa$。** 由秩知 $c\subseteq V_\kappa$。考虑模型内的 $y=V_\kappa\in H$，取第一张图 $f$。若 $y\not\subseteq c$，在 $W$ 中有实际反例，在有限分量中最终有 $E_Z[y]\not\subseteq E[c]$。故 (2) 前件失败。

失败的第一种可能是某个 $z\in E_Z[y]$ 满足 $Q(z,z)\notin B_f$。用 $P_{i+3}(z,y)$ 能读出 $z\in E[y]$ 及 $Q(z,z)$。由单列程序的首位检查，取保留该颜色的最早中点，可以把这样的 $z$ 换成 $W$ 内的点。它最终在 $V$，且在 $W$ 中属于 $y=V_\kappa$，所以 $f(z)=z$，矛盾。

第二种可能是 $z\in E_Z[y]$ 且 $t\in E_Z[z]\setminus E[y]$。$P_2(z,y)$ 能检测这种边差的存在，所测中点区包含 $Z$。先用颜色对的首位检查，把同色的 $z$ 带回 $W$，再用 $P_1$ 的中点检查找出对应的 $t$。即使最初记录的 $t$ 已换成 $Z$ 外的点，第二次首位检查也会带回一个 $W$ 中的点。这与 $y$ 传递矛盾。两类错误均不能发生，故 $c=V_\kappa$。

**从 (3) 得到吸收。** 给定任意模型内的 $X\subseteq V_\kappa=c$。它属于 $H$，最终在 $V$。如果 $E_Z[X]\not\subseteq E[c]$，仍用 $P_1$ 的边差首位检查会得到 $W$ 中真实的反例，故最后这个有限包含必成立。已回读的 $f_q(X)$ 也在 $W$ 中，最终在 $V$。于是可以用 (3) 得到 (1)。这对 $W$ 中的每个 $X\subseteq V_\kappa$ 都成立。

以上证明 $W\models T_l$。若取长度 $n$，则对每个固定标准 $l$ 取最先的 $l$ 张图，仍在**同一个** $W$ 和 $\lambda$ 上得到 $S_l(\lambda)$，这正是 $T_*$。算术可靠性及增长结论由基础证明第 7 节照用。

## 6. 两项与强度

单图程序的所有下界继续适用。首项没有图检查。第二项 [257 点的例子](example_vault.py) 中，$V$ 的最大点正是 $c=6$，故 (2) 自动满足。把 6 送到 7 的那张图重复任意多次即可。因为 $7\notin V$，(3) 在 $x=6$ 处没有要求，其余点均不动。有限表允许重复，回读时两张图绝不会相同，因为两个像点都进入了 $W$。

**每增加一张图，得到前一层的传递模型。** 对每个 $l\ge1$，

$$
S_{l+1}(\lambda)\quad\Longrightarrow\quad
V_\lambda\models\mathsf{ZF}+
\text{“无界多个 }\kappa\text{ 满足 }S_l(\kappa)\text{”}.
$$

实际的共同临界点 $\kappa$ 是强不可达高度。若在 $V_\gamma$ 上有到 $\kappa$ 的共尾函数，$\gamma<\kappa$，图将其送到对更大基数共尾的函数，却逐点固定全部输入与值，不可能。临界点还必大于 $\omega$，基数性和正则性同样得到。

令 $j=j_l$ 为最后一张图，$B\subseteq V_\kappa$，$D\subseteq\kappa$ 闭无界。由 (1)，每张较早的图 $j_p$ 都固定 $j(\kappa)$ 和 $j(B)$。所以

$$
j_p\restriction V_{j(\kappa)}:\ (V_{j(\kappa)},\in,j(B))\longrightarrow(V_{j(\kappa)},\in,j(B))
$$

是初等图。共同临界点 $\kappa$ 属于 $j(D)$，因为 $j$ 在 $\kappa$ 以下不动且 $j(D)$ 闭。早先 $l$ 张图两两间的 (1) 在限制后仍成立，因为每个有关的 $X$ 及其像都在限制域内。这些限制图及检验它们的满足关系都是 $V_\lambda$ 内的集合。沿 $j$ 把存在性拉回，便得到 $S_l(\kappa)$ 对任意 $B,D$ 的要求。令最初的 $C$ 避开任意给定初段即可。$l=1$ 与[第 80 篇第 3 节](../extensions/80-predicate-window.zh-CN.md)一致。

因此 $T_{l+1}$ 可以统一证明 $D_l$ 处处有定义。在外层理论里，对集合模型 $V_\lambda$ 内的所有颜色递归用该集合模型的满足关系求值，按 $n$ 归纳构造第 4 节所需的有限样本即可。也可以直接在外层证明内层 $T_l$ 的算术可靠性及构造证明的统一可编写性。前者直接避开了编码证明的步骤。于是只要 $D_{l+1}$ 处处有定义，它就最终严格超过 $D_l$。同理若 $D_*$ 处处有定义，它最终严格超过每个固定 $l$ 的 $D_l$。

这条边界必须保留。若把 (1) 中的 $X\subseteq V_\kappa$ 放宽到 $X\in V_{\kappa+2}$，已经有[可数测试反证](../extensions/80-predicate-window.zh-CN.md)。这里的算法没有作这个放宽。
