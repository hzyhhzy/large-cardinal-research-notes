# 60　把测试的上限整个拿掉

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

前两篇先筛平稳集，再允许对 $V_\lambda$ 的任意二阶测试。本篇换一个做法。无论在哪个高度考察参数，**所有问题都在同一个大宇宙里回答**。例如可以问小高度是否有到任意高处的外图，也可以问关于它的幂集迭代、结构覆盖、所有正规测度或另一个公理体系的问题。没有预先规定测试只走几次幂集。

为避免类真值的混用，全篇在普通 ZF 中取一个[封闭高度](00-baseline.zh-CN.md) $L$，把 $V_L$ 当作本篇的大宇宙。取 $V_L$ 的一阶集合论满足关系 $\mathrm{Tr}$，含公式代码与任意有限赋值，编码成 $V_L$ 的一个子集。它是外部的真实集合。满足关系不包含带 $\mathrm{Tr}$ 的公式。

## 一　定义

对 $\delta<L$ 及 $S\subseteq\delta$，称 $S$ **保留大宇宙判断**，记为 $E^L(\delta,S)$，如果对每个 $X\subseteq V_\delta$ 和每个普通一阶集合论公式 $\varphi$，

$$
V_L\models\varphi(\delta,X)\quad\Longrightarrow\quad
\exists\alpha\in S\quad V_L\models\varphi(\alpha,X\cap V_\alpha).
$$

本篇用到的 $S$ 只含封闭高度，多个任意谓词可按有限标签合并。可另命名 $V_\delta$ 中的有限个参数并要求所取 $\alpha$ 高过它们的秩，用单点谓词要求在截断后仍非空即可。

**候选。** 在 $L$ 上给一张[第 56 篇](56-many-dictionaries.zh-CN.md)的多行表，各行还须对带谓词 $\mathrm{Tr}$ 的结构初等。取 $D_\xi=\{i:r^\xi_i=i\}$。要求

$$
\exists\lambda\in D_0\quad\forall\xi<\lambda\quad
E^L(\lambda,D_\xi\cap\lambda).
$$

这是集合论中的一条存在公理。每行保留先前记录，依然没有行间命中。$\mathrm{Tr}$ 的作用是在大宇宙内部谈论所用的所有测试。允许公式本身量化到 $V_L$，但不让测试公式把真值谓词拿来检查它自己的真值。

## 二　压力测试为什么真有增强

例如设 $F$ 是由一个固定公式定义的高度运算，且对当前各高度有值并小于 $L$。则 $E^L$ 可以直接测试

$$
(V_{F(\delta)},\in,\delta,X)\models\psi.
$$

只要测试有意义即可。可以把 $F(\delta)$ 取为 $\delta+\delta$、下一个封闭高度、后面第 $\delta$ 个封闭高度，或一个用其他数学条件指定的唯一高度。反射后测试的是对应的 $F(\alpha)$。没有把排序编码成某个固定的有限逻辑阶数。

对普通二阶测试，把 $V_\delta$ 的子集全体当作量词域，就得到[第 59 篇](59-second-order-dictionaries.zh-CN.md)的 $E$。更重要的是「一张表的全部行都满足 $E$」也成了一个允许的测试，因为它只用若干个真实集合结构的满足关系。下节将用到这个区别。

## 三　新下界

在 $(V_L,\in,\mathrm{Tr})$ 中定义 $Z^L(h)$。使用[高处整表](56-many-dictionaries.zh-CN.md)的 $Z_{\operatorname{Inc}}(h)$，但在 $H=e(h)$ 处令每行不动下标集 $S$ 满足 $E^L(H,S)$。对高处的每一行只要求在其规定的集合结构中初等，不另要求它保持 $\mathrm{Tr}$。要求保持该谓词的是第一节低处整表的作用图。

**定理。** 令 $h=r^0_0$。候选推出

$$
(V_L,\in,\mathrm{Tr})\models Z^L(h).
$$

并且对每个 $i<L$，$r^0_i$ 也有此性质。特别地，

$$
\boxed{V_h\models\mathrm{ZF}+\exists x\,Z_{\rm all}(x).}
$$

**第一步，分割。** 枚举普通公式 $\varphi_i(v,X)$。$B^L_n(v,S)$ 表示 $E^L(v,S)$ 的前 $n$ 个测试。对固定 $n$，它是 $V_L$ 中一个不带 $\mathrm{Tr}$ 的普通公式，直接写有限合取

$$
\bigwedge_{i<n}\ \forall X\subseteq V_v\
(\varphi_i(v,X)\ \to\
\exists \alpha\in S\ \varphi_i(\alpha,X\cap V_\alpha)).
$$

