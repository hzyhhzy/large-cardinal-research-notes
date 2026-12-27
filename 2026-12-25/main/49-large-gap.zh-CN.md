# 49　单行的目标高度上被迫出现一个很大的缺口

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

本篇仍是[第 32 篇](32-range.zh-CN.md)无共同测度的条件推导。采用一份 $D(h,\theta)$，为避免截断问题取 $\theta>h+\omega\cdot6$。记 $e$ 为外图，$H=e(h)$，$K=(k_i)_{i<H}$ 为目标内吸收行，$S$ 为它的平稳端点集。所有 $k_i$ 逐点固定 $e[V_\theta]$。沿用[第 48 篇](48-normal-but-not-derived.zh-CN.md)。其中第二节至第四节的结论是只用有限秩余量的陈述，故沿 $e$ 对 $H$ 也成立。

## 一　给每个原子赋一个具体序型

以 $\mathcal A_r$ 表示 $r$ 上集中在封闭高度上的所有闭无界滤子原子所给出的正规测度。也就是说，$D\in\mathcal A_r$ 时有由封闭高度组成的平稳集 $T$，使

$$
D=\{B\subseteq r:T\setminus B\text{ 非平稳}\}.
$$

$T$ 称为一个代表，无须为所有 $D$ 同时选代表。$r$ 在本篇为 $h$ 或 $H$。

给 $r$ 上一个正规测度 $D$，定义

$$
o_r(D)=\operatorname{otp}({}^rr/D).
$$

$h$ 上的函数商由[小源引理](../obstructions/02-small-source.zh-CN.md)良序，$H$ 上的结论沿 $e$ 搬运。良序性只检查函数商的子集，判断绝对。各序型低于 $\Theta(\mathcal P(r))$。写

$$
\chi_r=\sup_{D\in\mathcal A_r}o_r(D).
$$

$\mathcal A_r$ 非空且可良序。若担心 $\chi_r$ 本身在某些截短的秩段中不存在，可以先用函数商、商之间的初段嵌入及其比较编码。下面取 $\theta$ 还高于 $\Theta(\mathcal P(h))+\omega\cdot6$，因而可直接使用 $\chi_h$ 以及 $e(\chi_h)=\chi_H$。

## 二　从下方平稳反射得到函数商严格比较

设 $D\in\mathcal A_r$ 由 $T$ 代表，$W$ 为 $r$ 上任一正规测度。假定 $W$ 几乎所有 $\alpha$ 是封闭高度，并满足三条。

1. $T\cap\alpha$ 在 $\alpha$ 平稳。
2. $\alpha$ 上的闭无界滤子是 $\alpha$ 完备的。
3. 在 $\alpha$ 上任何 $\alpha$ 完备真滤子 $F$ 下，$\alpha^\alpha/F$ 的严格比较良基。

则 $o_r(D)<o_r(W)$。在这样的 $\alpha$ 处取 $F_\alpha$ 为闭无界滤子在 $T\cap\alpha$ 上的限制，令 $\rho_\alpha(g)$ 为 $g:\alpha\to\alpha$ 在它的函数比较中的良基秩。所有这些秩加一的上确界 $c_\alpha$ 严格小于 $r$。因为给定的秩函数没有跳过低于这个高度的任何序数，而其定义域在 $r$ 下有界。非合格位置填零。

