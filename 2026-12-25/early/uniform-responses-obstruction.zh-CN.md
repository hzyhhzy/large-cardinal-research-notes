# 统一回应基数的反证检验

> [早期草稿](README.md) · 关于 ZF 中普通 Berkeley 的结论，以[后来的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)为准。

沿用[统一回应基数原定义](uniform-responses.zh-CN.md)的 ZF 背景。设 $M=V_h$。每个 $P\subseteq M$ 都有指定的一行初等嵌入 $k_i^P:(M,\in,P)\to(M,\in,P)$，共同临界点 $d_P$，满足 $k_i^P\circ k_t^P=k_t^P$（$i<t$）。记 $b_i^P=k_i^P(d_P)$ 和 $S_P=\{i<h:b_i^P=i\}$。原第二条要求每张长度 $h$ 的输入清单都有正的对角交点。

下文推导出一个正规测度、它的任意给定小批量测试的同时近似、精确的两步分解，以及最小临界点处的下降障碍。尚未证明原原则矛盾或相对一致。

## 1　两两相交已经足够

只暂时保留原第一条，另假设任意 $P,Q$ 的 $S_P,S_Q$ 相交。令

$$
U=\{X\subseteq h:\exists P\subseteq M\ (S_P\subseteq X)\}.
$$

把任意 $X\subseteq h$ 自身当作输入。对 $t\in S_X$，$k_t^X$ 将 $d_X$ 送到 $t$，又保持 $X$，因此

$$
t\in X\quad\Longleftrightarrow\quad d_X\in X.
$$

所以 $S_X$ 整体落在 $X$ 或其补集一侧。两两相交保证不可能两侧都包含某个回应的终点集。特别地

$$
X\in U\quad\Longleftrightarrow\quad d_X\in X
\quad\Longleftrightarrow\quad S_X\subseteq X .
$$

若 $Q$ 编码一族 $X_\xi\in U$（$\xi<h$），记 $e=d_Q$。当 $\xi<e$ 时，每个 $k_t^Q$ 都保持 $X_\xi$。取 $t\in S_Q\cap S_{X_\xi}$，则 $t\in X_\xi$，故 $e\in X_\xi$。因而 $e\in\triangle_\xi X_\xi$，且该对角交由 $Q$ 定义，所以 $S_Q\subseteq\triangle_\xi X_\xi$。同样，对长度 $\beta<h$ 的序列把 $\beta$ 一并编码，便有 $e>\beta$，得到普通交的封闭性。编码任一指定序数可见 $U$ 包含所有尾段。

因此 $U$ 是 $h$ 上非主、$h$ 完备的正规超滤。它是唯一包含所有 $S_P$ 的超滤。对 $X_\xi=S_{P_\xi}$ 应用上式即得原第二条。反向由把两个输入放在第零和第一位置即可，因为正交点是不可数正则基数。

这里补足了原文第 4 节中关于选择的问题。对任意 $X\in U$，$X$ 自身就是一个规范的输入，不必同时选择任何见证。

## 2　不可能由一列局部判断恢复 $U$

给定序列 $w$，其中 $w_\alpha\subseteq\mathcal P(\alpha)$，不要求它们都是超滤。定义

$$
L_w(X)=\{\alpha<h:X\cap\alpha\in w_\alpha\},\qquad
\Sigma_U w=\{X\subseteq h:L_w(X)\in U\}.
$$

若 $U$ 几乎处处的 $w_\alpha$ 都是 $\alpha$ 上的正规测度，则 $\Sigma_U w$ 也是 $h$ 上的正规测度。布尔运算在测度一集上逐点核对。对 $h$ 个成员 $X_\xi$，先对 $L_w(X_\xi)$ 用 $U$ 的对角交，再在每个相应的 $\alpha$ 内对 $\xi<\alpha$ 的 $X_\xi\cap\alpha$ 用 $w_\alpha$ 的对角交。尾段同理。

**对角引理。** 对每个 $w$ 都有 $U\ne\Sigma_U w$。

按序数递归定义 $D_w\subseteq h$，

$$
\alpha\in D_w\quad\Longleftrightarrow\quad D_w\cap\alpha\notin w_\alpha.
$$

