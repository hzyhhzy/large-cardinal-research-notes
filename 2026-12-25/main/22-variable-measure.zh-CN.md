# 22　任意高的挑战可以整批下移

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

> 后续进展见[最短反证](../obstructions/06-absorption-no.zh-CN.md)和[总表](Early-guide.zh-CN.md)。第二层末图及依赖它的加强均已被排除。本文保留原始推导，独立引理须按其实际前提使用。

本篇起点 $A,\mathsf{ML}$ 用[第 23 篇修订](23-shift-no.zh-CN.md)的最终恒等版本。结论 $A_{\rm var}$ 在较小高度上仍允许**所有**重排，因为在较小高度之后补恒等即满足起点的限制。

把[任意关系版](19-open-rank.zh-CN.md)的量词次序改一下，得到 $A_{\rm var}(d)$。对每个 $\theta>d+\omega$ 和每个 $Z\subseteq V_\theta$，有一个含所有闭无界集的真滤子 $W$ 和一张表。它同时给每个 $P\subseteq V_d$ 一个作用

$$
I^P:\operatorname{Inc}(d)\longrightarrow
\operatorname{Elem}(V_\theta,\in,d,Z,P)
$$

及其封闭高度列 $s^P:d\to d$。恒等、复合、下标像、首动临界点的规则与第 19 篇相同。每个 $D_P=\{\alpha<d:s^P_\alpha=\alpha\}$ 都在 $W$ 中。本篇允许 $W$ 随 $\theta,Z$ 更换。低处输入仍须同时处理。由处理 $P\subseteq d$ 的规则，$W$ 自动为正规超滤。

**定理。** 如果 $A(H)$，则在原宇宙中已有测度一的 $d<H$ 满足 $A_{\rm var}(d)$。此外 $V_H$ 中平稳多个 $d$ 满足这个原则。仅假设[移动极限 $\mathsf{ML}(H)$](16-moving-limits.zh-CN.md)也能得到后一结论。

## 1　给定大列后，在每个不动位置同时取表

设 $T$ 是 $A(H)$ 给出的表，作用在 $V_\theta$ 上，保持 $H$ 和记号 $F$，其中 $F$ 是定义域 $H$ 的函数，值为 $V_\theta$ 的子集。这里说保持 $F$，允许把 $F$ 当作关系谓词，要求每张图把第 $t$ 个谓词的真值搬到第 $j(t)$ 个谓词的真值。以下也允许额外的高常元。$T$ 对每个 $P\subseteq V_H$ 同时给出作用和列，所有不动点集属于 $U$。

另取一个更高处的作用 $K$，固定 $T,F,H$ 和 $\theta$，其列记为 $r$，$D_K\in U$。给定任何 $\ell\in D_K$，作插入

$$
v=K_{\sigma_\ell},\qquad W_\ell=\{X\subseteq\ell:\ell\in v(X)\}.
$$

对每个 $P\subseteq V_\ell$，沿 $K$ 从 $\ell$ 把 $P$ 提升为 $\widehat P\subseteq V_H$，具体取并公式见[第 17 篇第 1 节](17-ml-to-colour.zh-CN.md)。从 $\ell$ 开始的尾部平移及插入均固定 $\widehat P$，所以也固定 $T(\widehat P)$、其列 $s$ 和 $D_s$。这些平移把 $\ell$ 送到 $r$ 的共尾尾段，故 $s[\ell]\subseteq\ell$。由于 $D_s$ 和列 $r$ 的值域都在 $U$ 中，沿平移拉回可知 $\ell\in D_s$。于是

$$
\ell\in v(D_s\cap\ell)=D_s\cap v(\ell),\qquad D_s\cap\ell\in W_\ell.
$$

