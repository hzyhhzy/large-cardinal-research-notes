# 52　把高处单行压到一个可数共尾的断点

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

这一结果来自[第 51 篇](51-low-code-exclusion.zh-CN.md)、[第 47 篇](47-no-tower.zh-CN.md)与[另一条反证](../extensions/39-rejection.zh-CN.md)。这里取的是**正规**测度。只用第 51 篇的三条假设，其中向外图记为 $e$，$L=e(h)$，$\gamma$ 处的定参自图用 $u$ 表示。特别地，一份目标足够高的[第 32 篇记录](32-range.zh-CN.md)就满足假设。

令

$$
X=V_{h+1},\qquad
\Omega=\sup\{o(D):D\in\mathcal M_h\},\qquad
B=\{e(f)(h): f:h\to V_h\}.
$$

$U$ 是 $e$ 直接导出的正规测度，$s=e(\vec s)(h)$ 是第 51 篇取得的一张 $\mathcal M_h$ 良序。$s\in B$。以 $\sigma$ 记首个不在 $B$ 中的序数。所有这几类对象的计算都在 $V_L$ 内正确。特别是 $\Omega\le\Theta(X)<L$。

**定理。** 在上述假设下，

$$
\boxed{\operatorname{cf}(\sigma)\ge h,\quad
B\cap\Omega=\sigma\le\pi(U)<o(U)<\Omega,\quad
\operatorname{cf}(\Omega)=\omega.}
$$

其中 $\sigma$ 的共尾性证明来自对小集合收集的改进。这是新原则的必要条件。不能将 $\Omega$ 在可定义性意义上的正则性当成宇宙中不可数共尾。

## 一　一个恰好截齐的初段

$X\subseteq B$ 且 $X\in B$，$h$ 及 $\Omega$ 均在 $B$，$B$ 对 $V_L$ 中参数已落在 $B$ 的唯一一阶定义封闭。若 $o(D)\in B$，则 $D\in B$。这是因为同秩层小于 $h$，从 $s$ 取该层的某个小于 $h$ 的下标即可。反过来 $D\in B$ 也给出 $o(D)\in B$。

因此 $o(D)$ 没有最大值，否则这个最大值可由 $h$ 定义，层里所有测度都在 $B$。对每个 $\eta<o(D)$ 取 $g:h\to h$，令其在商中的位置为 $\eta$。$g$ 的图属于 $X$，故从 $D,g$ 可将 $\eta$ 唯一定义出来。这将使 $o(U)$ 也在 $B$，违反第 51 篇。

同理，给定 $\xi\in B\cap\Omega$，取大于 $\xi$ 的最小实际秩值 $o(D)$。它属于 $B$，故从前面的计算可知直到 $\xi$ 的全部序数都属于 $B$。而 $\pi(U)\notin B$，所以

$$
B\cap\Omega=\sigma,\qquad
\mathcal M_h\cap B=\{D\in\mathcal M_h:o(D)<\sigma\}.
$$

还有 $\pi(D)\in B$ 与 $o(D)\in B$ 等价，理由是对 $\pi$ 同样有薄层界。

顺带给出一个不使用一般 Łoś 定理的初等性结论。对以 $X,\Omega,\mathcal M_h$ 为各论域、给出的有限元关系都属于 $B$ 的多类结构，将三个论域改为 $X,\sigma,\mathcal M_h\cap B$ 并限制相应关系，所得结构是原结构的初等子结构。对存在量词的见证，若是 $X$ 的成员则自动在 $B$ 内，若是序数或测度则按序数自然次序或 $s$ 取最早见证。该值在 $V_L$ 内由已有参数唯一确定，故在 $B$ 中。这是 Tarski–Vaught 判据。这里没有加上以 $\mathcal P(\Omega)$ 为论域的量词。

## 二　$\sigma$ 的外部共尾性

给定 $\nu<h$ 和任一序列 $(\beta_i:i<\nu)$，其中 $\beta_i<\sigma$。令

$$
C_i=\{f:h\to h:e(f)(h)=\beta_i\}.
$$

每个 $C_i$ 都非空。对这列集合使用[小范围收集](48-normal-but-not-derived.zh-CN.md)的论证。存在 $\rho<h$ 与部分函数 $t:V_\rho\rightharpoonup\bigcup_i C_i$，使值域遇到每个 $C_i$。在目标中用 $e[\bigcup_i C_i]$，它由 $V_{h+1}$ 的子集编号且命中所有 $e(C_i)$。这里只要 $e$ 的源高度超过 $h+\omega$ 并有相应的原列和目标秩余量。

