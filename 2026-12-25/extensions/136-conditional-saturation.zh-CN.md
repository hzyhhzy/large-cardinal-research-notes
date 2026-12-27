# 136　为什么分层乘积的上确界可能一律相同

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

使用[第 134 篇](134-stratified-constructible-products.zh-CN.md)和[第 135 篇](135-synchronized-constructible-products.zh-CN.md)的记号。仍取 $X=\mathcal P(\delta)$，假定 $T_{\rm ord}$ 和 $\Theta(X)$。设 $a$ 是极限序数，每个 $\theta_i$ 都是无限初始序数，严格大于 $\Theta(X)$、$i$ 和 $\sup_{j<i}\theta_j$。令 $S=\sup_{i<a}\theta_i$，这是初始序数。取 $a$ 上含所有尾段的超滤 $D$，假定全乘积对它的比较是良序。

**定理。** 总有

$$
\sup_B R_B(D)\ge S^+ .
$$

若所有适用参数 $B$ 都满足

$$
(S^+)^{N_a(B)}<S^+,
\tag{1}
$$

则对所有这些 $D$ 同时有

$$
\forall B\quad R_B(D)<S^+,\qquad
\sup_B R_B(D)=S^+ .
$$

这里 $S^+$ 是 $S$ 的 Hartogs 数。这是关于 (1) 的条件结论，本篇没有证明 (1) 与别的假设相容。

## 一　一份参数实现一个给定长度

给定 $0<\beta<S^+$，选择 $S$ 的某个子集 $Y$ 上的良序 $W$，序型为 $\beta$。在第 $i$ 层 $B_i$ 中编码 $Y\cap\theta_i$ 及 $W$ 在该段上的限制。对 $x\in Y$ 令 $\nu_i=\sup_{j<i}\theta_j$，并取

$$
f_x(i)=\operatorname{otp}_W\{y\in Y\cap\nu_i:y<_W x\}.
$$

因为 $\nu_i<\theta_i$，序型严格小于 $\theta_i$。对任意 $j\le a$，若 $x$ 尚未进入已编码的部分，上述计算不能直接读取 $x$ 的前驱。为消除这一问题，最终定义为

$$
g_x(i)=
\begin{cases}
 f_x(i)&x<\nu_i,\\
 0&x\ge\nu_i .
\end{cases}
$$

现在 $g_x\restriction j$ 可由 $B\restriction j$、宽度表和序数 $x$ 在 $N_j(B\restriction j)$ 中算出。故 $g_x\in P_a(B)$。若 $x<_W y$，在足够晚的每项，$x,y$ 都已进入 $\nu_i$，于是 $g_x(i)<g_y(i)$。这些函数在 $D$ 下给出长度为 $\beta$ 的链。因而上确界至少为 $S^+$。


## 二　尚未达到外面后继基数的模型

固定 $B$，写 $N=N_a(B)$ 及 $J=(S^+)^N$。初始底集

$$
C=\operatorname{tc}(\{X,a,\theta\restriction a,B\})
$$

的覆盖在 $N$ 中就可取为 $S\times X$。事实上序数叶子不超过 $S$，底集除 $X$ 一侧外只由有序对、序数子集及按 $a$ 编号的数据构成，且 $a\le S$。在 $N$ 中 $S$ 仍为初始序数，$\Theta^N(X)\le\Theta(X)<S$，因为 $X$ 及其成员都在 $N$ 内。

对任意 $f\in Q_a(B)$，在 $N$ 中对 $f\subseteq a\times S$ 使用[第 103 篇第二节](../main/103-inner-powers.zh-CN.md)。为使覆盖界明确，可以直接把底集及其全部成员、所有 $a\times S$ 的元素和 $f$ 作为初等包的初始输入。各个序数都在底集内，或由初始输入同时给全，所以有序对亦被逐项固定。编码该初等包的有限操作树只用 $S$ 的有限个成员、$X$ 的有限个成员与自然数，从而仍由 $S\times X$ 的子集覆盖。序数分域塌缩后的长度严格小于

$$
\operatorname{Hartogs}^N(S\times\Theta^N(X))=J.
$$

所以 $f\in L_J(C)$，采用初始层为 $C$ 的编号。构造层及有限公式绝对。这个说法是对每个 $f$ 的，没有同时挑选初等包。

同样由有限定义树，$L_J(C)$ 在外部有 $J\times X$ 的覆盖。若 (1) 成立，则 $J$ 在外部能单射到 $S$，所以 $P_a(B)$ 有 $S\times X$ 的覆盖。投影到 $D$ 下的商序型后，由第 103 篇第一节

$$
R_B(D)<\operatorname{Hartogs}(S\times\Theta(X))=S^+.
$$

逐个 $B$ 取此结论就够了，不需同时选嵌入 $J\to S$。结合第一节得到定理。

## 三　和固定一列图的区别

即使在这一条件下，[第 135 篇](135-synchronized-constructible-products.zh-CN.md)对一批预先编号的图仍然适用。变化只在于改取所有 $B$ 的上确界时，每个含尾段的适用超滤都得到同一个序数。因此从逐项严格的比较去掉同步参数，需要进一步结构，或要先排除 (1)。这一结论并未给出满足 (1) 的 Berkeley 型模型。
