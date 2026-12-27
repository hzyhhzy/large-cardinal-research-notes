# 54　一张字典的反射和任意高的参数

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

本文只研究一个组合对象，不需要统一给每种染色选回答。背景为 ZF。关于封闭高度和比较尺度见[起点](00-baseline.zh-CN.md)。

## 一　组合条件

在一个封闭高度 $L$ 处，把 $V_L$ 的所有有限元组染成两色。字典的定义取自[第 12 篇第一节](12-colour.zh-CN.md)，不采用该篇第二节已经排除的条件。

每张表任选固定元数 $a<L$，输入 $L$ 中长度为 $a$ 的严格递增序列，输出 $V_L$ 的一个元素。所有表的输出覆盖 $V_L$。其中有一张一元表 $r$，按下标严格递增地列出封闭高度。每次同时查有限次表，把所有出现的下标一起改写，只要其相对大小和相等关系不变，输出的相等关系和输出元组的颜色也不变。

记 $D=\{\xi<L:r_\xi=\xi\}$。本篇新增的要求只有

$$
D\text{ 平稳，并且存在 }\lambda\in D\text{ 使 }D\cap\lambda\text{ 在 }\lambda\text{ 平稳。}
$$

可以要求每种染色各有这样的字典。下述下界其实只用给普通集合论的公式真值上色后得到的**一部**字典。

## 二　从一次平稳反射到任意远的目标

记 $\operatorname{Inc}(\delta)$ 为 $\delta$ 到自身的严格递增映射在复合下组成的幺半群。一套作用包含严格递增的封闭高度列 $(r_i)_{i<\delta}$ 及一组初等自嵌入 $J_f$，满足

$$
J_{\rm id}={\rm id},\quad J_fJ_g=J_{f\circ g},\quad
J_f(r_i)=r_{f(i)},\quad
\operatorname{crit}(J_f)=r_{\min\{i:f(i)\ne i\}}\quad(f\ne{\rm id}).
$$

$J_f$ 作用的秩段在各处明确指定。按[第 12 篇第三节](12-colour.zh-CN.md)，对公式真值使用字典，得到 $V_L$ 上的 $\operatorname{Inc}(L)$ 作用。反向见[第 15 篇](15-bounded-support.zh-CN.md)。以下也可直接假设有这样一套作用。

在[第 32 篇](32-range.zh-CN.md)的 $D(h,\theta)$ 中保留向外图 $e:V_{\theta+\omega}\to V_\eta$，$\operatorname{crit}(e)=h$，$H=e(h)>\theta+\omega$，将目标上那一行换为

* 在 $V_{e(\theta)}$ 上有 $\operatorname{Inc}(H)$ 的一套作用，首项为 $h$，不动下标集在 $H$ 平稳。
* 每个作用图逐点固定 $e[V_\theta]$。

记结果为 $D_{\rm inc}(h,\theta)$，对每个 $\theta>h+\omega$ 都成立则记为 $Y_{\rm inc}(h)$。下标平移 $s_i(\zeta)=\omega^i+\zeta$ 给出第 32 篇所需的行。因为 $i<t$ 时 $s_i s_t=s_t$，且每个不动下标 $i$ 是不可数初始序数，$\omega^i=i$，所以端点至少包括全部不动下标。

**定理。** 只用第一节的一次反射，就有

$$
V_L\models Y_{\rm inc}(r_i)\qquad\text{对每个 }i<L.
$$

特别地，$V_L$ 里这样的高度无界，外部所见的见证集还包含一个平稳子集。对每个 $i<L$，$V_{r_i}$ 也是满足存在这类高度的 ZF 模型。

**证明。** 每个 $V_{r_i}\prec V_L$。事实上，给定 $V_{r_i}$ 里的参数和在 $V_L$ 里存在的见证，选择首动下标为 $i$ 的递增映射，把 $i$ 送到足以使对应高度包含见证的下标。其作用图逐点固定 $V_{r_i}$，故存在判断由该图拉回到 $V_{r_i}$。这是 Tarski–Vaught 判据。

特别有 $V_\lambda\prec V_L$。设 $h=r_0$。若 $Y_{\rm inc}(h)$ 在 $V_L$ 中失败，可取一个 $\theta<\lambda$，使 $D_{\rm inc}(h,\theta)$ 在 $V_L$ 中失败。令 $t(\zeta)=\lambda+\zeta$，取

$$
e=J_t\restriction V_{\theta+\omega},\qquad
H=e(h)=r_\lambda=\lambda.
$$

因为 $\lambda$ 是封闭高度，所以 $\theta+\omega<\lambda$。把 $f\in\operatorname{Inc}(\lambda)$ 延长成 $\lambda$ 起恒等的 $\bar f\in\operatorname{Inc}(L)$。有 $\bar f t=t$，因而 $J_{\bar f}$ 逐点固定 $J_t[V_L]$，特别固定 $e(\theta)$。限制到 $V_{e(\theta)}$ 就得到所求作用。高度列是 $r\restriction\lambda$，不动下标集是 $D\cap\lambda$。整套数据有界于 $L$，在 $V_L$ 中可用，矛盾。

由 $V_L\models Y_{\rm inc}(r_0)$，用把 $0$ 送到 $i$ 的作用图即得每个 $r_i$ 处的结论。由已经证明的初等性还可将无参数的存在句传到 $V_{r_i}$。证毕。

## 三　怎样避免直接撞上已知反证

第一节的 $\lambda$ 是嵌入端点。这里没有另给任何保持整部字典、临界点为 $\lambda$ 的图。[第 47 篇](47-no-tower.zh-CN.md)排除了那种加强。作用中的 $J_f$ 一般不保持字典。

同样，绝不能把反射条件加强为 $D$ 属于由充分高的真实外图在 $L$ 处导出的测度，见[单行投影禁令](../obstructions/15-one-row-projection-no.zh-CN.md)。平稳与这种测度一律要分开。

这里还保留了一项风险。在高处也有 $i\mapsto i+1$ 对应的作用图，它移动全部不动下标。因此任何被它固定的 $H$ 上超滤都不能包含不动下标集，见[第 23 篇](23-shift-no.zh-CN.md)。目前没有从本篇前提推出这样的超滤，也没有证明这一组合条件相容。