将 $g\in\operatorname{Inc}(\ell)$ 在 $[\ell,H)$ 补成恒等，得到 $\bar g$。$T(\widehat P)_{\bar g}$ 固定 $s_\ell=\ell$，所以同时保持 $P=\widehat P\cap V_\ell$ 及 $F(\ell)$。让它仍作用在整个 $V_\theta$ 上，得到高度为 $\ell$、参数为 $F(\ell)$ 的所需表。这里 $g$ 可以在 $\ell$ 内无界地移动下标。没有要求 $K$ 逐点固定所有这些 $g$。

## 2　把任意一个高参数送回同一小高度

先固定 $\theta>H+\omega$。取一个作用 $L$，所在秩段高于 $\theta+\omega$，固定 $H,\theta$，列为 $a$，$D_L\in U$。设 $d=a_0$。这一选择完全先于 $Z\subseteq V_\theta$。给定任意 $Z$ 后，令

$$
F(t)=L_{t_t}(Z),\qquad t_t(\xi)=t+\xi .
$$

对这个 $F$ 取第 1 节的 $T,K$。高处新关系可以每次另选，固定的是 $U$。取 $\ell\in D_L\cap D_K$。第 1 节给出在 $\ell$ 处对 $F(\ell)$ 的表和测度。因为

$$
L_{t_\ell}(d)=\ell,\qquad L_{t_\ell}(Z)=F(\ell),
$$

沿 $L_{t_\ell}$ 拉回「存在一个测度和一张表」这一判断，就得到在 $d$ 处对 $Z$ 的见证。所有表和测度都可在 $\theta+\omega$ 以下编码，满足关系是集合满足关系，所以这一步真实有效。特别地，不是将每个 $L_{t_\ell}$ 的目标见证生硬取逆像。

由此对本次固定的 $\theta$，$d$ 能处理所有 $Z\subseteq V_\theta$。对每个 $i<H$ 沿 $L_{t_i}$ 再搬运这句全称判断，列 $a$ 的每个成员都有同样的能力。故对固定 $\theta$，可用高度构成 $U$ 中的集。

## 3　在原宇宙中同时处理任意高度

若 $d$ 在某个高度失败，则在所有更高处失败，因为可把原高度与谓词一起点名，再限制见证。对每个不满足 $A_{\rm var}$ 的封闭 $d<H$，取其最早失败高度。由替代公理，这些高度有共同的序数上界。把第 2 节的 $\theta$ 取在此界之上，即得

$$
\boxed{\{d<H:A_{\rm var}(d)\}\in U .}
$$

每个这样的 $d$ 在 $V_H$ 中仍满足限制后的原则，理由同第 19 篇。这里没有假定失败高度对应的坏谓词存在统一选择函数。

## 4　仅用固定的移动极限

仅有 $\mathsf{ML}(H)$ 时，仍可在 $M=V_{H+H}$ 做公式染色。第 1 节先把作用限制到 $V_H$，将 $T$ 作为低秩表保存。第 2 节的 $L$ 取在 $M$ 上。给定任一 $Z\in V_H$，$F(t)=L_{t_t}(Z)$ 是从 $H$ 到 $V_H$ 的函数，可编码成 $V_H$ 上的谓词。取相应 $T$，再以一次公式染色固定该表和 $F$。现在第 1 节在 $V_H$ 上工作，得到的图保持 $F(\ell)$ 这个集合常元，整张表均在 $M$ 内。沿 $L_{t_\ell}$ 拉回，得到对 $V_H$ 上任一指定常元 $Z$ 的结论。将 $\rho<H$ 和 $Z'\subseteq V_\rho$ 一起作为常元，便能限制到 $V_\rho$。因此

$$
\mathsf{ML}(H)\ \Longrightarrow\
\{d<H: V_H\models A_{\rm var}(d)\}\in U.
$$

## 5　缺口

测度 $W_\ell$ 来自 $K$，而 $K$ 是在看见 $F$ 后取得的。拉回得到的测度可以随 $Z$ 变化。若能对任意 $A(H)$ 在某个 $d<H$ 无条件消去这种依赖，第 3 节就会排除最小的 $A$ 高度，从而反证整个固定测度方案。现有证明没有这个结论。