于是 $L_w(D_w)=h\setminus D_w$，故两个判断在 $D_w$ 上恰好相反。这个论证也排除任何有限循环。若 $U_i=\Sigma_{U_{i+1}}w^i$ 并首尾相接，复合各个 $L_{w^i}$ 后，输出在 $\alpha$ 的值仍然只取决于输入与 $\alpha$ 的交。对复合映射作同样的反向递归即可。

## 3　每行产生一个不同于 $U$ 的测度

取一行保持 $P$ 的吸收嵌入 $k_i$，要求其终点集 $S$ 属于 $U$。这行可为指定回应，也可为其他见证。省略上标，记临界点为 $d$。

每个 $k_t$ 在 $d$ 导出**同一个**正规测度

$$
W=\{Z\subseteq d:d\in k_t(Z)\}.
$$

确实，若 $s<t$，取 $q>t$，在共同固定的 $V_{b_q}$ 上用

$$
H_{st}=k_s(k_t\restriction V_{b_q}).
$$

它的临界点是 $b_s$，且 $H_{st}(k_s(Z))=k_t(Z)$，因 $k_s\circ k_t=k_t$。故两集在 $b_s$ 以下相同，特别在 $d$ 处相同。正规性、完备性由临界点的通常推导得到。更具体地，$H_{st}(b_s)=b_t$，且对 $Y\subseteq b_s$，

$$
Y\in k_s(W)\quad\Longleftrightarrow\quad b_s\in H_{st}(Y).
$$

这是把用 $k_t\restriction V_{b_q}$ 和 $d$ 定义 $W$ 的集合等式沿 $k_s$ 搬运。

令 $w_\alpha=k_\alpha(W)$（$\alpha\in S$），其余处填空。于是

$$
U'=\Sigma_U w
$$

是正规测度，且 $U'\ne U$。

**同时近似。** 若 $P$ 编码任意序列 $(X_x:x\in V_h)$，其中 $X_x\subseteq h$，则 $U'$ 和 $U$ 在所有 $X_x$ 上答案相同。

先考虑固定 $x$。取 $\alpha\in S$，$\alpha>\operatorname{rank}(x)$。对 $Z=X_x\cap\alpha$，$Z\in w_\alpha$ 等价于 $Z$ 经 $H_{\alpha t}$ 搬运后含有 $\alpha$，其中 $t>\alpha$，$q>t$ 可任取。这是对 $W$ 的定义用 $k_\alpha$ 搬运的结果，使用 $k_t\restriction V_{b_q}$ 即足以计算 $W$。

过渡图保持 $P\restriction V_{b_q}$，因为两张原图均保持 $P$ 并固定 $b_q$，可在集合结构上搬运带谓词的初等性。$H_{\alpha t}$ 固定 $x$，把 $\alpha$ 送到 $b_t$，故

$$
X_x\cap\alpha\in w_\alpha
\quad\Longleftrightarrow\quad
\alpha\in X_x\cap b_t
\quad\Longleftrightarrow\quad
\alpha\in X_x .
$$

等式在 $S$ 的尾部成立，取 $U$ 判断即可。注意 $x$ 不必在 $V_d$ 中，用的是过渡图的临界点 $\alpha$。

综上，对任何 $V_h$ 编号的测试族，能统一产生一个在整族上与 $U$ 相同的不同正规测度。若能用 $V_h$ 枚举本构造的全部局部判断序列 $w$，便可把相应的 $D_w$ 全列为测试，产生矛盾。因此不存在这样的枚举。所有序列都是 $V_h$ 的子集编码，并不代表它们能由 $V_h$ 的元素枚举。

## 4　分两步仍能准确恢复已给出的测度

设 $z$ 是另一列局部判断，$z_\beta\subseteq\mathcal P(\beta)$。若 $P$ 编码 $z$，则

