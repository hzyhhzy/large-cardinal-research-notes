# 108　比较秩的内外夹界，以及第二轮迭代的拉回

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[107](107-traces.zh-CN.md)，$V=V_\Lambda$，$N=N_\omega$，$k:N\to N_{\omega+\omega}$ 是 $N$ 中从它自己的移位图出发的首个极限箭头。取 $h>\nu$ 封闭，$\mathcal W_h$ 为使 ${}^hh/D$ 良序的超滤，关系 $\lhd$ 和秩 $\rho_h$ 如[主线第 63 篇](../main/63-countable-test.zh-CN.md)。在 $N$ 内以同一条定义计算，写 $\mathcal W_h^N,\lhd_N,\rho_h^N$。

## 1　求和表示可以下降

**定理。** 若 $D\lhd E$，则 $D^\downarrow\lhd_N E^\downarrow$。因而

$$
\rho_h(D)\le \rho_h^N(D^\downarrow).
$$

给定求和表示 $w$。在有效处 $\xi<h$，有 $w_\xi\in\mathcal W_\xi$，这里的商仍取 $h$ 值函数。令 $r(\xi)=\rho_\xi(w_\xi)$，无效处填零。低处关系的秩都小于 $h$。取 $n$ 充分大，使 $Q_m$ 对每个 $m\ge n$ 都固定 $E,h$、$w$ 的有效性定义需要的常参数，以及 $r$ 在 $E$ 商中的序号。

置 $w_n=w$，$w_{m+1}=Q_m(w_m)$。各 $w_m$ 都在 $E$ 几乎处处有效，且局部秩函数的模 $E$ 序号相同。由第 63 篇的对角取色，$\operatorname{Fix}(Q_m\restriction h)\in E$。因此在 $E$ 几乎所有 $\xi$ 上，

$$
Q_m(\xi)=\xi,\qquad
Q_m(w_m(\xi))=w_{m+1}(\xi),\qquad
\rho_\xi(w_m(\xi))=\rho_\xi(w_{m+1}(\xi)).
$$

在固定 $\xi,h$ 的前提下，移动引理迫使这两个超滤相同。由 $E$ 可数完备，在 $E$ 几乎处处整列 $w_m(\xi)$ 从一开始就不变。

令 $u(\xi)$ 为 $w_m(\xi)\cap N$ 的最终值，若始终不恒定或最终值不是 $N$ 中的合法超滤则填空。每个单独的合法迹由 107 已知属于 $N$。$Q_m$ 从 $m$ 起将 $w_l$ 送至 $w_{l+1}$，并保持 $N$。因此 $u$ 最终不动，且每个成员遗传地最终不动，故 $u\in N$。对任意 $A\subseteq h$ 属于 $N$，有

$$
A\in D^\downarrow\iff
\{\xi:A\cap\xi\in u(\xi)\}\in E^\downarrow ,
$$

因为右侧集合已在 $N$，且按外部 $E$ 与原求和所用集合等值。这就证明了定理。秩不等式沿外部关系归纳即得。

## 2　两个像不要混同

对每个 $D\in\mathcal W_h$，因 $Q_n(D)=D$ 最终成立，箭头 $i_{n\omega}(D)$ 最终恒定，记这一值为 $D^*$。它是 $N$ 内 $h$ 上的一个超滤。先说明 $i_{n\omega}(h)=h$ 对充分大的 $n$ 成立。取 $n$ 使其后 $Q_m$ 都固定 $h$。直极限中 $i_{n\omega}(h)$ 以下的每个序数来自某个 $m\ge n$ 处的一个 $\alpha<h$。由 $h$ 封闭，可以在 $h$ 以下用可数递归找到高于 $\alpha$ 且为全部 $Q_r$（$r\ge m$）固定的极限序数 $\gamma$。这一步让每个新界严格高于各个像，最后对可数共尾用连续性。直极限中该序数以下的全部位置，可由 $\omega\times\gamma$ 的子集满射覆盖，故该序数小于 $h$。反向由初等性。由 107 第一节也得到 $k(h)=h$。

对任意 $A\subseteq h$ 属于 $N$，取同一个充分大的 $n$，有 $k(A)=i_{n\omega}(A)$ 及 $D^*=i_{n\omega}(D)$。所以

$$
\boxed{D^\downarrow=\{A\in\mathcal P^N(h):k(A)\in D^*\}.}
$$

这里逐个 $A$ 验证等式即可，没有同时对任意一族输入固定某个 $n$。

若 $D^\downarrow\ne D^*$，则 $D^*$ 包含 $k$ 在 $h$ 以下的移动点集。否则 $k(A)$ 和 $A$ 按 $D^*$ 等值，矛盾。取移动点上的局部超滤

$$
w_\xi=\{A\in\mathcal P^N(\xi):\xi\in k(A)\}.
$$

它们在 $N$ 中构成一列，因为 $k$ 在 $N$ 内可用迭代谓词定义。$h$ 值函数商通过 $[f]\mapsto k(f)(\xi)$ 嵌入 $h$，故都合法。在移动点上 $A\cap\xi\in w_\xi$ 恰好等价于 $\xi\in k(A)$，于是

$$
D^\downarrow\ne D^*\quad\Longrightarrow\quad D^\downarrow\lhd_N D^* .
$$

## 3　秩与商序型的区别

综上有

$$
\boxed{\rho_h(D)\le\rho_h^N(D^\downarrow)
 \le \rho_h^N(D^*)=k(\rho_h(D)).}
$$

第二个不等号取等当且仅当两超滤相同。末项由 $i_{n\omega}$ 的初等性及序数的最终像公式。特别地，若 $k$ 固定 $\rho_h(D)$，则两者相同，且比较秩绝对。

差别已经会在主超滤处出现。令 $D$ 集中于 $\nu<h$。则 $D^\downarrow$ 集中于 $\nu$，但 $D^*$ 集中于 $k(\nu)>\nu$。前者是集合的迹，后者是迭代像。

不能由第一节便断言 $N$ 的每个超滤都来自外面。事实上，$N$ 的移位图以 $\nu$ 为临界点，在 $N$ 内给出 $\nu$ 上的正规测度。将其视为 $h$ 上集中于 $\nu$ 的超滤，在 $N$ 内的 $h$ 值函数商良序。但它在外部不可能有可数完备的延拓，因为真实的 $\nu$ 有可数共尾，而它包含 $\nu$ 的每个尾段。