给定 $f:r\to r$，在合格且对 $f$ 封闭的点令 $g_f(\alpha)=\rho_\alpha(f\restriction\alpha)$，其余位置填零。若 $[f]_D<[f']_D$，取一份闭无界集 $C$ 使 $f<f'$ 在 $T\cap C$ 成立。在 $C$ 的极限点兼二函数的共同闭包点处，截段按 $F_\alpha$ 严格比较。相等时截段在商中相等。因此

$$
[f]_D\longmapsto[g_f]_W
$$

是到 $[c]_W$ 以前的保序单射，得到严格不等式。全程没有对各个 $\alpha$ 选择一张测度或一个平稳原子。

还有一个统一界。可把 $c_\alpha$ 取得与 $T$ 无关，对 $\alpha$ 上所有比较良基的真滤子和所有函数取这些秩加一的上确界。指标仍是 $r$ 下的有界秩集，所以 $c_\alpha<r$。以下采用这个统一版本。于是所有合乎上述假设的 $D$ 同时满足

$$
o_r(D)\le \operatorname{rank}_{W}([c]_W)<o_r(W).
$$

## 三　两次比较

先令 $r=h$，$U=\{A\subseteq h:h\in e(A)\}$。第二节的假设对 $W=U$ 与每个 $T$ 都成立。因为 $e(T)\cap h=T$ 在 $h$ 上平稳，第 48 篇给出闭无界滤子的完备性，小源引理用 $e$ 本身给出所有函数商的良基性。三项在目标高度的 $h$ 处都正确，对 $U$ 几乎所有 $\alpha$ 就都正确。故有

$$
\boxed{\chi_h<o_h(U)<\Theta(\mathcal P(h)).}
$$

再令 $r=H$，由第 48 篇在 $H$ 的结论取 $W\in\mathcal A_H$ 满足 $S\in W$。对每个 $D\in\mathcal A_h$ 及其代表 $T$，$e(T)$ 是 $e(D)$ 的代表。由于 $k_i$ 固定 $e(T)$，且 $e(T)\cap h=T$ 平稳，$e(T)$ 在每个 $b_i=k_i(h)$ 处平稳反射。关于 $h$ 的其余两项及封闭性也沿 $k_i$ 送到 $b_i$。所有这些性质只须在 $h$ 处再上有限层真秩检验。因此对 $W$ 几乎所有位置成立。由统一界得到

$$
\sup e[\chi_h]\le\operatorname{rank}_W([c]_W)<o_H(W).
$$

这里先对每个 $e(o_h(D))=o_H(e(D))$ 取界，再用定义中的上确界。

$o_h(D)$ 没有最大值，否则该最大值经 $e$ 搬运后仍是 $\mathcal A_H$ 的最大值，违反刚得出的严格比较。故在目标处也没有最大值。

## 四　缺口的大小与不动性

$k_i$ 逐点固定 $S$ 在 $i$ 以后的尾部，因而 $k_i(W)=W$。具体地，取 $W$ 的一个平稳代表 $B$。$B\cap S$ 在 $i$ 之后的尾部仍平稳且包含在 $B\cap k_i(B)$ 中。两个原子代表若有平稳交就给出同一超滤，否则取二者作相反判断的集合，会使这个交不平稳。因此 $W$ 及其序型 $\beta=o_H(W)$ 都被每个 $k_i$ 固定，且

$$
\boxed{\sup e[\chi_h]<\beta<e(\chi_h).}
$$

特别地

$$
\boxed{h<\operatorname{cf}(\chi_h)\le\chi_h<o_h(U)<\Theta(\mathcal P(h)).}
$$

假设有从某个 $\nu\le h$ 共尾映到 $\chi_h$ 的 $f$。考虑 $e(f)$ 中第一个严格超过 $\beta$ 的位置。这个位置由 $e(f),\beta$ 唯一定义，故被所有 $k_i$ 固定。它小于 $e(\nu)\le H$。但 $[h,H)$ 中没有一个共同不动点，因为 $k_i(h)$ 共尾于 $H$。故该位置是一个小于 $h$ 的 $\xi$，从而 $e(f)(\xi)=e(f(\xi))>\beta$，矛盾。

因此 $h$ 上不同的原子测度至少有 $h^+$ 个。这里没有假设为它们同时选出互不相交的平稳代表。事实上，仅为一列这样的测度逐个选出任意代表，就已经是一个需要额外证明的选择问题。
