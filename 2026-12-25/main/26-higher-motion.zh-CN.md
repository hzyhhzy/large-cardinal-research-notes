# 26　从低处重排中抽出更高的初等作用

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

> 后续进展见[最短反证](../obstructions/06-absorption-no.zh-CN.md)和[总表](Early-guide.zh-CN.md)。第二层末图及依赖它的加强均已被排除。本文保留原始推导，独立引理须按其实际前提使用。

本篇说明[第 22 篇](22-variable-measure.zh-CN.md)下移后得到的全部重排还会在高于原列的位置产生作用。新作用忽略有界的下标改动，却对许多无界改动敏感。

## 1　测度需要的良基性

称 $d$ 上的超滤 $U$ 为良基超滤，若对每个序数 $\lambda$，序数函数 $\vphantom{\lambda}^d\lambda$ 模 $U$ 取商后的小于关系是良序。不把可数完备性当成这一性质。

在第 22 篇的 $A_{\rm var}(d)$ 中要求每次选择的测度都良基，记为 $A_{\rm var}^{\rm wf}(d)$。它仍允许每一张表使用**全部**严格增改写。

**补强第 22 篇。** 所有 $\ell<H$ 上的超滤合在一起是集合。对非良基者取第一个失败序数，统一取上界 $\tau$。第 22 篇第 2 节把 $\theta$ 选在 $\tau+\omega$ 以上。由 $K$ 在 $\ell$ 产生的 $W_\ell$ 在每个 $\lambda\le\tau$ 处都有良序函数商，因为

$$
[f]\longmapsto K_{\sigma_\ell}(f)(\ell)
$$

保序且单射。故它是真实良基的。把「对 $\lambda\le\tau$ 的检验」一并拉回时，先要求 $L$ 固定 $\tau$ 即可。再由失败高度的统一上界完成证明。

仅从 $\mathsf{ML}(H)$ 出发时，在 $V_H$ 内所需的良基性只测试 $\lambda<H$。同一张图直接完成所有这些测试，沿 $L$ 拉回时保持 $H$ 即可。因此

$$
\begin{aligned}
A(H)&\ \Longrightarrow\ \{d<H:A_{\rm var}^{\rm wf}(d)\}\in U,\\
\mathsf{ML}(H)&\ \Longrightarrow\ \{d<H:V_H\models A_{\rm var}^{\rm wf}(d)\}\in U .
\end{aligned}
$$

## 2　良基超滤的比较秩

