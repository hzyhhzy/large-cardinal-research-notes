# 79　分叉禁令与单个 Berkeley 的反证稿

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

以下为一份完整候选证明，需独立逐项审核。全程使用 ZF，不用选择或相依选择。核心是在[主线第 63 篇](../main/63-countable-test.zh-CN.md)的可数检验中，在对超滤取秩**以前**先用第二张图搬运。两张图只需要在某段小序数上一致。

## 79.1　只需零散的低处参数回应

本篇设有一个序数 $\delta$，满足

> 对任意充分高的极限秩段 $V_\tau$ 以及任意 $x\in V_\tau$，有固定 $x$ 的初等自图 $q:V_\tau\to V_\tau$，某个小于 $\delta$ 的序数被移动。

普通的 Berkeley 足以给出这一点。令 $w$ 编码 $\delta,x$ 以及其他希望固定的有限个参数，取

$$
M=V_\tau\cup\{V_\tau,\{V_\tau,w\}\}.
$$

这是传递集，且 $\delta\in M$。$\{V_\tau,w\}$ 是其唯一不属于任何成员的成员；它的两个元素中，$w$ 属于 $V_\tau$，故二者可区分。由此一张 $M$ 自图固定 $V_\tau,w$，其限制是所需的初等自图。

下文用到上述回应两次。一次让一列高度发生跳跃，一次让自图同时固定可数多个指定的超滤。两次只需各取一张图。

## 79.2　从低处回应得到一处任意高向外移动

存在极限 $h>\delta+\omega$ 满足，对任意极限 $\eta>h+\omega$，有极限 $\zeta$ 和初等嵌入

$$
r:V_\eta\to V_\zeta,\qquad r(\delta)=\delta,\qquad r(h)>\eta .
\tag{1}
$$

