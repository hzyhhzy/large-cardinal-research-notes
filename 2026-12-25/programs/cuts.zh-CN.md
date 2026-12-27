# 图的可固定范围及第一次跃升

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[有向图和宇宙的定义](worlds.zh-CN.md)。这里先把规则压成一个二元关系，再用同一个关系做下一步。正向推论均为 ZF 中的数学推导，无相容性断言。

## 1　只问一个固定问题

对宇宙 $U$ 和 $X\in U$，定义

$$
X\longrightarrow U\quad\Longleftrightarrow\quad
\text{每张以 }U\text{ 为顶点集的有向图都有逐点固定 }X
\text{ 的非恒等保边单射。}
$$

写 $W(U)$ 表示 $U$ 是宇宙，且有可固定也有不可固定的集合，即

$$
\varnothing\longrightarrow U,\qquad
\exists Y\in U\ (Y\not\longrightarrow U).
$$

那么[上一篇](worlds.zh-CN.md)的公理恰好等价于

$$
\boxed{\mathsf G:\quad \forall X\ \exists U\ (W(U)\land X\longrightarrow U).}
$$

这个式子中没有初等图、序数、指定移动集，也没有提到模型的满足关系。

### 没有多余顶点的编码

上一篇编码中留下的孤立顶点需要消除，否则保边单射可能只动这些点。令 $Z$ 包含所有主点、位置点、元组点和标记点，除此以外别无他物。沿用原标记法，把 $X$ 的每个成员本身用作主点。这样 $Z\subseteq U$，从 $U$ 到 $Z$ 的主点单射 $c$ 固定每个 $X$ 中的点。两边的单射用 Cantor–Bernstein 合成双射，仍然逐点固定 $X$。例如令 $P=\bigcup_{n<\omega}c^n[U\setminus Z]$，就可以在 $P$ 上用 $c$，其余各点用恒等，得到 $U\to Z$ 的双射。

在 $Z$ 上的保边单射一旦逐点固定主点，就必固定每个位置点，继而固定所有元组点和所有标记点，因为位置、符号与参数元组唯一确定该点。故非恒等性确实发生在主点上。于是

$$
X\longrightarrow U
\iff
\forall A\subseteq U\ \exists j:(U,\in,A)\to(U,\in,A)
\quad j\text{ 初等且非恒等},\quad j\restriction X=\mathrm{id}.
$$

### 障碍出现的唯一高度

设 $U=V_\lambda$ 满足 $W(U)$。定义

$$
c(U)=\min\{\alpha<\lambda:V_\alpha\not\longrightarrow U\}.
$$

由不可固定的某个 $Y\in U$ 可知集合非空，由空集可固定，$c(U)>0$。写 $\delta=c(U)$。任取一张见证 $V_\delta\not\longrightarrow U$ 的有向图 $E$。对 $\xi<\delta$ 和 $A\subseteq U$，利用 $V_\xi\longrightarrow U$，取一张非恒等初等自图，逐点固定 $V_\xi$，同时保持 $E,A$ 并固定常元 $\xi$。其临界点必高于 $\xi$，也必低于 $\delta$，因为不能逐点固定 $V_\delta$。这就得到上一篇的 $B^*(\delta,\lambda)$。

反之，若有 $B^*(\delta,\lambda)$ 则对 $\xi<\delta$ 总有 $V_\xi\longrightarrow U$。取满足关系表编码进图，任何非恒等保边单射都给出 $U$ 的非平凡初等自图，且原图若逐点固定 $V_\delta$，这张自图也逐点固定 $V_\delta$。这会给出一个 $h\in[\delta,\lambda)$ 的高处临界点，违反上一篇的禁止区间。因此 $W(U)$ 且 $c(U)=\delta$。这也证明本节所说的等价。

**对两个这样的宇宙 $V_\mu\in V_\lambda$，有精确的比较**

$$
V_\mu\longrightarrow V_\lambda
\quad\Longleftrightarrow\quad
\mu<c(V_\lambda)
\quad\Longleftrightarrow\quad
c(V_\mu)<c(V_\lambda).
$$

第一步来自定义与向下闭包。因 $c(V_\lambda)$ 是共尾高临界点的上确界，$c(V_\mu)\le c(V_\lambda)$。若 $\mu>c(V_\lambda)$，将任意给定的 $V_\mu$ 上的谓词在 $V_\lambda$ 作为参数固定，再限制自图，得到 $B^*(c(V_\lambda),\mu)$，故两者的障碍高度相同。若 $\mu=c(V_\lambda)$，同样限制可固定 $\mu$ 以下任意秩段，违背 $W(V_\mu)$。其余情况即为严格不等式。

