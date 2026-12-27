# 5　输入只占一层，目标高度不设上界

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

> 后续进展见[最短反证](../obstructions/06-absorption-no.zh-CN.md)和[总表](Early-guide.zh-CN.md)。第二层末图及依赖它的加强均已被排除。本文保留原始推导，独立引理须按其实际前提使用。

## 原则 $G(h)$

设 $h$ 是[封闭高度](00-baseline.zh-CN.md)。对每个序数 $\theta>h+\omega$，有一个函数给每个 $P\subseteq V_h$ 指定以下数据。

* 严格递增的封闭高度 $(r_\alpha)_{\alpha\le h}$，$r_h=h$。每个位置另选高度 $\theta_\alpha>r_\alpha+\omega$，$\theta_h=\theta$，对 $\alpha<h$ 要求 $\theta_\alpha<h$。
* 对任意保末点的严格递增映射 $f:\alpha+1\to\beta+1$，$\alpha\le\beta\le h$，指定初等嵌入

$$
J_f:(V_{\theta_\alpha},\in,r_\alpha,P\cap V_{r_\alpha})
\longrightarrow(V_{\theta_\beta},\in,r_\beta,P\cap V_{r_\beta}).
$$

  要求 $J_f(r_\xi)=r_{f(\xi)}$ 对 $\xi\le\alpha$，非恒等时临界点正是首个被移动的下标对应的高度。恒等对应恒等，$J_gJ_f=J_{g\circ f}$。
* 在同一目标高度 $\theta$，各输入的 $\{\lambda<h:r_\lambda=\lambda\}$ 两两相交。

只在同一 $\theta$ 同时指定各输入的图。没有假设在全体序数上存在一个指定选择函数。这里虽有任意高的作用域，输入依然是一个 $V_h$ 的子集。把第二阶的任意集合 $A\subseteq\mathcal P(V_h)$ 当作必须同时处理的输入，会由[两层反证](04-collapse.zh-CN.md)直接排除。

## 无界目标为何比多加几层更有用

任何一个这样的图列，通过[序数平移和唯一末点映射](02-reindex.zh-CN.md)给出 UR 和精度 $\omega$ 的末图。该处只用 $P\subseteq V_h$。此外，对任意 $\theta$，都有临界点为 $d<h$ 的图 $V_{\bar\theta}\to V_\theta$，$\bar\theta<h$，将 $d$ 送到 $h$，并将 $P\cap V_d$ 送到 $P$。它还带有整套中间位置的相容图。

定义 $G_{<b}(r)$ 为同一规则，只要求 $r+\omega<\eta<b$ 的目标高度。给定 $r,b$，在高度超过 $b+\omega$ 的任意秩段中，此判断与外部相同。原因是所有涉及的图、函数、集合满足关系及集合大小的指定算子都能在各个 $\eta$ 上方有限多层内编码。高度和序数加法只用通常的集合递归。

**同时下界。** 若 $G(h)$，取 $\theta>h\cdot h+\omega$，并固定这一目标的图列。$V_\theta$ 正确看见 $G_{<h\cdot h}(h)$。沿第一位置的唯一末图反射，得

$$
V_{\theta_0}\models G_{<d\cdot d}(d),\qquad d=r_0,\qquad
d\cdot d+\omega<\theta_0<h .
$$

最后一个秩余量由在目标中存在相应序数运算及余量的见证反射得到。故结论在 $V_h$ 中成立。对任意 $\lambda\in D_P$，改用逐点固定 $\xi<\lambda$ 并把 $\lambda$ 送到 $h$ 的末点映射，同样得 $G_{<\lambda\cdot\lambda}(\lambda)$。这些 $\lambda$ 在 $h$ 上有测度一。因此

$$
\boxed{V_h\models\mathrm{ZF}+\text{有平稳多个 }r\text{ 满足 }G_{<r\cdot r}(r)}
$$

上式的「平稳多个」按外部满类解释，即这些 $r$ 对 $h$ 的每个闭无界子集都相交。普通一阶 $V_h$ 中至少有无界多个。$r\cdot r$ 可以同时换成给定的一批有共同上界、且在涉及的秩段内计算绝对的目标函数，只要选取足够高的 $\theta$。任意总的类函数都能在小秩段中正确计算这一点并未假设。

## 闭高度之间的强度比较

若 $h<H$ 为两个 $G$ 高度，则 $V_H\models\mathrm{ZF}+G(h)$。对 $\theta<H$ 选见证所需的秩仍在 $H$ 内，且没有高于 $H$ 的目标要在模型中检验。更一般地，若有一组这样的高度，在一个封闭高度 $H$ 内无界，$V_H$ 就满足有真类多个 $G$ 高度。此为附属比较，不把反复加「有两个」算成独立机制。

## 反证压力

* 不能要求所有高阶输入，任意高秩上的自图限制到 $V_{h+2}$ 后会给出被排除的 $S_2$。
* 最小 $G$ 高度不会仅因 $V_{\theta_0}$ 的局部反射自动得到反证。该秩段小于 $h$，在外部怀疑 $G(d)$ 的首个失败目标完全可能超过它。
* 若改成「对任意充分高且正确的目标，有源高度也任意正确并准确检验 $G(d)$」则最小性反证立即生效。此处专门保留 $\theta_0<h$ 的局部性。

本篇仅有条件下界。无相对一致性证明。仍需独立检查无限重排的额外约束。
