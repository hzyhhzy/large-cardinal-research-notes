# 2　让重排下标本身产生吸收

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

**审计结果。此版本在 ZF 中矛盾。** 第 4 篇给出独立于重排细节的[两层反证](04-collapse.zh-CN.md)。保留本稿用于识别哪些自然规则越界，不把下文的条件推出算作可用的强度记录。

## 原则 $\mathcal D$

设 $h$ 是[封闭高度](00-baseline.zh-CN.md)。给每个 $A\in V_{h+h}$ 同时指定以下数据。不同输入的数据允许不同。$+$ 指序数加法。

* 一列严格递增的封闭高度 $(r_\alpha)_{\alpha\le h}$，其中 $r_h=h$。每个位置另有一个元素 $A_\alpha\in V_{r_\alpha+r_\alpha}$，$A_h=A$。
* 对每个严格递增且将末点送到末点的函数 $f:\alpha+1\to\beta+1$，$\alpha\le\beta\le h$，给出初等嵌入

$$
J_f:(V_{r_\alpha+r_\alpha},\in,A_\alpha)\longrightarrow
    (V_{r_\beta+r_\beta},\in,A_\beta).
$$

  这里 $A_\alpha$ 是常元。要求 $J_f(r_\xi)=r_{f(\xi)}$ 对 $\xi\le\alpha$ 成立。若 $f$ 不是恒等，临界点恰为 $r_{\min\{\xi:f(\xi)\ne\xi\}}$。
* 恒等对应恒等，连续做两次下标改写等于一次复合，即 $J_gJ_f=J_{g\circ f}$。各输入的集合 $D_A=\{\lambda<h:r^A_\lambda=\lambda\}$ 两两相交。

这是一个集合大小的要求。没有预先写入吸收行或末图。下文记录其最初的推导和第一轮反证检验。

## 端点的测度

取 $X\subseteq h$ 作常元。每个 $0<\xi<h$ 均有自重排 $f$ 把 $0$ 送到 $\xi$，如 $f(\eta)=\xi+\eta$ 对 $\eta<h$，并固定 $h$。因此 $D_X$ 整体落在 $X$ 或其补集一侧，取决于 $r^X_0\in X$。两两交点和[原正规性证明](../early/uniform-responses-obstruction.zh-CN.md)给出正规超滤

$$
U=\{X\subseteq h:\exists A\ D_A\subseteq X\}.
$$

为明确选择问题，$X\in U$ 时总可取指定的 $D_X\subseteq X$。将任意 $h$ 项序列 $(X_\xi)$ 作一个常元，若每项在 $U$ 中，则用 $D_{(X_\xi)}\cap D_{X_\xi}$ 的成员沿自重排拉回，知其 $r_0$ 属于每个 $\xi<r_0$ 的 $X_\xi$。自重排再把 $r_0$ 送到各端点，给出对角交封闭。编码一个指定序数能迫使 $r_0$ 超过它，因而该超滤包含全部尾段，进而包含闭无界滤子。

## 只用序数加法得到 UR 与末图

固定 $A=P\subseteq V_h$。设

$$
s_i(\eta)=\omega^i+\eta\quad(\eta<h),\qquad s_i(h)=h\qquad(i<h).
$$

这是严格递增的自重排。对 $i<t$，序数加法给出 $\omega^i+\omega^t=\omega^t$，故 $s_i\circ s_t=s_t$。令 $k_i=J_{s_i}\restriction V_h$。这些图的临界点同为 $d=r_0$，保持 $P$，且自动满足 $k_i k_t=k_t$。其跳跃为 $r_{\omega^i}$。$\{\lambda<h:\omega^\lambda=\lambda\}$ 是闭无界集，故新的终点集包含一个 $U$ 测度一集。各行两两相交。这里不能把每个下标统一加一后直接沿用旧交点。

唯一的末点映射 $u:1\to h+1$ 给出 $F=J_u$，满足 $J_{s_i}F=F$，因为 $s_i\circ u=u$。对任意 $X\subseteq V_d$，$F(X)\cap V_d=X$，所以

$$
F(X)\cap V_{r_{\omega^i}}
=J_{s_i}(F(X)\cap V_d)=k_i(X).
$$

限制到 $V_{d+\omega}$ 和 $V_{h+\omega}$ 给出[精度 $\omega$ 的末图](01-terminal.zh-CN.md)。实际上能同时保留整段 $V_{d+d}\to V_{h+h}$。因此

$$
\boxed{\mathcal D(h)\Longrightarrow
V_h\models\mathrm{ZF}+\exists r\,E_\omega(r).}
$$

最后一步用 $F$ 在 $V_{h+h}$ 中将 $E_\omega(h)$ 拉回 $d$。其绝对性来自 $E_\omega(h)$ 只需 $h+\omega$ 再加有限的编码余量，远低于 $h+h$。任意附加输入 $A$ 的图同样可以反射这个无附加参数的断言。

## 附带的内部结构

同一行只写下了某些左平移的吸收。此处还能在任意不相交区间上同时做保序改写。若两个自重排交换，对应的初等图也交换。若某个自重排逐点固定另一个的值域，它就吸收另一个。若 $p$ 为 $\alpha+1$ 到 $\beta+1$ 的末点映射，逐点固定 $\xi<\alpha$，则 $J_p$ 把 $r_\alpha$ 送到 $r_\beta$ 且临界点为 $r_\alpha$。这给出跨许多高度的图，不止共同的第一张末图。

## 第一轮排错

1. 如果要求所有自重排还固定整列 $(r_\alpha)$，首项就必须固定。这个版本立刻矛盾。原规则只给逐项的改写等式。
2. 若额外要求每个极限下标处都连续，则 $r_\omega=\sup_{n<\omega}r_n$ 的共尾度是 $\omega$，与封闭高度矛盾。即使只在 $\omega$ 处要求连续，也可取固定所有有限下标而移动 $\omega$ 的重排，初等性会固定这个上确界。原规则在小共尾度处必有间隙。
3. 只给定一个输入时不能据此把同高度的全部图装回原模型。尤其自重排的图通常要作为整个最高秩段上的关系处理，不是该秩段的元素。故不能仅凭截断图就断言出现了最小性矛盾。
4. 若还要求两张自重排图的像的交恰等于共同下标所生成的最小图像，会有另一种障碍。取 $f,g:\omega+1\to\omega+1$，在有限下标上分别取 $2n,2n+1$，均固定 $\omega$。两图下标的交只剩末点。但 $\lambda=\sup_{n<\omega}r_n$ 由两图都固定，因初等图连续搬运可数序列。它满足 $r_0\le\lambda<r_\omega$，所以不属于唯一末点图 $J_{0\to\omega}$ 的像。该图将 $r_0$ 送到 $r_\omega$，它的序数像避开整个半开区间。