## 2　把要移动的东西本身换成宇宙

以下仍然只用有向图和上述二元关系。宇宙按包含排序。一个子族共尾是指任意给定成员之上都能找到子族中的成员。

定义 $J(U,\mathcal S)$ 表示

1. $U$ 是宇宙，$\mathcal S\in U$ 是非空无最大元的宇宙族，每个成员 $B$ 满足 $W(B)$。
2. 对每张以 $U$ 为顶点集的有向图，每个 $B\in\mathcal S$，每个共尾子族 $\mathcal T\subseteq\mathcal S$，都有一个保边单射逐点固定 $B$，且移动某个属于 $\mathcal T$ 的顶点。

注意被移动的顶点就是一个宇宙本身。图可以任意给出，$\mathcal S$ 在看图前已经选定。

**定理。** 若有一次 $J(U,\mathcal S)$，那么

$$
D=\bigcup\mathcal S
$$

为宇宙，$W(U)$ 且 $c(U)$ 是 $D$ 的高度。并且

$$
(D,\mathcal P(D))\models\mathrm{ZF}_2+\mathsf G.
$$

**证明。** 写 $U=V_\lambda$、$D=V_\delta$。由于 $\mathcal S\in U$，有 $\delta<\lambda$。将图中要求逐点固定的 $B$ 及所有有可能被移动的顶点 $\mathcal T$ 一同作为主点保留。第 1 节的编码仍然成立，只需用包含 $B\cup\mathcal T$ 的内部集合重新打标签。于是对任意谓词，可取相应的初等图 $j$。

对任意 $\xi<\delta$，先取 $B\in\mathcal S$ 高于 $\xi$，再令 $\mathcal T=\mathcal S$。所得初等图的临界点 $h$ 严格高于 $\xi$，又低于 $\delta$，因为被移动的顶点 $V_\nu\in\mathcal T$ 的高度 $\nu$ 也被移动，故 $h\le\nu<\delta$。这就是 $B^*(\delta,\lambda)$。

若 $\delta$ 奇异，$\mathcal S$ 有长度 $\operatorname{cf}(\delta)<\delta$ 的共尾序列，因高度均为序数，可在每个位置取足够高的最小成员。这条序列属于 $U$。把它作为常元固定，令 $B$ 的高度超过序列长度，$\mathcal T$ 取该序列的值域。则所得图不得不固定这条序列的每一项，矛盾。

$\delta$ 正则，又是高处初等图的临界点的极限。说明 $D$ 的像集闭包。假如 $I\in D$ 和 $f:I\to D$ 使值域无界秩，则其秩的值域在 $\delta$ 共尾，故序型为 $\delta$。把每一项秩送到它在此良序下的位置，给出从 $I$ 到 $\delta$ 的满射。选一个 $\operatorname{rank}(I)+2<h<\delta$ 的上述临界点，将满射限制到值低于 $h$ 的部分，违反[可数检测第 3 引理](../proof-drafts/Proof.md)。故 $D$ 确为宇宙。

最后对任意 $\xi<\delta$，照前面的办法取得一张初等图，临界点 $h>\xi$，它移动一个 $V_\nu\in\mathcal S$。因为 $h\le\nu$，上一篇的禁止区间强制

$$
\xi<h<c(V_\nu)<\nu<\delta.
$$

对给定 $X\in D$ 先取 $\xi>\operatorname{rank}(X)$，便有 $X\longrightarrow V_\nu$。这类图性质在 $D$ 内完全绝对。图、所有保边单射以及任意子集都已在 $D$ 内。证毕。

## 3　反向检查

若 $B^*(\delta,\lambda)$，$\delta$ 正则，而且 $V_\delta$ 中满足 $\mathsf G$，则也有 $J(V_\lambda,\mathcal S)$。

取 $\mathcal S$ 为 $V_\delta$ 内所有 $W$ 宇宙，由 $\mathsf G$ 它们的高度共尾。对任意共尾子族 $\mathcal T$，其高度序列的序型恰为 $\delta$。把这条递增枚举和输入图一起固定，取临界点 $h$ 高于所要求的 $B$ 的高度而小于 $\delta$。枚举的第 $h$ 项必被移到不同的一项，故满足第 2 节的规则。

这个等价也说明要求移动某个共尾子族中的成员没有偷偷要求一张图同时移动所有成员。仅靠“$\mathcal S$ 无界”不够，证明正则性时必须允许任取共尾子族。
