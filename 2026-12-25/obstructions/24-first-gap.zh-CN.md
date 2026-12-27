# 24　首个漏掉的序数恰好是正规超滤的比较秩，并且必须正则

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这一步只需要一张低临界点自图，不必要求每个给定参数都有回应。由此在单个 Berkeley 基数以下已经有许多这样的局部结构。本文仍未排除正则情形。

## 一　假设

令 $h$ 为封闭高度，$X=V_{h+1}$。取

$$
p:V_a\longrightarrow V_b,\qquad \operatorname{crit}(p)=h,\qquad p(h)=L,
$$

其中 $a>h+\omega\cdot 2$，$L$ 为封闭高度，目标留有相应秩余量。另有一张初等自图 $q$ 固定 $h$，临界点小于 $h$，高度足以包含本文所定义的超滤及其秩函数，例如其定义域可取 $V_\Delta$，$\Delta>L+\omega$。不要求 $p(q)=q$，也不预设 $q$ 固定任何超滤。

记

$$
U=\{A\subseteq h:h\in p(A)\},\qquad
B=\{p(f)(h):f:h\to V_h\},\qquad
\sigma=\min(\mathrm{Ord}\setminus B).
$$

$U$ 是 $h$ 上的正规测度。取[第 63 篇](../main/63-countable-test.zh-CN.md)的 $\mathcal W_h$、$\lhd$ 和比较秩 $\rho$。其定义只涉及 $h$，$V_L$ 可正确计算。我们证明

$$
\boxed{\quad \rho(U)=\sigma,\qquad\operatorname{cf}(\sigma)=\sigma>h.\quad}
$$

只需 ZF。

先列出两个基础事实。$X\subseteq B$，因为 $x\subseteq V_h$ 可用 $\alpha\mapsto x\cap V_\alpha$ 表示，而且 $h=p(\mathrm{id}_h)(h)$。$B$ 在 $V_L$ 上对有限个已在其中的参数的一阶唯一定义封闭。对相应代表函数，在 $V_h$ 中逐点求唯一值，不唯一则填空，沿 $p$ 取像即得。这不需要断言 $B\prec V_L$。以 $h$ 的子集编码偏良序的关系图，可得 $h^+\le\sigma$。$\sigma<L$，因为 $B$ 中的序数可用 $h\to h$ 的函数表示，不能在 $L$ 共尾。

## 二　只用一张低图得到薄层

普通的正规测度全都属于 $\mathcal W_h$，而且全部正规测度的集合可良序。理由是对任意正规测度 $D$，

$$
Y_D=\bigcap_{A\in D}p(A)\in p(D).
$$

把 $L$ 中的点按它属于哪些 $p(A)$ 分型，不同型按首个出现位置良序，数量小于 $L$，因为每种型都是一个有界秩集合的子集。每一坏型的补集属于 $p(D)$，由 $L$ 完备性得式。$D\mapsto\min Y_D$ 区分各 $D$，而函数商也由在该点求值保序嵌入序数。

取 $\Gamma<L$ 由 $h$ 唯一定义，足以包含上述所有超滤、$\rho$ 和计算它们所需的集合，并留出有限秩余量。例如取 $\Theta(V_{h+2})+\omega\cdot 2$。$q$ 固定 $\Gamma$。取 $q_n=q^n(q\restriction V_\Gamma)$，上标表示对该图本身反复取像。每张 $q_n$ 固定 $h$，临界点小于 $h$。每个 $\beta<\Gamma$ 最终都被 $q_n$ 固定。否则取被无穷多项移动的最小 $\beta$，$q$ 把整列送去其尾列，故 $q(\beta)=\beta$。由 $q_n(\beta)=\beta$ 沿 $q$ 搬运即得 $q_{n+1}(\beta)=\beta$，从 $q_0$ 起全固定，矛盾。

固定一个已实现的秩值 $\beta$，取 $q_n$ 固定它。第 63 篇的移动引理说明它逐点固定

$$
\mathcal M_\beta=\{D:D\text{ 是 }h\text{ 上的正规测度且 }\rho(D)=\beta\}.
$$

它也保持该集合，故此集合上任意给定的良序都固定，因为所有序偶都固定且没有额外元素进入底集。于是该良序的序型不超过 $\operatorname{crit}(q_n)<h$。

在每个这样的层中，任意 $D$ 都可用一个 $A\subseteq h$ 隔离，即 $A\in D$ 而 $A$ 不属于同层任一别的测度。这正是[第 53 篇第二节](../main/53-down-to-p2.zh-CN.md)的局部取交证明，只用 $p$。具体地，对少于 $h$ 个非空差集 $D\setminus E$，在目标取 $p[\mathcal P(h)]$ 这一个小秩编号的族同时命中像差集，再沿 $p$ 拉回。所得命中族限制到 $D$，按归属型分块且块数小于 $h$，故其交属于 $D$，并且不属于任一其余的 $E$。

## 三　严格等号

若 $\rho(U)\in B$，则所在的正规测度层亦在 $B$，用隔离集 $A\in X\subseteq B$ 可唯一读出 $U$，于是 $U\in B$。然而若 $U=p(w)(h)$，则

$$
A\in U\iff \{\alpha<h:A\cap\alpha\in w(\alpha)\}\in U .
$$

