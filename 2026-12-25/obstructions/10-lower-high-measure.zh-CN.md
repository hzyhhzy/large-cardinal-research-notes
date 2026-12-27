# 任意高回应的测度可以严格下移一次

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

在 ZF 中沿用[第 34 篇](../main/34-self-measure.zh-CN.md)的固定像原则。设 $Y^\circ(h,U)$ 表示所有目标的外图均可导出同一个 $U$。这不要求同时指定所有外图。若有原版 $Y^\circ(h)$，便能固定一个 $U$，因为候选测度只构成一个集合。

记 $A_{<\gamma}(a,M)$ 为下述有界断言。每给定 $a+\omega<\delta<\gamma$ 及 $P\subseteq V_\delta$，都有一行 $a$ 张 $(V_\delta,\in,a,P)$ 的初等自嵌入，公共临界点 $d<a$，同行吸收，端点集属于 $M$。令 $A(a,M)$ 表示对所有 $\gamma$ 都有此断言。这里每次都可重新挑行。举例来说，$A(h,U)$ 由 $Y^\circ(h,U)$ 直接给出。

写 $D\prec W$ 表示 $D,W$ 是同一高度 $a$ 上的正规测度且 $D=\Sigma_W F$，其中 $W$ 几乎处处的 $F_\alpha$ 是 $\alpha$ 上的正规测度，求和用[第 40 篇](../main/40-measure-chain.zh-CN.md)的截断定义。本篇只用这项表示和 $D\ne W$，不预设它在无选择条件下的良基性。

**定理。** 若 $Y^\circ(h,U)$，则存在 $D\prec U$ 使 $A(h,D)$。还可要求以下附加条件。对每个 $\gamma>h+\omega$，都有一张

$$
\ell:V_{\gamma+\omega}\to V_\nu,\qquad
\operatorname{crit}(\ell)=h,\qquad \ell(h)>\gamma+\omega
$$

导出 $D$，且另有一行逐点固定 $\ell[V_\gamma]$，其端点集平稳。即[第 32 篇](../main/32-range.zh-CN.md)的 $Y(h)$ 可固定为由 $D$ 导出。这里没有要求端点集属于 $\ell(D)$。

## 1. 两张外图

固定充分大的 $\gamma$，例如 $\gamma>h+\omega\cdot5$。取 $\theta>\gamma+\omega\cdot4$，使 $V_\theta$ 中已有一张以 $h$ 为临界点、导出 $U$、定义于 $V_{\gamma+\omega\cdot 2}$、把 $h$ 送到高于 $\gamma+\omega\cdot 2$ 的外图。只需一次 $Y^\circ(h,U)$ 的较小目标。

再取 $\theta$ 处的记录 $e,K$。写

$$
H=e(h),\qquad W=e(U),\qquad
\Gamma=e(\gamma),\qquad S=\{\alpha<H:k_\alpha(h)=\alpha\}\in W .
$$

所有 $k_i$ 都作用于 $V_{e(\theta)}$，固定 $\Gamma$ 和 $H$。把 $\theta$ 内那张较小外图沿 $e$ 搬运，得到

$$
E:V_{\Gamma+\omega\cdot 2}\to V_\zeta,\qquad
\operatorname{crit}(E)=H,\qquad E(H)>\Gamma+\omega\cdot 2 ,
$$

且 $E$ 导出 $W$。这一步用到了两次所用的 $U$ 相同。

## 2. 降测度而不丢失高目标

定义 $F_\alpha=k_\alpha(U)$，只需 $\alpha\in S$ 的值。每个 $F_\alpha$ 是 $\alpha$ 上的正规测度。注意 $A_{<\Gamma}(h,U)$ 在真实宇宙成立，由于各项见证只需要目标之上有限层，$V_{e(\theta)}$ 也认为它成立。沿每张 $k_\alpha$ 搬运，得到

$$
\forall\alpha\in S\qquad A_{<\Gamma}(\alpha,F_\alpha).
$$

这些有界断言及 $F,S$ 都在 $V_{\Gamma+\omega\cdot 2}$ 内正确。由于 $H\in E(S)$，沿 $E$ 搬运得

$$
A_{<E(\Gamma)}(H,D_*),\qquad D_*=E(F)(H).
$$

对任意 $X\subseteq H$，$E(X)\cap H=X$，故