本节采用 Goldberg 的 [Measurable cardinals and choiceless axioms](https://arxiv.org/pdf/2106.05916) 定理 4.2 及引理 4.6 的思路。为明确 ZF 中的前提，给出仅涉及超滤的证明。

记 $\mathcal U(d)$ 为 $d$ 上的全部良基超滤，包括主超滤。定义 $V\triangleleft W$ 表示有一列 $p_\alpha$，在 $W$ 几乎处处是 $\alpha$ 上的良基超滤，且

$$
X\in V\quad\Longleftrightarrow\quad
\{\alpha<d:X\cap\alpha\in p_\alpha\}\in W.
$$

无效处填空。这个定义比第 20 篇允许更多局部超滤。

**求和保良基。** 若 $W$ 和几乎处处的 $p_\alpha$ 良基，则上式定义的超滤也良基。对 $f:d\to\lambda$，将每个局部 $[f\upharpoonright\alpha]_{p_\alpha}$ 换为它在当地良序中的位置，无效处填零。所得序数函数模 $W$ 的比较与原来模 $V$ 的比较相同。局部序型有共同的序数上界，故这给出保序单射。

**比较良基。** 对 $d$ 归纳。固定 $W$。给 $V\triangleleft W$ 的一种表示 $p$ 指派局部秩函数 $\alpha\mapsto\rho_\alpha(p_\alpha)$ 模 $W$ 的位置，无效处填零。$\rho_\alpha$ 是归纳假设给出的秩，值有预先取好的统一上界。对所有表示取最小位置作为 $V$ 的临时秩。

若 $X\triangleleft V\triangleleft W$，取达到最小位置的 $p$，再取 $X$ 经 $V$ 的表示 $q$。在 $W$ 几乎处处，$q\upharpoonright\alpha$ 在 $p_\alpha$ 几乎处处有效。将它经 $p_\alpha$ 求和得到 $x_\alpha$。由上一段它良基，且 $x_\alpha\triangleleft p_\alpha$。代入两次定义可知 $X$ 正好经 $W$ 由 $x$ 表示。因此 $X$ 的临时秩严格小于 $V$ 的，也得到传递性。若非空集合没有极小元，先取其中一个 $W$，再在其下取临时秩最小的成员即矛盾。故存在整体秩函数 $\rho_d$。

**移动就升秩。** 在充分高的结构中点名 $d,\mathcal U(d),\rho_d$。若初等自嵌入 $j$ 保持这些对象，$W\in\mathcal U(d)$ 且 $j(W)\ne W$，则

$$
W\triangleleft j(W),\qquad \rho_d(W)<j(\rho_d(W)).
$$

第 24 篇第 1 节说明 $j$ 在 $j(W)$ 几乎所有 $\alpha<d$ 上移动 $\alpha$。在这些位置令

$$
p_\alpha=\{X\subseteq\alpha:\alpha\in j(X)\}.
$$

取结构高度超过第 1 节的所有相关失败序数，即知每个 $p_\alpha$ 良基。由 $j(X\cap\alpha)=j(X)\cap j(\alpha)$ 以及 $X\in W\iff j(X)\in j(W)$ 得到所需表示。

## 3　把改动起点推到无穷远

假设 $A_{\rm var}^{\rm wf}(d)$。令

$$
\Lambda_d=\sup\{\rho_d(W)+1:W\in\mathcal U(d)\}.
$$

取任意序数 $\theta>\max(\Lambda_d,d)$ 及其上的任意有限个有限元关系。把它们、$\theta,d,\Lambda_d,\mathcal U(d),\rho_d$ 都放进一个充分高的挑战中，取所得测度 $U$ 和任一条作用 $J$。以下均使用这**一条**作用。

对任意严格增 $f:d\to d$，记 $f_b$ 在 $b$ 以下恒等，在其余处等于 $f$。对任意序数 $\xi<\theta$，定义

$$
\overline J_f(\xi)=\text{当 } b\text{ 充分大时 }J_{f_b}(\xi)\text{ 的恒定值}.
$$

确有恒定值。由[第 25 篇](25-tail-fixed.zh-CN.md)选 $\xi$ 的有界支持界 $a$。对 $b\ge a$ 和任何在 $b$ 之上且满足 $f[c]\subseteq c$ 的闭包点 $c$，有

$$
f_b=f_c\circ q,\qquad q=(f_b\upharpoonright c)\ \cup\ (\mathrm{id}\upharpoonright[c,d)).
$$

而 $q$ 只改动 $[b,c)$，故 $J_q(\xi)=\xi$。对两个不同的 $b$ 取同一个更高闭包点即可。

对每个公式及其有限个序数参数都可取共同的 $b$，从 $J_{f_b}$ 得到 $\overline J_f$ 是给定带关系序数结构的初等自嵌入。若 $f,g$ 最终相同，所得图相同。又因 $(f\circ g)_b=f_b\circ g_b$，对 $\xi,\overline J_g(\xi)$ 等相关参数同时取足够大的 $b$ 即得

$$
\overline J_f\circ\overline J_g=\overline J_{f\circ g}.
$$

## 4　新图确实移动某个序数

若 $\{\alpha:f(\alpha)>\alpha\}\in U$，则在它与高度列不动点集的交上，去掉 $b$ 以前的点，$J_{f_b}$ 处处移动。由[第 23 篇](23-shift-no.zh-CN.md)，$J_{f_b}(U)\ne U$。于是

$$
\overline J_f(\rho_d(U))>\rho_d(U).
$$

另一方面 $J_{f_b}$ 固定 $d$ 和每个小于 $b$ 的序数。特别取 $f(i)=i+1$。其极限图的最小移动序数 $\kappa$ 满足

$$
\boxed{d<\kappa\le\rho_d(U)<\Lambda_d.}
$$

这样对任意高的带关系序数结构，都获得一张临界点在同一固定区间内的非平凡初等自图。甚至可以预先要求固定任意给定的 $V_d$ 编号的一批序数，只须把编号函数作为常元加入原挑战。对每个固定的编号，最终所有图都固定它和相应的值。若 $\zeta<d^+$，取 $d$ 到 $\zeta$ 的满射作参数，可把 $\kappa$ 推到不小于 $\zeta$。故 $\Lambda_d\ge d^+$。

## 5　不能擅自扩大作用域

上面的极限还适用于任意被整套原图保持的结构，只要其中每个元素的像最终恒定。例如可以同时加入序数和指定序数上的良基超滤作为两类对象，用第 25 篇和共同闭包点证明其像稳定。它也适用于有固定枚举的良序结构。

对一个任意的 $X\subseteq d$，截断逐渐相同不等于 $J_{f_b}(X)$ 作为集合最终恒定。事实上若每个这样的 $X$ 都最终恒定，则极限在它们上全为恒等，与 $U$ 被移动、两类结构中保留成员关系冲突。因此本篇并未给出 $V_\theta$ 本身的高临界点自嵌入。
