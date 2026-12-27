# 63　高处跳跃至少有多少信息不能由一个种子读出

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[主线的可数超滤检测](../main/63-countable-test.zh-CN.md)。本篇中的 $\lambda$ 不再是临界点。保留两项条件：

1. $\delta<\lambda$，$\delta$ 是 proto-Berkeley，$\lambda$ 封闭。
2. $e:V_{\lambda+1}\to V_{L+1}$ 初等，$L=e(\lambda)>\lambda$，$L$ 封闭，$e(\delta)=\delta$。

取 $\lambda$ 为种子的超滤

$$
D=\{A\subseteq\lambda:\lambda\in e(A)\}.
$$

设 $d(\alpha)$ 是函数 $\lambda\to\alpha$ 模 $D$ 后的自然序商的序型。$d(\alpha)$ 定义到 $\alpha\le\delta$。这些序商通过 $[f]\mapsto e(f)(\lambda)$ 保序嵌入 $e(\alpha)$，故真为良序，不需无选择情形的一般 Łoś 定理。

## 63.1　真缺口定理

有某个 $k<\delta$ 满足

$$
k\le d(k)< e(k).
$$

更强地说，不能在 $V_L$ 内只凭 $\delta,\lambda,D$ 唯一定义出 $e\restriction\delta$。若 $e$ 还固定了某个 $a\in V_\lambda$，则连允许额外参数 $a$ 也不行。

与临界点情形一样，对 $\beta<L$ 取 $D_\beta=\{A\subseteq\lambda:\beta\in e(A)\}$，作可数递归

$$
\beta_0=\lambda,\qquad \beta_{n+1}=\rho_\lambda(D_{\beta_n}),
$$

其中 $\rho_\lambda$ 是主线所用序数函数商上的局部 Ketonen 秩。每个 $D_\beta$ 都符合秩定义，证明只需相应的商嵌入 $L$，不需 $\lambda$ 是临界点。

令 $Z$ 为满足下列条件的 $t:V_\lambda\to V_\lambda$ 的集合。

* $t$ 初等，临界点小于 $\delta$，固定 $\delta$，有额外参数时还固定 $a$。
* 对一切 $n<\omega$，$\operatorname{Fix}_\lambda(t)\in D_{\beta_n}$。

$\delta$ 的 proto-Berkeley 性给出一张足够高、临界点小于 $\delta$ 的自图，固定 $\delta,\lambda,a$ 和整列超滤。具体可用[主线第 64 篇第三节](../main/64-two-berkeley.zh-CN.md)的传递集编码。由[反对角着色](../main/63-countable-test.zh-CN.md)，限制到 $V_\lambda$ 就是 $Z$ 的一个成员。

取 $t\in Z$ 使 $k=\operatorname{crit}(t)$ 最小，令 $p=e(t)$。与主线相同，$p:V_L\to V_L$ 初等，固定 $\delta,\lambda,a$ 和整列超滤，因而固定 $Z$ 及 $k$。但是这次 $p$ **不一定**延伸 $t$。正确的式子为

$$
p(e(k))=e(t(k))>e(k).
$$

所以 $e(k)$ 不能由 $k$ 和 $p$ 的不动参数唯一定义。另一方面 $d(k)$ 正可由 $k,D,\lambda$ 定义，所以 $d(k)\ne e(k)$。常值函数给出 $k\le d(k)$，开头的保序嵌入给出 $d(k)\le e(k)$，合起来便是结论。

## 63.2　残余的保序映射

令

$$
S=\{e(f)(\lambda): f:\lambda\to\delta\}.
$$

它在 $\delta$ 中，包含 $e[\delta]$，因此序型恰是 $\delta$。由于 $S\cap e(k)$ 正好是取值在 $k$ 内的函数商的像，序型是 $d(k)$，所以 $S\ne\delta$。这里若 $e(f)(\lambda)<e(k)$，便有 $D$ 几乎处处 $f(\xi)<k$，在例外点改填零即可。

令 $\pi:\delta\to S$ 为唯一的保序枚举，则

$$
e(\alpha)=\pi(d(\alpha))\quad(\alpha<\delta).
$$

对零序数相应的商为空。$\pi$ 必定非恒等。第一个没有被 $S$ 命中的序数在 $[\operatorname{crit}(e),d(k)]$ 内。

设 $A$ 是 $\delta$ 上的任一有限关系且 $e(A)=A$，结构还带自然序。则 $S$ 是这个结构的初等子结构。对用 $e(f_i)(\lambda)$ 作参数的存在式，在原结构上取以 $f_i(\xi)$ 作参数时的最小见证，若没有则填零。将函数沿 $e$ 搬运并在 $\lambda$ 处求值，便给出 $S$ 中的见证。

这个结论给出了[跳跃候选](61-discontinuity.zh-CN.md)的一条必要限制。即便在 $\lambda$ 上获得了超滤，低处整张作用也不能全部由该超滤的序数商解释。它没有排除有真缺口的跳跃。