这个论证同 [Goldberg, *Measurable cardinals and choiceless axioms*, §2.2，Lemma 2.4 及 Corollary 2.5](https://arxiv.org/pdf/2106.05916#page=6) 的伸长手法有关。这里不需要引用其结果，直接作如下证明。

假设每个这样的 $h$ 都有失败源，取最小的失败源 $f(h)$。按序数递归到 $\delta$，令 $a_0=\delta+\omega\cdot2$，$a_{\xi+1}=f(a_\xi)+\omega$，极限处取上确界。取很高的极限秩段，按 79.1 固定 $\delta$ 和整列 $(a_\xi:\xi\le\delta)$。设 $q$ 移动 $\xi<\delta$。序数像不下降，故

$$
q(a_\xi)=a_{q(\xi)}\ \ge\ a_{\xi+1}>f(a_\xi).
$$

把 $q$ 限制到 $V_{f(a_\xi)}$ 就得到预言不存在的图，目标取 $V_{q(f(a_\xi))}$。矛盾。

在 (1) 中可进一步固定低序数轨迹。所有 $r\restriction\delta$ 落在集合 $\left({}^{\delta}\delta\right)$ 中。因此有一个函数 $s:\delta\to\delta$，使得出现 $r\restriction\delta=s$ 的源高度任意高。否则给每个轨迹取一个最小的失败尾界，用替换取总上界即矛盾。未对真类多个高度选取图，甚至不需要选一个无穷图列。

## 79.3　任意底座的局部超滤比较

这部分专门消去对 $h$ 及其像必须正则、封闭的限制。对集合 $X$，令 $H(X)$ 为 $\mathcal P(X)$ 的 Hartogs 数，即最小不能单射进 $\mathcal P(X)$ 的序数。任何由 $X$ 的子集部分满射得到的序数严格小于 $H(X)$，因为不同的非空纤维给出单射。

给定基底序数 $a>\omega$，定义

$$
\begin{aligned}
c_0(a)&=\max\{a,H(\mathcal P(\mathcal P(a)))\}+\omega,\\
c_{n+1}(a)&=\max\{c_n(a),H(\mathcal P(a\times c_n(a)))\}+\omega,\\
b(a)&=\sup_{n<\omega}c_n(a)+\omega\cdot 3.
\end{aligned}
$$

固定 $a$ 后省略该参数。令 $\mathcal W_\alpha$ 为 $\alpha$ 上所有超滤 $D$，使每个

$$
({}^{\alpha}c_n/D,\ <_D)\quad (n<\omega)
$$

都是良序，取 $\alpha\le a$。这里 $f<_Dg$ 表示 $\{\xi:f(\xi)<g(\xi)\}\in D$，并按 $D$ 几乎处处相等取商。每个这样的商序型严格小于 $c_{n+1}$，因为函数图都是 $\mathcal P(a\times c_n)$ 的成员，取商后再映到序型给出部分满射。

对 $D,E\in\mathcal W_\alpha$，写 $D\lhd E$，若有一列 $w_\xi$，在 $E$ 几乎处处 $w_\xi\in\mathcal W_\xi$，且

$$
X\in D\quad\Longleftrightarrow\quad
\{\xi<\alpha:X\cap\xi\in w_\xi\}\in E
\quad(X\subseteq\alpha).
\tag{2}
$$

要求一列实际的集合，未对有许多候选的地方作逐项选择。无效位置一概可填为 $\varnothing$。

**对求和封闭。** 给定 $E$ 与这样的 $w$，按 (2) 定出的 $D$ 是超滤。对任意 $f:\alpha\to c_n$ 令

$$
g_f(\xi)=\operatorname{index}_{w_\xi}(f\restriction\xi)
$$

为局部第 $n$ 级商中的序号，无效处填零。其值小于 $c_{n+1}$。于是

$$
[f]_D\longmapsto[g_f]_E
$$

将第 $n$ 级的商保序嵌入 $E$ 的第 $n+1$ 级商。核实等号和小于号时把相应点集代入 (2) 即可。因此 $D\in\mathcal W_\alpha$。这里刻意错开一级，避免在奇异高度上假定同一层商序型不增长。

**良基性。** 对 $\alpha\le a$ 归纳。每个先前的关系秩 $\rho_\xi$ 都取值在 $c_0$ 内。理由是良基关系的全体秩值组成一个序数，而关系域是 $\mathcal P(\mathcal P(a))$ 的子集。其非空纤维给出秩值到这个集合之幂集的单射。

固定 $E$。对每个 $D\lhd E$，在其所有表示 $w$ 中取

$$
[\xi\mapsto\rho_\xi(w_\xi)]_E
$$

在第零级良序中的最小可能值，无效位置仍取零。若 $C\lhd D\lhd E$，先取实现该最小值的 $w$，再取 $C$ 经 $D$ 的任一表示 $v$。对 $E$ 几乎所有 $\xi$，$v\restriction\xi$ 在 $w_\xi$ 几乎处处有效。按 (2) 在 $\xi$ 上求和产生 $u_\xi\lhd w_\xi$。刚证的封闭性保证它仍是 $\mathcal W_\xi$ 的成员。两次代入 (2) 可知 $u$ 表示 $C\lhd E$，且相应序号严格更小。

若非空子集没有极小元，在其中取一个 $E$，再在其中低于 $E$ 的成员里取上述序号最小的 $D$。更低的 $C$ 给出矛盾。于是关系良基，令 $\rho_a$ 表示参数为 $a$ 时最上层的秩。

**绝对性。** 在任一极限 $V_\theta$ 中，只要 $\theta>b(a)$，整列 $c_n(a)$、所有商、表示、秩和 $\rho_a$ 都由 $a$ 在其中准确算出。低于各个 Hartogs 数的单射，其图在相应高度再加有限余量就都已出现；对该数本身的非存在性向下绝对。$\mathcal W_\alpha$ 用到的全部函数、子集、等价类和商的任意子集也都有统一的秩余量。秩函数的图落在 $c_0$ 上方有限层，递归等式可逐个检查。这并未要求 $V_\theta$ 满足 ZF。

## 79.4　高自图固定一个秩值就固定一个超滤

设 $\theta>b(a)$ 为极限，$p:V_\theta\to V_\theta$ 初等且 $p(a)=a$。对每个 $D\in\mathcal W_a$，

$$
p(\rho_a(D))=\rho_a(D)\quad\Longrightarrow\quad p(D)=D.
\tag{3}
$$

若 $p(D)\ne D$，则 $M=\{\xi<a:p(\xi)>\xi\}$ 属于 $p(D)$。否则在 $p(D)$ 几乎处处，$X\subseteq a$ 与 $p(X)$ 逐点相符，因而 $X\in D\Leftrightarrow p(X)\in p(D)\Leftrightarrow X\in p(D)$，矛盾。

对 $\xi\in M$ 令 $w_\xi=\{X\subseteq\xi:\xi\in p(X)\}$。对任意 $f:\xi\to c_n$，$[f]\mapsto p(f)(\xi)$ 把商保序嵌入序数，故 $w_\xi\in\mathcal W_\xi$。此处 $p$ 固定由 $a$ 定义的全部 $c_n$。将 $X\cap\xi$ 代入 $w_\xi$，在 $M$ 上所得条件就是 $\xi\in p(X)$。故 $D\lhd p(D)$。由绝对性，$\rho_a(D)<\rho_a(p(D))=p(\rho_a(D))$，证得 (3)。

## 79.5　两张图在小序数上一致，已不允许把同一高度移到两个相距足够远的高度

由 79.2 给出的 $h,s$，先取一次源高度大于 $b(h)$ 的图 $d$，记 $k=d(h)$。再取同一轨迹 $s$ 的另一张图 $e$，源高度大于 $b(h),b(k)$，使

$$
e(h)=L>b(k),\qquad d\restriction\delta=e\restriction\delta.
$$

$d$ 的目标高度大于 $b(k)$，因为 $d(b(h))=b(k)$。这最后一个等式也可直接逐项验证：源里把每个 Hartogs 数和其全部较小序数的单射存在性搬到目标，目标高度高于这些像，关于单射的断言绝对。$k,L$ 不必封闭。

对每个 $\beta<L$ 令

$$
D_\beta=\{X\subseteq h:\beta\in e(X)\}.
$$

这是 $\mathcal W_h$ 的成员，参数取 $h$。事实上每个商通过 $[f]\mapsto e(f)(\beta)$ 保序嵌入 $e(c_n(h))$。沿 $d$ 搬运，

$$
d(D_\beta)\in\mathcal W_k
$$

以 $k$ 为基底参数。每个 $D_\beta$ 都是 $h$ 上的普通超滤，故属于 $d$ 的定义域，即使 $\beta$ 本身不在那里也无妨。

现在递归取

$$
\boxed{\beta_0=k,\qquad\beta_{n+1}=\rho_k\bigl(d(D_{\beta_n})\bigr).}
\tag{4}
$$

全部值小于 $L$。令 $Z$ 为所有 $V_h$ 的初等自图 $t$，要求移动某个序数，且每个 $n$ 都有

$$
\operatorname{Fix}_h(t)=\{\xi<h:t(\xi)=\xi\}\in D_{\beta_n}.
$$

**$Z$ 非空。** 在足够高秩段使用 79.1，固定 $h$ 及整列 $(D_{\beta_n}:n<\omega)$，取一张临界点小于 $\delta$ 的图 $q$。因自然数固定，各项超滤分别固定。对任一项 $D$，递归取 $X\subseteq h$ 使

$$
\xi\in X\ \Longleftrightarrow\ \xi\notin q(X\cap\xi).
$$

若 $q(\xi)>\xi$，右式等价于 $\xi\notin q(X)$。移动点集若在 $D$ 中，则 $X,q(X)$ 在 $D$ 下真值相反，违反 $q(D)=D$。于是 $t=q\restriction V_h$ 属于 $Z$，并有小于 $\delta$ 的临界点。

取 $t\in Z$ 使其临界点 $c$ 在 $Z$ 中最小。刚才的存在性保证 $c<\delta$。令 $p=e(t)$。由初等性，

$$
p:V_L\to V_L
$$

初等，且 $p$ 固定每个 $\beta_n$，因为 $\beta_n\in e(\operatorname{Fix}_h(t))=\operatorname{Fix}_L(p)$。

特别地 $p(k)=k$。由 (4) 和 (3)，$p$ 固定每个 $d(D_{\beta_n})$，故也固定这一整列。$d(Z)$ 恰是从这整列及 $k$ 定义出的 $V_k$ 自图集合。关于 $V_k$ 自图、满足关系、最小被移动序数和由该条件得到的集合，一切必要的图和真值表都有界于 $b(k)$。所以在 $V_L$ 内，这个定义仍然准确。由此 $p$ 固定 $d(Z)$，从而固定其最小临界点 $d(c)$。

另一方面，两图在小于 $\delta$ 的序数上一致，而 $c<\delta$，因此

$$
p(d(c))=p(e(c))=e(t(c))>e(c)=d(c).
$$

矛盾。

关键是没有使用 $p\restriction V_k=d(t)$，甚至没有要求两张起始图在 $V_\delta$ 上一致。只在最后一行对那个临界点使用序数轨迹相同。

## 79.6　核验清单

* 高度 $(h,k,L)$ 的来源只依赖 79.2，未引用额外大基数假设。
* 整列超滤属于 $d$ 的源，种子本身不必都在 $d$ 的源。
* 只要求 $D_\beta$ 的可数多种具体函数商良序，不从可数完备推出良基超幂。
* 关系秩由实际集合关系递归，目标里计算它靠有界秩绝对性，不预设目标秩段内有替换。
* 两次使用参数回应都只要求一张图。用了两个个别选择来取 $d,e$，没有建立选择函数。
* 结论若无误，将同时淘汰本目录依赖普通 Berkeley 的强候选，特别是第 61 篇以来的 $J,F,K$ 及其各项增强。过去文件应按条件推导或已被压倒的路线阅读。