$$
X\in D_* \quad\Longleftrightarrow\quad
\{\alpha\in S:X\cap\alpha\in F_\alpha\}\in W .
$$

因此 $D_*=\Sigma_W F$。按对角定义 $X$，令 $\alpha\in X$ 当且仅当 $X\cap\alpha\notin F_\alpha$，立即得 $D_*\ne W$。所有这些推导都不要求在任意不空的高阶集合族中作选择。

## 3. 下移后的测度也有一张足够高的外图

对于 $\alpha\in S$、$\alpha<t<H$，直接在 $V_{e(\theta)}$ 内形成应用图

$$
H_{\alpha,t}=k_\alpha(k_t\restriction V_{\Gamma+\omega}).
$$

它在 $V_{\Gamma+\omega}$ 上初等，临界点为 $\alpha$，将 $\alpha$ 送到 $k_t(h)$，导出 $F_\alpha$。这里使用第 32 篇的计算，原行每一张图在 $h$ 导出的测度是 $U$。固定 $\alpha$ 时，$H_{\alpha,t}$ 之间满足同行吸收。

取 $K'$ 为所有 $k_i$ 在 $V_{\Gamma+\omega}$ 的限制。$K'$、上述应用图组成的阵列及有界验证均属于 $V_{\Gamma+\omega\cdot 2}$。沿 $E$ 搬运，得到 $E(K')$ 和相应的阵列。记后一阵列的第 $H$ 行为 $(J_t)_{H<t<E(H)}$。其每张图的临界点为 $H$，且

$$
J_t(H)=E(K')_t(h)\ge t,\qquad J_t\text{ 导出 }E(F)(H)=D_*.
$$

其端点集恰为 $E(S)$ 去掉有界首段后的集合。

由 $N(H,W)$ 及 $S\in W$，[第 33 篇](../main/33-readout.zh-CN.md)给出 $W$ 几乎所有 $\rho\in S$ 都有 $S\cap\rho$ 平稳。这里的 $N(H,W)$ 沿 $e$ 从 $N(h,U)$ 得到。沿 $E$ 搬运反射断言，取 $\Gamma+\omega<t<E(H)$，满足 $t\in E(S)$ 且 $E(S)\cap t$ 平稳。

令 $\ell_*=J_t\restriction V_{\Gamma+\omega}$，目标为 $V_{J_t(\Gamma+\omega)}$。取 $i<t$ 时的 $J_{H+1+i}$，限制到 $V_{J_t(\Gamma)}$。同行吸收保证它们逐点固定 $\ell_*[V_\Gamma]$。因为 $t$ 是封闭高度，$H+1+i<t$，并且所有充分大的初始序数 $i<t$ 满足 $H+1+i=i$。这些初始序数含闭无界集，因而新端点集仍平稳。这里全部限制图和验证都在 $E$ 的目标秩段中，沿 $e$ 拉回时能够看见。

## 4. 拉回并固定一个前驱

到此 $e$ 的目标秩段确知，有 $D_*\prec W$，满足 $A_{<\Gamma}(H,D_*)$ 以及第三节的外图结论。沿 $e$ 拉回，得到 $D\prec U$，$A_{<\gamma}(h,D)$，并有一个以 $h$ 为临界点的外图，定义于 $V_{\gamma+\omega}$，把 $h$ 送到高于 $\gamma+\omega$，导出 $D$。

对每个 $\gamma$ 可有不同的 $D$。候选 $D$ 只有集合多个。如果每个都只能处理有界的 $\gamma$，对每个先取最小严格上界，再用替代和并集得到统一上界，矛盾。固定一个能处理无界多个 $\gamma$ 的 $D$，利用限制即可处理任意目标。定理得证。

## 5. 边界

第三节中 $J_t$ 的端点检验要求 $E(S)\cap t\in J_t(D_*)$。把原来的应用恒等式搬运过来，右侧为 $E(K')_t(U)$。因此这项检验恰好恢复了原行在第 $t$ 点的自身测度检验。平稳反射没有给出这个条件。希望得到带完整固定像和大端点条件的 $Y^\circ(h,D)$ 时，它仍须另证。

本篇也不从一张没有规定导出测度的外图推出结论。第二节必须知道 $H\in E(S)$，给 $k_i$ 点名 $E$ 只保证一个交换式，并不自动改变 $E$ 导出的测度。
