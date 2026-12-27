# 56　多部字典和同一外图上的多套作用

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

本篇把[一部字典](54-single-dictionary.zh-CN.md)的反射和[分离表](../extensions/31-disjoint-rows.zh-CN.md)合在一起。关键在于往外搬运后，**每一行都能逐点固定同一个外图的整段像**。不同于先针对每个参数分别找一张表。所有候选均在 ZF 中，尚无相容性证明。

## 一　低处规则

在封闭高度 $L$ 上对每个 $\xi<L$ 给出[第 54 篇](54-single-dictionary.zh-CN.md)的作用 $J^\xi$，高度列 $r^\xi$，$D_\xi=\{i:r^\xi_i=i\}$。记 $d_\xi=r^\xi_0$。

1. $d_\xi>\xi$，各 $D_\xi$ 平稳。
2. 每个第 $\xi$ 行的作用图都保持先前所有行的联合记录。记录是一个谓词，含行号、高度列和[有界查表编码](15-bounded-support.zh-CN.md)。也可同时保持任意一个事先交给整张表的谓词。
3. 有 $\lambda\in D_0$，并且对每个 $\xi<\lambda$，$D_\xi\cap\lambda$ 在 $\lambda$ 平稳。

把这份表称为 $A$。较强的条件 $A^+$ 对**同一**个 $\lambda$ 再要求

> 对每个 $0<\xi<\lambda$，有 $s<\lambda$ 使第 $\xi$ 行对下标区间 $[s,\lambda)$ 内的任何递增改写均固定序数 $\lambda$。

在区间外取恒等。此项只涉及一段，不要求整行固定 $\lambda$。整行固定是不可能的，因为 $d_\xi<\lambda$ 且可被送到 $\lambda$ 以上。第零行无需加这项，因 $r^0_\lambda=\lambda$。

这可以用查表方式读。每一行改写最近输入的所有下标时，除了保住颜色，还要保住此前字典的查表关系。低处不同时给所有不同输入指定解答。

## 二　严格分开的两种结论

记 $\operatorname{Inc}_b(\delta)$ 为最终恒等的严格递增自映射。下文 $\mathcal I$ 取 $\operatorname{Inc}_b$ 或 $\operatorname{Inc}$。

定义 $Z_{\mathcal I}(h)$。对每个 $\theta>h+\omega$，存在

$$
e:V_{\theta+\omega}\longrightarrow V_\eta,\qquad
\operatorname{crit}(e)=h,\quad H=e(h)>\theta+\omega
$$

为初等嵌入，并在 $V_{e(\theta)}$ 上有 $H$ 行 $\mathcal I(H)$ 作用。$h$ 封闭，各行首项 $c_\xi>\xi$，$c_0=h$，各行不动下标集在 $H$ 平稳。每个作用图逐点固定 $e[V_\theta]$，并保持先前各行的联合记录。此时可用完整记录作为多元谓词，包含行号、下标映射以及作用图的自变量和值。$H$ 及各下标映射均属于 $V_{e(\theta)}$。

**定理。** 低处一份表即可，令 $h=d_0$，则

$$
A\ \Longrightarrow\ V_L\models Z_{\operatorname{Inc}_b}(h),
\qquad
A^+\ \Longrightarrow\ V_L\models Z_{\operatorname{Inc}}(h).
$$

每种情形均还给出 $V_h$ 中满足相应 $Z$ 的高度。第一式不使用 $A^+$。在 $V_H$ 上有界改写足以恢复所有改写，但 $V_{e(\theta)}$ 比 $V_H$ 高，故不将两式混同。

## 三　为什么一段有界改写自动固定反射点

固定一行，略去行号。对 $s<t<\lambda$，令 $q_{s,t}$ 在 $s$ 以前恒等，并将 $s+\zeta$ 送到 $t+\zeta$。再令 $p_s=q_{s,\lambda}$。由 $p_tq_{s,t}=p_s$，

$$
J_{p_s}(\lambda)=J_{p_t}(J_{q_{s,t}}(\lambda))\ \ge\ J_{p_t}(\lambda).
$$