$$
\boxed{\Sigma_U z=\Sigma_{U'} z.}
$$

事实上，取 $\alpha\in S$，任意 $Z\subseteq\alpha$。因 $H_{\alpha t}$ 保持 $z$ 的编码，$\operatorname{crit}(H_{\alpha t})=\alpha$ 且 $H_{\alpha t}(Z)\cap\alpha=Z$，所以

$$
\{\beta<\alpha:Z\cap\beta\in z_\beta\}\in w_\alpha
\quad\Longleftrightarrow\quad Z\in z_\alpha .
$$

代入 $Z=X\cap\alpha$ 并取 $U$ 判断即得等式。若有 $V_h$ 编号的整族 $z^x$，仍对每个 $x$ 取 $\alpha>\operatorname{rank}(x)$ 即可同时得到结论。

因此任何一批给定的 $\Sigma_U z^x$ 都能经同一个 $U'$ 再分解一次。对给定的任意 $x$，$U'$ 不会等于 $\Sigma_U z^x$，否则成为 $U'=\Sigma_{U'}z^x$，违反对角引理。这个操作会在旧测度与 $U$ 之间插入一个新的测度，并未给出从同一个起点不断向下的递归。

## 5　最小临界点处的下降障碍

固定 $P$，在所有保持 $P$、满足吸收且 $S\in U$ 的行中，取共同临界点 $d$ 最小的一行。所有这些对象在外部都是集合。以此行作第 3 节的构造。

**定理。** 不存在一行保持同一 $P$ 的吸收嵌入，其终点集 $T$ 属于 $U'$。

假设有这样的行。取 $\alpha\in S$，使 $T\cap\alpha\in w_\alpha$，并要求 $\alpha$ 超过该行临界点且对其跳跃函数封闭。这样的选择可行，因为封闭点构成闭无界集，正规测度 $U$ 包含所有闭无界集。此行限制到 $V_\alpha$ 后是一行保持 $P\restriction V_\alpha$ 的局部嵌入。具体地，每一张图固定它之后的所有跳跃高度，在 $\alpha$ 以下有共尾多个这样的高度。带 $P$ 的这些秩段构成初等链，见下段的核对。故可逐段限制后取并。局部终点集正是 $T\cap\alpha$。

对任意一行，若临界点为 $r$，各跳跃高度为 $a_i$，则带相同谓词限制的 $V_r\prec V_{a_i}$，因为对应嵌入在 $V_r$ 上逐点恒等。对 $s<t$，用第 $s$ 张图搬运 $V_r\prec V_{a_t}$ 得 $V_{a_s}\prec V_{a_t}$。这些关系都涉及集合结构的满足关系。其并是整个原结构。

沿 $k_\alpha$ 拉回“存在局部回应行，且终点集属于指定测度”的集合判断。$k_\alpha(d)=\alpha$，$k_\alpha(W)=w_\alpha$。于是在 $V_d$ 上有一行 $B$，它保持 $P\restriction V_d$，临界点 $r<d$，终点集 $E\in W$。

令 $B_t=k_t(B)$。对任意 $s<t$，$H_{st}$ 把 $B_s$ 送到 $B_t$，且逐点固定 $V_{b_s}$。故局部行代码在旧域上相容，取并得到整个 $V_h$ 上保持 $P$ 的吸收行，临界点仍为 $r$。每阶段的自嵌入在带 $P$ 的初等链上相容，故取并保持初等性。

最后，$E\in W$ 给出每个 $t$ 都有 $d\in k_t(E)$。对 $s<t$ 用 $k_s$，由吸收得到 $b_s\in k_t(E)$。所以取并后的终点集包含每个 $b_s$，特别包含 $S$，因此属于 $U$。这与 $d$ 的最小性矛盾。

若 $P$ 为空，则这个 $U'$ 连一行纯集合语言的吸收嵌入都不能以测度一的终点集支持。故“每次取较低测度再原样迭代”在最小临界点处明确失败。这没有排除高度 $h$ 上另一个测度仍能支持统一回应。

## 6　结论的限度

若能把 $U$ 本身写成任何 $\Sigma_U w$，第 2 节立即反证原原则。但第 3 节只给出对任意一批预先给定的测试分别找到 $w$，不是对全部测试找到同一个 $w$。第 4 节说明扩大测试族后可以得到更靠近 $U$ 的新分解。第 5 节说明直接降到一个特定的较低测度会丢失原能力。以上结果都未证明存在更小的统一回应基数，也未建立一致性上界。