所以[第 59 篇第二节](59-second-order-dictionaries.zh-CN.md)的分割逐字适用。每个合格的 $S$ 有一个由 $S,v,\mathrm{Tr}$ 规范得到的 $T$，使 $T,S\setminus T$ 都合格。这里集合 $T$ 本身属于 $V_L$，因为它是 $v$ 的子集。对合格的集合再交任一闭无界集仍然合格。

**第二步，保住最小高度。** 取第一节最小的 $\lambda$。它满足 $V_\lambda\prec V_L$，甚至带上 $\mathrm{Tr}$ 的截断仍然初等，这是[第 54 篇](54-single-dictionary.zh-CN.md)的见证搬运。对 $\xi>0$ 用分割所得的 $T$ 在 $\lambda$ 以下插空。任一新作用图 $u$ 固定一批仍满足 $E^L$ 的下标，且固定行号 $\xi$。

若 $u(\lambda)>\lambda$，记 $\mathcal D=(D_\nu\cap\lambda:\nu<\lambda)$。对 $X\subseteq V_\lambda$、任一真测试 $\varphi_i(\lambda,X)$ 和 $\eta<\lambda$，从上述固定点中选 $\alpha>\eta$ 同时保住该测试和普通公式

$$
\forall \nu<\lambda\quad B^L_{i+1}(\lambda,\mathcal D_\nu).
$$

联合谓词按行号和成员编码。反射后的第二个公式由 $u$ 搬运，得到对每个 $\nu<\alpha$ 都有 $B^L_{i+1}(\alpha,u(\mathcal D)_\nu\cap\alpha)$。取 $\nu=\eta$，在 $\alpha$ 以内再次反射 $\varphi_i$，就得到 $E^L(\lambda,u(\mathcal D)_\eta\cap\lambda)$。这个论证对所有 $\eta<\lambda$ 都成立。而 $\lambda\in u(\mathcal D)_0$，故和最小性的像冲突。最小性的语句里可以使用 $\mathrm{Tr}$，因为 $u$ 在带该谓词的结构中初等。

**第三步，搬运。** 现照[第 58 篇第四节](58-cuts.zh-CN.md)作整张高处表。定义失败目标时用 $\mathrm{Tr}$，仍可在 $V_\lambda$ 中取到失败参数。各个新行保留 $T$ 的尾段，故全部通过 $E^L$。依赖 $\mathrm{Tr}$ 的那些构造也由后行保持。由此得 $Z^L(h)$，再由第零行的初等性得到每个 $r^0_i$ 的断言。

## 四　不仅给出高处结论，还能给出上一整条公理的模型

令 $A_{59}(H)$ 表示第 59 篇第一节要求的整张低处表存在于高度 $H$。有更强的结论

$$
\boxed{
V_h\models \mathrm{ZF}+
\text{“有无界多个 }H\text{ 满足 }A_{59}(H)\text{”}.
}
$$

在 $V_L$ 中任意给一个界，取 $Z^L(h)$ 中超过此界的 $\theta$ 和相应表，$H=e(h)>\theta$。把表里的各图限制到 $V_H$。每张图都固定 $H$，故限制仍初等。以前的有界查表编码可以用原图记录和 $H$ 在原目标里定义，因而行间保持关系也保留下来。

设 $\mathcal S$ 是这张表的全部不动下标集的联合记录。$V_L$ 中以下是一个普通真句：

$$
\forall \xi<H\quad E(H,\mathcal S_\xi).
$$

把 $\mathcal S$ 编成 $V_H$ 的一个子集，应用 $E^L(H,\mathcal S_0)$，得到 $\lambda\in\mathcal S_0$，使每个 $\xi<\lambda$ 都有 $E(\lambda,\mathcal S_\xi\cap\lambda)$。这正补齐 $A_{59}(H)$ 所需的反射条件。因为界任意，$V_L$ 看到无界多个这样的 $H$。对这个普通集合论语句用 $V_h\prec V_L$ 即得方框。

此外，对原候选的 $h$，甚至有 $(V_h,\in,\mathrm{Tr}\cap V_h)$ 中存在满足相应 $Z^h$ 的高度。这里 $\mathrm{Tr}\cap V_h$ 恰为 $V_h$ 自身的普通真值关系，由 $V_h\prec V_L$ 保证。这没有在 $V_h$ 里重新造出要求原高处作用保持该真值谓词的低处初始表，故没有得出原理论的自反射。

## 五　当前边界

高处全体参数是对一个给定的大宇宙 $V_L$ 分别讨论，不能据此说在整个真实宇宙中也有一个满足同样语义的真类。上述两处模型下降给出条件强度比较。新候选的相容性和是否存在直接矛盾都还须单独研究。