序数不可能一直严格下降，故从某个 $s_*$ 起左边的值不随 $s$ 改变。由单射性，$s_*\le s<t<\lambda$ 时有 $J_{q_{s,t}}(\lambda)=\lambda$。若 $f$ 只改动 $[s,t)$，则 $f q_{s,t}=q_{s,t}$，从而 $J_f(\lambda)=\lambda$。这是[单行三角计算](../extensions/32-any-height.zh-CN.md)的下标版本。对在 $\lambda$ 中共尾地改动的 $f$，本证明给不出 $t<\lambda$。

## 四　把任意目标一次搬出去

由第一行的初等性有 $V_h\prec V_L$ 和 $V_\lambda\prec V_L$。若结论在 $V_L$ 中失败，选一个在 $V_L$ 中失败的 $\theta<\lambda$。同第 54 篇，取

$$
a=J^0_t,\quad t(\zeta)=\lambda+\zeta,\quad
e=a\restriction V_{\theta+\omega},\quad
\gamma=a(\theta),\quad e(h)=\lambda .
$$

新表的第零行就是旧表第零行把允许的 $\mathcal I(\lambda)$ 映射延长为 $\lambda$ 起恒等，作用限至 $V_\gamma$。这行逐点固定 $a[V_L]$。

令 $s_0=0$。依次对 $0<\xi<\lambda$ 取严格超过 $\theta+\omega,\xi$ 和所有较早 $s_\nu$ 的最小 $s_\xi<\lambda$，要求从 $s_\xi$ 开始的允许改写均固定 $\lambda$。上一节、$A^+$ 的相应假定和 $\lambda$ 的正则性保证递归可行。$s_\xi+\zeta$ 给出 $\lambda$ 到 $[s_\xi,\lambda)$ 的序同构。对 $f\in\mathcal I(\lambda)$ 令

$$
\widehat f(s_\xi+\zeta)=s_\xi+f(\zeta)\quad(\zeta<\lambda),
$$

区间外恒等。取 $J^\xi_{\widehat f}$ 限制至 $V_\gamma$。

先看全高度的 $u=J^\xi_{\widehat f}$。它固定 $\lambda$，保持第零行记录。因此对任意 $x\in V_L$ 都有

$$
u(a(x))=a(u(x)).
$$

此处 $t$ 作为全域函数未必在 $V_L$ 中，但对给出的 $x$ 只需从参数 $\lambda$ 定义一段足够长的 $t$，按第 15 篇读取 $a(x)$。非恒等时 $u$ 的临界点至少为 $r^\xi_{s_\xi}>\theta+\omega$，所以 $u$ 固定 $\gamma$ 且逐点固定 $a[V_\theta]$。这正是整段像的要求。

又因 $u$ 固定 $\xi$ 以下全部行号、各 $s_\nu$ 及 $\lambda,\gamma$，它保持那些行在 $V_\gamma$ 上的新作用记录。具体而言，单行的新记录由这几个参数和旧记录在 $V_L$ 中唯一确定。新记录是秩有界的集合，故每一行都被固定。之前联合记录的长度为 $\xi$，其各个坐标均固定，故联合记录也被固定。相对化到 $V_\gamma$ 即给出所求初等性。

新高度列为 $\zeta\mapsto r^\xi_{s_\xi+\zeta}$。由 $D_\xi\cap\lambda$ 无界，所有这些高度都小于 $\lambda$。该集内任一大于 $s_\xi$ 的成员 $\zeta$ 是不可数初始序数，有 $s_\xi+\zeta=\zeta$，所以不动下标集仍平稳。首项和复合规律都由原作用继承。全部新表在 $V_L$ 中是一个集合，矛盾。最后对无参数存在句用 $V_h\prec V_L$。

## 五　和旧结论的距离

只用 $Z_{\operatorname{Inc}_b}$，在每行取 $s_i(\zeta)=\omega^i+\zeta$ 给出吸收行，得到第 32 篇的 $Y$。这里 $s_i$ 在某个不可数初始序数之后恒等。对给定参数使用整表并沿 $e$ 拉回，还得到[任意高的分离表](../extensions/32-any-height.zh-CN.md)。早先只得到针对某个参数给表，这里所有源参数的像由同一张表同时固定。尚未证明这条区别本身给出严格一致性强度差距。

第 47 篇的反证要求后一行命中先前行的某个端点。这里先前各行对后行可读，故临界点及其所有像必须避开先前的端点。条件 3 要求的是各行在 $\lambda$ **以下**的反射。没有第二个 $D_\xi$ 可以包含 $\lambda$。
