# 可变见证高度与第一处不能反射的公式

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这是[首个无界像](escaping-history.zh-CN.md)的一种变化。它给出了一个明确的定义复杂度障碍。

## 1. 候选公式

$A$ 为不可数正则极限基数，$V_A\models\mathsf{ZF}$，且 $t:V_A\to V_A$ 为临界点 $\mu$ 的初等自图。给定固定极限高度 $L>\mu$。在 $V_A$ 内按以下固定一阶公式递归。给定长度 $\alpha$ 的记录 $B$，称 $(\gamma,s)$ 为 $x$ 的候选，若

1. $\gamma$ 是严格高于 $\alpha+\omega,L+\omega$ 的极限序数，$B\in V_\gamma$。
2. $s:V_\gamma\to V_\gamma$ 初等，$\operatorname{crit}(s)=x<L$，$s(L)=L$。
3. $s(B)\restriction\alpha=B$。

可另要求 $\gamma$ 为指定集合的成员，这里先不加此条件。令 $H(\alpha)$ 包含当 $B=H\restriction\alpha$ 时所有可能的 $x$，即集合 $C_\alpha$，并对每个 $x\in C_\alpha$ 记录最小的相应高度 $w(\alpha,x)$。由于每一步都是通常的集合结构真值判断与最小序数选择，存在惟一递归。$H$ 在 $V_A$ 内只是由 $L$ 定义的类，每个有界截段在 $V_A$ 内。

$t$ 因此满足

$$
t(H\restriction\alpha)=H\restriction t(\alpha).
$$

任给 $\alpha$，都可取充分高的 $t$ 固定极限序数 $\gamma<A$。这用 $A$ 正则。则 $t\restriction V_\gamma$ 见证 $\mu\in C_\alpha$。不要求 $C_\alpha$ 递减，改记

$$
d(\alpha)=\min\left(\bigcap_{\xi\le\alpha} C_\xi\right).
$$

它非降且不超过 $\mu$，故最终恒等于一个 $c$。令 $\sigma$ 为首次达到 $c$ 的时刻。$c,\sigma$ 都是 $V_A$ 内从 $L$ 可定义的序数，所以 $c<\mu$。

## 2. 共同前段与内部计算

对任意大 $\alpha>\sigma$，可取 cp 为 $c$ 的候选 $(\gamma,s)$。沿用前稿的证明，令

$$
\delta_x=\min\{\xi:d(\xi)>x\}\quad(x<c).
$$

则 $s(\delta_x)=\delta_x$，$\sup_{x<c}\delta_x=\sigma$，$\operatorname{cf}(\sigma)=c$，$s[\sigma]\subseteq\sigma$，而 $s(\sigma)\ge\alpha$。因 $s(L)=L$，可推知 $\sigma>L$。同样由任意高的逃逸可推知 $\sigma$ 是极限基数。

**所有早期正见证都在 $\sigma$ 之下。** 给定 $\xi<\sigma$ 和 $x\in C_\xi$，有

$$
s(w(\xi,x))=w(s(\xi),s(x)).
$$

右边来自 $\sigma\times L$ 上一个集合函数，故统一小于某个 $\eta<A$。取 $\alpha>\eta$，因 $s(\sigma)\ge\alpha$，必有 $w(\xi,x)<\sigma$。更强的是，对每个 $\xi<\sigma$，$H\restriction\xi\in V_\sigma$，因为 $C_\xi$ 非空，任一正见证的定义域都要含有这个参数。

因此 $V_\sigma$ 在自己的定义域内可逐步正确计算 $H$。对给定截段，负结论自动向下绝对，正结论由上面的有界性和 $w+\omega<\sigma$ 转入。每个较低见证高度的全部图与满足关系都可在 $V_\sigma$ 内表示。对各个初段作外部归纳即可，不预先假设 $V_\sigma$ 满足替代。

由此 $V_\sigma$ 从 $L$ 可以定义 $c$，即其内部函数 $d$ 取值的上确界。它还可从 $L,c$ 定义共尾序列 $x\mapsto\delta_x$。所以 $V_\sigma$ 不满足对应的替代实例。每一张 $p=s\restriction V_\sigma$ 都是保 $\in$ 的共尾自图，且对每个 $\xi<\sigma$ 有 $p(H\restriction\xi)=H\restriction p(\xi)$。但它不可能对 $V_\sigma$ 完全初等，因为 $p(c)>c$。这里已经把障碍降到纯语言的一条具体定义。

## 3. 候选自身见到的第一处错误

固定一份 $(\gamma,s)$。在 $V_\gamma$ 内不要求能计算出全类 $H$，但它确实看到 $H\restriction\alpha$ 通过每一步递归检验。因为其中列举过的正见证高度均小于 $\gamma$，所有存在与不存在的判断都准确。在 $V_\gamma$ 中对这一断言用 $s$ 初等性，因此

$$
B'=s(H\restriction\alpha)
$$

也在 $V_\gamma$ 内通过逐步递归检验。它从 $\alpha$ 起可能与真 $H$ 不同。令

$$
\beta=s(\langle\delta_x:x<c\rangle)(c).
$$

原来 $\delta_x<\sigma$ 对所有 $x<c$ 都成立，故

$$
\alpha\le\beta<s(\sigma)<\gamma.
$$

$V_\gamma$ 中 $B'$ 给出的累计最小临界点在 $\beta$ 首次超过 $c$。所以它在 $\beta$ 判定不存在临界点为 $c$ 的候选。而 $s$ 自己确实是一个针对 $B'\restriction\beta$ 的候选。以下给出检验。首先 $B'\in V_\gamma$。其次

$$
s(B')\restriction s(\alpha)=B'
$$

由 $s(H\restriction\alpha)\restriction\alpha=H\restriction\alpha$ 沿 $s$ 再搬一次得到。因为 $\beta<s(\alpha)$，候选要求满足。

于是 $s$ 在外部给出一个存在见证，而 $V_\gamma$ 认为没有。特别地，若 $\gamma$ 下方存在一个被 $s$ 固定的极限高度 $\theta$，足够容纳 $B'\restriction\beta$，$L+\omega,\beta+\omega<\theta$，那么 $s\restriction V_\theta$ 就能修补该错误，矛盾。故这些 $\gamma$ 的共尾性必为 $\omega$。证明后半句时，从足够高的序数出发作 $s$ 的普通迭代，若其上确界低于 $\gamma$，就得到不动点。对于本来已经处处不动的情形，直接取更高的极限序数即可。注意若 $\gamma$ 并非 $\omega$ 倍加法封闭，起始点可选得更高，使得达到要求的极限高度确实存在。共尾性不可数时自动有这种余地。

若在第 1 节强行要求 $\gamma$ 正则，则后一段不再能用 $\theta$ 作候选。问题变成在 $\gamma$ 以下找到同样具有所选性质的不动高度。

## 4. 暂未闭合的两条路线

* 可以把候选要求加强为 $V_\gamma\prec V_A$。那样 $\sigma$ 会对纯公式的见证封闭，但新的候选判断又含这项完全初等性条件。在 $V_\sigma$ 内直接用完整外部真值会遇到真值不可定义障碍。应明确区别外部正确计算和内部一阶定义。
* 也可以要求较高候选对较低临界点的候选谓词初等。若只让它从 $x<c$ 的家族映回同一族，边界 $c$ 会被定义并固定。若映入目标中所有 $x<s(c)$ 的家族，则判定新候选时引用了自己的层，需要另找不循环的递归。
