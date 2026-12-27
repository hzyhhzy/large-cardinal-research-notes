# 22　目标只要容纳相应的一列超滤

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[第 20 篇](20-countable-obstruction.zh-CN.md)用满秩段作目标。这里把它弱化到传递目标，明确需要哪些闭包。该结论不假定选择公理。

设 $e:V_{h+1}\to M$ 初等，$M$ 是传递集，临界点为 $h$。这是 Hayut–Karagila 所用的 [critical cardinal 条件](https://arxiv.org/pdf/1805.02533#page=9)。写 $L=e(h)$，$W=e(V_h)$。额外假设

$$
V_{h+2}\subseteq W.
$$

则任一 proto-Berkeley 基数必严格大于 $h$。

## 一　目标中的真实低层

临界点论证保证 $h$ 是封闭高度。若 $V_\alpha$ 的子集有到 $h$ 的共尾函数，$\alpha<h$，其图是 $V_h$ 的子集。$e$ 在 $V_h$ 上逐点固定，故像函数值域仍被 $h$ 截住，这否定了它在 $L$ 中共尾。因而 $V_h$ 满足 ZF。

$W$ 是高度 $L$ 的传递 ZF 模型，因为 $V_h$ 的每条公理可以逐条相对化并沿 $e$ 搬运。无额外假设时已经有 $V_{h+1}\subseteq W$。事实上 $V_h$ 逐点固定，$W$ 的内部 $V_h$ 等于真实 $V_h$。给 $A\subseteq V_h$，则 $A=e(A)\cap V_h$。在源结构中对任意 $x\in V_h$、$y\in V_{h+1}$ 均有 $x\cap y\in V_h$，所以在目标中能用 $x=V_h,\ y=e(A)$ 得到 $A\in W$。

这一步不能照抄到 $V_{h+2}$。对 $B\subseteq V_{h+1}$，一般不能把 $e(B)\cap V_{h+1}$ 当作 $B$，因为 $e$ 未必逐点固定 $V_{h+1}$。

## 二　证明

对每个 $\beta<L$ 仍取

$$
D_\beta=\{A\subseteq h:\beta\in e(A)\}.
$$

有 $D_\beta\in V_{h+2}$，故属于 $W$。$W$ 认为它满足第 20 篇的序数值函数商良基性。具体地说，实际的函数商由 $[f]\mapsto e(f)(\beta)$ 保序嵌入 $L$，而 $W$ 计算 $h\to h$ 的函数、比较与等值均正确。实际良序推出内部良序。

在 $W$ 内执行第 20 篇第一节，得到秩 $\rho_h^W$。只用它在 $W$ 内有定义并能检测移动，不要求它对其他超滤的计算与外部相同。照旧令

$$
\beta_0=h,\qquad \beta_{n+1}=\rho_h^W(D_{\beta_n}).
$$

这次递归在外部进行。整列 $(D_{\beta_n})_{n<\omega}$ 属于 $W$，因为可以把 $(n,A)$ 作为 $V_{h+1}$ 的单元素编码，再以这类代码的一个子集表示整列，所需的代码在 $V_{h+2}$ 中。一个具体编码是

$$
(n,A)\longmapsto \{(0,n)\}\cup\{(1,\xi):\xi\in A\}.
$$

在 $W$ 内用 $h$ 和这列超滤定义 $Z$，即所有非平凡初等 $t:V_h\to V_h$ 中使每个 $D_{\beta_n}$ 都包含其固定点集的图。因为 $V_{h+1}\subseteq W$，$W$ 识别这类图及其初等性完全正确。若存在临界点最小的 $t\in Z$，则 $p=e(t):W\to W$ 初等。每一条有关 $t$ 的初等性陈述都可单独相对化到 $V_h$ 再沿 $e$ 搬运。$p$ 固定 $h,\beta_n$，且 $p\restriction V_h=t$。

第 20 篇第二节的移动论证仍成立。唯一要核对的是外部定义的局部超滤列

$$
w_\alpha=\{A\subseteq\alpha:\alpha\in t(A)\}
\quad(\alpha<h,\ t(\alpha)>\alpha)
$$

能否在 $W$ 内使用。整列只用 $t,h$ 定义，均在 $W$ 内，局部的保序验证也在 $W$ 内。因此 $p$ 保持每一项 $D_{\beta_n}$，固定 $Z$，又移动 $Z$ 的最小临界点，矛盾。此后沿用第 20 篇末节，可排除 $h$ 上任意高处参数回应。

## 三　恰当的边界

其实只需额外假设上述递归能在外部连续进行，而且算出的整列超滤属于 $W$。一个直接的充分条件是所有 $D_\beta\in W$ 且 $W$ 对由这些对象组成的外部可数列封闭。

因此，满目标 $V_{L+1}$ 可弱化为任意容纳所述低层对象的传递目标。本文没有从标准 critical cardinal 定义本身推出额外闭包，也就没有否定单个 Berkeley 以上存在一般 critical cardinal 的情形。
