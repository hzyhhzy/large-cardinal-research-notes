# 129　只要求相容补全时，全部低处可编号的层仍可使用两式

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用[128](128-the-sharp-predicate-cutoff-for-the-two-equations.zh-CN.md)，现在取 $\eta<d^+$。在那一篇的规则中，仅把应用部分改成以下要求。

有一个包含所给族的初等自图集合，关于普通复合封闭，并带全运算 $\diamond$。每个 $f\diamond g$ 在[126 式 (1)](126-the-exact-domain-of-application.zh-CN.md) 有定义的每个点都必须与 $f\star g$ 一致。要求

$$
             (f\diamond g)\circ f=f\circ g,\qquad
       f\diamond(g\diamond h)=(f\diamond g)\diamond(f\diamond h).
$$

两式中的第二式使用 $\diamond$。图仍须对给定的任意额外谓词初等，临界点及首跳仍在 d 内计算。以下给的是条件等价，不是相容性证明。

**定理。** 这一版本对每个 $\eta<d^+$ 都与原 [07](../stronger-ranks/07-stationary-equations.md) 等价。尤其在 $\eta=d$，只要求相容补全与要求实际应用完整的结论不同。

## 一　用序数码给高处下标编号

只固定当前这一个 $\eta$，取 $I\subseteq d$ 及其上的一张良序 R，序型为 $\eta$，记坍缩为 $\pi:I\to\eta$。它们存在因为 $\eta<d^+$。不需要对所有这样的序型同时选取良序。

给定 $B\subseteq A_\eta^d$。将[119](119-finite-terms-over-the-common-cardinals.zh-CN.md) 的每个位置 i 换为编号 $\pi^{-1}(i)$，保留低参数和完整项语法。全部代码都在 $V_d$ 内。以标签合并 I、R 及所有求值在 B 中的合法码为一个谓词 D。由 119 第二节，项的原子比较只用低参数和位置的相对次序。因此整个 $(A_\eta^d,\in,B)$ 都可在 $(V_d,\in,D)$ 内解释。

记 E 为后者全部初等自图。对 $u\in E$，令

$$
       F_u=\pi\circ(u\restriction I)\circ\pi^{-1},\qquad
                            \widehat u=(u,F_u).
$$

由解释，$\widehat u$ 是所需的高处初等图。低处的普通复合与应用都对 E 封闭。应用这一点可直接看每个 $v\restriction V_\alpha$ 在有限参数组上保持展开语言的指定公式，沿 u 搬运后得到 $u(v\restriction V_\alpha)$ 上相同的结论。各像域覆盖 $V_d$。

## 二　补全

$u\mapsto\widehat u$ 保持复合，且由低分量可恢复 u。在它的像上定义

$$
                   \widehat u\diamond\widehat v=\widehat{u\cdot v}.
$$

两条运算恒等式由低处传来。再核对对实际限制的相容性。若 v 非平凡，则 $\widehat v$ 的低分量非平凡。[126](126-the-exact-domain-of-application.zh-CN.md) 给出实际应用的域为只用 $F_u[\eta]$ 中位置的项。在低处，两种图都等于 $u\cdot v$。在已用的位置上，

$$
                      F_{u\cdot v}F_u=F_u F_v
$$

由低处应用的普通复合等式得到。故两种图对整个域相同。若 v 为恒等，直接同为完整恒等图。

将原 07 对 D 给出的族沿此单射搬运。低处的首跳、共同临界点及 $V_{a+1}$ 上的第一式不变，第二式按定义成立。反向，任一上述补全必须在 $V_d$ 上与真实低应用相同，因为低秩段上的所有图已能代入 126 的公式。故只对低谓词使用此版本并限制到 $V_d$ 即得原 07。

## 三　大小边界

这里的证明依靠 $V_d$ 能给一整张下标序列编号。若有从 $V_d$ 的子集满射到某个序数 $\xi$，则对每个 $\alpha<d$，限制到 $V_\alpha$ 的值域序型小于 d。按 $\alpha$ 及该值域中的位置即可给 $\xi$ 编号，故 $\xi<d^+$。因此单靠这项编号不可能处理 $\eta\ge d^+$。这只是该证明的边界，尚未从中推出更高层的补全版本矛盾。

[127 第二节](127-the-maximal-family-closed-under-actual-application.zh-CN.md) 已表明通常不能在全部初等自图上同时补全。本篇使用的是随给定谓词确定的一个具体子族，未把其中的运算推广到所有图。
