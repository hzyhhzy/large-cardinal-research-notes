# 共同应用像把序数一致提升为全低图一致

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿去掉 [19](19-coding-and-comparable-roots.md) §2–3 和 [20](20-rk-root-correspondence.md) §3 对 $V_\lambda\models V=\mathrm{HOD}$ 的附加要求。没有改变模型，也没有另取起始见证。核心是 [Gabriel Goldberg, *The uniqueness of elementary embeddings*，作者版 §4.1](https://math.berkeley.edu/~goldberg/Papers/UniquenessOfElementaryEmbeddings.pdf#page=13) 的小强迫和完全可定义性结果。文末注明 [arXiv 版](https://arxiv.org/pdf/2103.13961) 的对应编号。

## 1. 低秩引理

设 $Y=V_\Lambda$ 满足 ZFC，在一个足够的传递背景内取该秩段。允许把 $V_\Lambda$ 理解为该背景计算的版本。设 $a,b,k:Y\to Y$ 为初等映射，其所有有界限制均在 $Y$ 内。设 $k$ 的临界点为 $\lambda$，迭代临界列共尾于 $\Lambda$。若 $a,b$ 非平凡，设它们也有共尾的临界列。

**引理。** 若 $a,b$ 在 $\Lambda$ 以下所有序数上一致，且 $a\cdot k=b\cdot k$，则 $a=b$。

恒等情形显然，以下令 $\delta$ 为 $a,b$ 的共同临界点。$\delta$ 在 $Y$ 内不可达，事实上对 $\mathcal P(\delta)$ 的有界限制给出 $Y$ 内的正规测度。又 $Y$ 认为 $\delta$ 可扩展。对任意 $\alpha\in(\delta,\Lambda)$，取 $n$ 使 $a^{\circ n}(\delta)>\alpha$，然后取 $a^{\circ n}|V_{\alpha+1}$ 即可。这些限制及其图都在 $Y$ 中。还有 $V_\delta\prec Y$，因为 $V_\delta\prec V_{a(\delta)}$ 及后继各对由初等性得出，它们的并为 $Y$。因此可在 $Y$ 内取可扩展基数 $\eta<\delta$。

按 Goldberg 的记号，$\mathrm{CD}(\lambda)$ 表示可从序数及序数上的 $\lambda$ 完备超滤子定义的集合，$\mathrm{HCD}(\lambda)$ 为其遗传版本。以下这些类均在 $Y$ 解释。

任取 $\alpha<\Lambda$ 和 $\alpha$ 上的 $\lambda$ 完备超滤子 $W$。取 $n$ 使 $e=k^{\circ n}$ 满足 $e(\lambda)>|\mathcal P(\alpha)|$。因为 $e|\mathcal P(\alpha)\in Y$，集合 $e[W]$ 本身就在 $Y$ 中，其势小于 $e(\lambda)$，故在 $Y$ 中

$$
  \bigcap e[W]\in e(W).
$$

取其中一个序数 $\xi$，就有

$$
      W=\{A\subseteq\alpha:\xi\in e(A)\}.
      \tag{1}
$$

这与 Goldberg 采用的 Kunen 种子论证相同，但这里有界图本身已经在 $Y$ 中，故可直接取逐点像。

对 (1) 应用 $a$ 或 $b$，结果相同。两者对 $\alpha,\xi$ 的像相同，而

$$
  a(e|\mathcal P(\alpha))
     =(a\cdot k)^{\circ n}|\mathcal P(a(\alpha))
     =(b\cdot k)^{\circ n}|\mathcal P(b(\alpha))
     =b(e|\mathcal P(\alpha)).
$$

所以 $a(W)=b(W)$。定义用的序数和超滤子参数像均一致，因此 $a,b$ 在 $\mathrm{CD}(\lambda)$ 上一致，特别在 $\mathrm{HCD}(\lambda)$ 上一致。

若 $\eta\le\lambda$，由 Goldberg 定理 4.15 及单调性，

$$
        \mathrm{HCD}(\lambda)=\mathrm{HCD}(\eta)=\mathrm{HCD}.
$$

若 $\eta>\lambda$，则直接有 $\mathrm{HCD}(\eta)\subseteq\mathrm{HCD}(\lambda)$。由于 $\eta$ 可扩展，特别强紧，按同文命题 4.11，$Y$ 是 $W_0=\mathrm{HCD}(\eta)$ 的小强迫扩张。所需强迫在 $W_0$ 中可重编号成某个 $\gamma<\delta$ 上的偏序，因 $\delta$ 强不可达，命题中的势界小于 $\delta$。因此该偏序和相应泛型 $G_0$ 均在 $V_\delta$ 中。任意 $x\in Y$ 取一个 $W_0$ 中的名字 $\tau$ 使 $x=\tau^{G_0}$。由 $a(\tau)=b(\tau)$ 且两者逐点固定 $V_\delta$，得 $a(x)=b(x)$，引理证毕。

这里没有对 $Y$ 的外在自嵌入直接使用 Goldberg 的宇宙嵌入唯一性定理。所引用的 ZFC 内部结果都在 $Y$ 使用。$a,b,k$ 的整图无须属于 $Y$。

## 2. 同一平方的根

回到 $Y=V_{\lambda_*}^P$，$H_*=L_\Theta(X_*)^P$。本节所有比较用到的低图都在 $X_*$ 中，因此各有界限制在 $Y$ 中。$Y$ 满足 ZFC，因为 $I_r$ 把相应的低秩宇宙送到 $Y$。设 $u,v$ 都是 $k$ 的根，则

$$
         u\cdot k=v\cdot k=k\cdot k.
$$

因此两者在 $\lambda_*$ 以下的序数上一致，就有 $u|Y=v|Y$，再由真提升唯一性得 $u=v$。

进一步，设在 $\Theta$ 上 $R(v)\subseteq R(u)$。则由 [17 §1](17-ordinal-root-test.md) 有

$$
                u\circ v=k\circ v\quad\text{在序数上}.
$$

两复合对 $k$ 的应用像相同，均为 $k_2$。它们有共尾临界列，直接看 $\lambda_n$ 的移动即可。故由第 1 节在 $Y$ 上也相同。因此 $v[Y]\subseteq u[Y]$。由此 $d=(u|Y)^{-1}\circ(v|Y)$ 是 $Y$ 上的初等自映射，其图在 $P$ 中，且逐点固定全部 $\lambda_n=k^{\circ n}(\lambda)$。若 $d$ 非平凡，取大于其临界点的 $\lambda_n$。在 $P$ 内该基数正则，所以 $d$ 的临界列上确界 $\beta$ 小于 $\lambda_n$。于是 $Y$ 内有非平凡 $V_{\beta+2}$ 自嵌入，违反 Kunen 定理。因此 $u=v$。

特别地，由 17 §3，对 $N$ 中任意两张这样的真根有

$$
                 u\in P[v]\quad\Longleftrightarrow\quad u=v .
$$

所以 $O_{\{i\}}$ 中恰有 $v_i$ 一张根。没有使用低秩 HOD。

## 3. 任意有限支撑的投影分类

设 $w\in O_F$ 是根，$F$ 有限非空，$r=|F|$。由 17 §3，$w\circ g_F$ 与 $k\circ g_F$ 在 $\Theta$ 下的序数上一致。两者对 $k$ 的应用像均为 $k_{r+1}$。由第 1 节，它们在 $Y$ 上也相同。由等化子，

$$
                     g_F[Y]\subseteq w[Y].
$$

由此沿 20 §3，先对任意 $X_*$ 元素用有界限制的并，再用 $H_*$ 的序数与 $X_*$ 参数编码，得到 $g_F[H_*]\subseteq w[H_*]$。所以 20 的反向结论也无条件成立。对初段 $F=[0,r)$，$O_F$ 内的 $k$ 根与该处搬运后的 $\mu_J^{\otimes r}\to\mu_J$ 投影等价类一一对应。

相同方法适用于 $z\cdot z=k_b$ 且 $z\cdot k=k_b\cdot k$ 的图。只要 $R(g_F)\subseteq R(z)$，就能在 $Y$ 上把 $z\circ g_F$ 与 $k_b\circ g_F$ 的序数一致提升成全部一致。这里的应用一致可直接对 $g_F\cdot k=k_r$ 的定义作 $r$ 次平方。

## 4. 文献核对

[作者版](https://math.berkeley.edu/~goldberg/Papers/UniquenessOfElementaryEmbeddings.pdf#page=13) 采用定理 4.15 和命题 4.11 的编号。[arXiv 版 §4.1](https://arxiv.org/pdf/2103.13961#page=9) 对应的分别是定理 4.14 和命题 4.10。超滤子参数的定义见 arXiv 版命题 4.1，种子交论证可参照该版定理 4.5。两版给出的小强迫势界均足够，因为这里只要求小于严格更大的不可达基数。