按 $\alpha\in A\iff A\cap\alpha\notin w(\alpha)$ 递归即得矛盾。因此 $\rho(U)\notin B$，特别地 $\rho(U)\ge\sigma$。

反向不必知道所有超滤的层宽，也不要求序数函数超积具备完整的 Łoś 性质。只注意以下两点。

* 若 $D\lhd W$ 且 $W\in B$，则 $D\in B$。所用的地方超滤序列 $w$ 可编码在 $X$ 中，求和由 $W,w$ 唯一定义。
* 若 $D\lhd U$，则 $D=p(w)(h)\in B$。事实上 $p(w)(h)$ 是 $h$ 上的超滤，而每个 $A\subseteq h$ 都由 $\alpha\mapsto A\cap\alpha$ 在 $h$ 处表示，故其判断正是求和公式。

沿 $\lhd$ 归纳。若 $W\in B\cap\mathcal W_h$，则其全部前驱都在 $B$，由归纳假设它们的秩都小于 $\sigma$。于是 $\rho(W)\le\sigma$。但 $\rho(W)\in B$，等号不可能成立。故 $\rho(W)<\sigma$。再对 $U$ 用第二点，其所有前驱的秩也都小于 $\sigma$，从而 $\rho(U)\le\sigma$。两边合并即得等号。

## 四　从 $U$ 内部看得出在奇异点处的连续性

令 $Q$ 为 $\vphantom{x}^hh/U$ 的序型，用 $[f]$ 表示函数在该良序中的序号。外部映射

$$
i:Q\longrightarrow B\cap\mathrm{Ord},\qquad i([f])=p(f)(h)
$$

是保序双射。因此 $Q\ge\sigma$，且 $i$ 在 $\sigma$ 以下恒等。

令 $t:V_h\to V_h$ 为非平凡初等自图，要求 $\mathrm{Fix}(t)\in U$。令

$$
t^+(A)=\bigcup_{\xi<h}t(A\cap V_\xi)\qquad(A\subseteq V_h).
$$

此时 $r=p(t):V_L\to V_L$ 延长 $t$，且固定 $h$。因 $t[h]$ 在 $h$ 共尾，$r\restriction X=t^+$。从 $U,t$ 单独可定义 $b_t:Q\to Q$，

$$
b_t([f])=[t^+(f)].
$$

它保序且定义良好，因为

$$
i(b_t([f]))=p(t^+(f))(h)=r^+(p(f))(h)=r(i([f])) .
$$

中间一步将 $t^+$ 的定义搬到目标，把 $r^+$ 理解为对有界段取像再求并。最后取 $\xi$ 介于 $h$ 与 $L$ 之间，使 $p(f)\cap V_\xi$ 已包含在 $h$ 处的有序对。因 $r(h)=h$，该有序对被送到 $(h,r(p(f)(h)))$，已充分给出所需值。这里不需把 $p(f)$ 当作 $V_L$ 的元素。

若 $\sigma$ 奇异，令 $\lambda=\operatorname{cf}(\sigma)<\sigma$。在 $V_L$ 内从 $h,U$ 定义 $Z$，取上述所有 $t$ 中满足

$$
b_t[\sigma]\subseteq\sigma,\qquad
\sup b_t[\lambda]=b_t(\lambda)
$$

者。定义里 $\sigma$ 用第三节的 $\rho(U)$ 读取，不使用外图 $p$。

$Z$ 非空。第二节的尾图中取一张固定 $\sigma$ 的 $q_n$。它固定 $U$，故固定 $\lambda$。由[第 63 篇末节](../main/63-countable-test.zh-CN.md)的对角引理，它在 $h$ 以下的固定点集属于 $U$。令 $t=q_n\restriction V_h$。直接把函数商的序号定义沿 $q_n$ 搬运，有 $b_t=q_n\restriction Q$。所以两条约束都成立。

取 $t\in Z$ 使其临界点最小，仍令 $r=p(t)$。由 $i$ 在 $\sigma$ 以下恒等，$r[\sigma]\subseteq\sigma$，且 $r$ 在 $\lambda$ 连续。取任意共尾递增函数 $\lambda\to\sigma$，用其像即知 $r$ 在 $\sigma$ 也连续，故 $r(\sigma)=\sigma$。因 $\sigma=\rho(U)$，这迫使 $r(U)=U$，故 $r$ 固定 $Z$ 及其最小临界点。可是 $r$ 延长 $t$ 并移动它，矛盾。

## 五　界限

$\sigma$ 现在是正则基数。不能在最后证明中把 $\lambda$ 改成 $\sigma$。虽然 $b_t$ 在整个 $Q$ 上都有定义，$i$ 从 $\sigma$ 起不再是恒等，故 $b_t(\sigma)$ 不是 $r(\sigma)$。

这个限制在通常的 Berkeley 假设下已适用。先取一张固定 Berkeley 基数 $\delta$ 的高处低图，再取一张临界点 $h$ 高于其临界列上确界而小于 $\delta$ 的高图。可先取低图在 $\delta$ 以下有大于其临界点的固定点，见第 21 篇。按第二节把低图的有限应用尾项取到固定 $h$，即可作为 $q$。取低图、尾项和高图时只需在相应有限个秩段上留出足够余量。