令 $p(\alpha)$ 为部分函数 $x\mapsto t(x)(\alpha)$，定义域与 $t$ 相同。$p:h\to V_h$ 有效。事实上定义域在 $V_\rho$ 内有界，故对每个 $\alpha<h$ 输出的秩都低于 $h$。于是

$$
\operatorname{ran}(e(p)(h))=\{\beta_i:i<\nu\}\in B,
$$

因为 $t$ 的定义域逐点不动。若原列共尾于 $\sigma$，取上确界便得 $\sigma\in B$，矛盾。故 $\operatorname{cf}(\sigma)\ge h$。同一办法还可保留各位置的标记，得到短序列本身在 $B$ 内。

## 三　一个严格的有界性原则

若 $f\in B$ 是从 $X$ 子集到 $\Omega$ 的部分函数，则其每个值均在 $B\cap\Omega=\sigma$，所以值域有界。这也适用于在 $V_L$ 中由 $h,s$、任意有限个 $X$ 参数以及任意有限个小于 $\Omega$ 的序数参数定义的这类函数。若有反例，对固定的公式和 $X$ 参数取最早的坏序数参数元组。该元组在 $B$ 内，回到了前一句的情形。

对每个 $\eta<\Omega$，取 $s$ 中第一张满足 $o(D)>\eta$ 的测度。令 $\phi_\eta(g)$ 是 $g:h\to h$ 在该商内的位置，只保留低于 $\eta$ 的输出，输入作为 $X$ 的元素。于是

$$
\phi_\eta:X\rightharpoonup\eta
$$

满射，整列 $\phi$ 在 $B$ 中。因而在上述参数限制下，不能有一条定义得出的、长度小于 $\Omega$ 的共尾序列。否则用 $\phi$ 在两个坐标上先取输入下标再枚举相应前段，将 $X^2$ 编进 $X$ 就与有界性冲突。

## 四　若 $\Omega$ 不可数共尾，则产生矛盾

反设 $\operatorname{cf}(\Omega)>\omega$。沿用[第 47 篇第二节](47-no-tower.zh-CN.md)的合格集定义，把那里的 $\Lambda$ 换为 $\Omega$。对编码 $a\in X$，先按有界限制取并得到 $a^+:X\to X$，再要求 $C\subseteq\Omega$ 无界、对严格递增可数列的上确界封闭，而且

$$
C\cap\eta=\phi_\eta[a^+[X]]\quad(\eta\in C).
$$

给定 $a$ 至多有一个这样的集合，因为任意两个这样的集合用交替取下一点的方法得到无界交，并在每个共同点的下方完全相同。这里第一次用到了外部共尾性。

取固定 $h,s$ 的高处初等自图 $u$，临界点低于 $h$。它固定 $\Omega,\phi$。由 $u[h]$ 共尾于 $h$，$a=u\restriction V_h$ 可编码在 $X$ 中且 $a^+=u\restriction X$。$u[\Omega]$ 是合格集。对任一 $\beta<\Omega$，从每个有效编码 $a$ 取相应合格集中严格大于 $\beta$ 的首项。这个部分函数满足第三节的有界性。因此取所有这些值的上确界，得到一个严格高于 $\beta$ 又低于 $\Omega$ 的序数。重复可数次取上确界，就在各合格集的共同部分 $C_*$ 中找到高于 $\beta$ 的元素。这里第二次用到外部共尾性。定义合格集与共同部分只需在 $\Theta(X)$ 上方留出有限秩，$V_L$ 和 $u$ 所在结构的计算相同。

$C_*$ 是由 $h,s$ 定义的无界集。因此它的序型不能小于 $\Omega$，否则其递增枚举就违反第三节末尾的结论。于是它的序型为 $\Omega$。又 $u(C_*)=C_*$ 且 $C_*\subseteq u[\Omega]$，故 $u[C_*]=C_*$，这个保序自同构只能是恒等。再用 $C_*$ 的递增枚举得到 $u$ 在 $\Omega$ 以下恒等，和其临界点小于 $h$ 冲突。

所以 $\Omega$ 只能可数共尾。任何实际共尾的 $\omega$ 序列都不可能有第三节所述的低参数定义。这个障碍精确地落在从 $\sigma$ 到 $\Omega$ 之间，不能把 $\sigma$ 的共尾性照搬过去。

## 五　对更早的条件

高处单行并非必需。只要封闭高度 $h$ 上有一张长度 $h$ 的同临界点、跳跃严格增加的表，另有临界点为 $h$ 的足够高外图，以及第 51 篇所需的任意给定有限参数下的高处自图，全部推理就成立。因而，若另有理由能推出 $\operatorname{cf}(\Omega)>\omega$，就会排除比固定像单行更弱的原则。本篇没有假设选择公理，也没有在不可定义的全部序列上证明有界性。
