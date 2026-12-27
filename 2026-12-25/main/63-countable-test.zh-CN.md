# 63　一次向外移动就禁止在原高度接受任意参数

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

**新结论。** 在 ZF 中，若 $h$ 是一张足够高的初等嵌入的临界点，便能构造 $h$ 上一列可数多个超滤，使得在 $h$ 处不可能以更小的临界点同时保留它们。向外图只要覆盖 $V_{h+1}$。[第 53 篇](53-down-to-p2.zh-CN.md)的两条局部假设已经矛盾。新论证来自[同组的可数列构造](../obstructions/20-countable-obstruction.zh-CN.md)，这里独立证明一个低秩版本。

全文不用选择公理、相依选择，也不从可数完备推出超幂良基。

## 一　陈述

设 $e:V_{h+1}\to V_{L+1}$ 初等，临界点为 $h$，故 $e(h)=L>h$。对每个 $\beta<L$，令

$$
D_\beta=\{A\subseteq h:\beta\in e(A)\}.
$$

它是 $h$ 上的超滤，主超滤也允许。对 $V_h$ 的初等自图 $t$ 记 $\mathrm{Fix}(t)=\{\xi<h:t(\xi)=\xi\}$。

**定理。** 存在 $\beta_n<L$，$n<\omega$，$\beta_0=h$，使得

$$
\boxed{\quad
\text{任一非平凡初等 }t:V_h\to V_h,\qquad
\exists n<\omega\quad\mathrm{Fix}(t)\notin D_{\beta_n}.
\quad}
$$

换言之，可数个预先确定的序数就足以检测所有这些图在搬运后是否平凡。

$h,L$ 都是[封闭高度](00-baseline.zh-CN.md)。$h$ 不可能是后继，有限序数和 $\omega$ 也不能是临界点。按秩归纳，$e$ 固定 $V_h$ 的每一项。若从 $V_\rho$ 的子集到 $h$ 有共尾函数，$\rho<h$，则其图能编码在 $V_{h+1}$。定义域逐点固定，每个值也都逐点固定，故像函数不能在 $L$ 共尾。此论证包括序数域情形。两边能正确判断上述封闭性，故由初等性 $L$ 也封闭。

## 二　只比较取值小于 $h$ 的函数

比较方法受 Goldberg 的 [Measurable cardinals and choiceless axioms，定理 4.2 与引理 4.6](https://arxiv.org/pdf/2106.05916#page=17) 启发。这里重做局部比较，不用 $V_L$ 对全宇宙的超滤秩计算正确。

对 $\alpha\le h$，令 $\mathcal W_\alpha$ 为所有使 $({}^\alpha h/D,<_{D})$ 良序的 $\alpha$ 上超滤 $D$。每个 $D_\beta$ 属于 $\mathcal W_h$，因为 $[f]\mapsto e(f)(\beta)$ 是到序数的保序单射。为免记号混淆，下面的 $D_\beta$ 始终指由 $\beta$ 给出的 $h$ 上超滤。

若 $\alpha<h$，每个这样的商序型都至多为 $h$。事实上，每个函数都有上界 $\zeta<h$。在其等价类以下的所有类都有值小于同一界的代表，把越界值改成零即可。这些有界函数属于某一 $V_\rho$，$\rho<h$，不能部分满射到 $h$。故每个类的位置严格小于 $h$。

在 $\mathcal W_\alpha$ 上写 $D\lhd E$，若有一族 $w_\xi$，在 $E$ 几乎处处 $w_\xi\in\mathcal W_\xi$，且

$$
A\in D\ \Longleftrightarrow\
\{\xi<\alpha:A\cap\xi\in w_\xi\}\in E .
$$

无效点均可填空。这样的求和保留 $\mathcal W_\alpha$。所得显然是超滤。把 $f:\alpha\to h$ 送到函数

$$
\xi\longmapsto \text{局部商中 }[f\restriction\xi]_{w_\xi}\text{ 的序号}
$$

在无效点填零。因为 $\xi<h$，序号小于 $h$。两函数的新值在 $E$ 下比较，恰好是原函数在所求和的超滤下比较，故后者的商也良序。

**良基性。** 对 $\alpha$ 归纳。记低处已得的关系秩为 $\rho_\xi$。因 $\xi<h$，$\mathcal W_\xi$ 和该层关系属于 $V_h$，关系秩在 $V_h$ 内可算，故取值小于 $h$。固定 $E$。给每个 $D\lhd E$ 在其所有表示中取

$$
[\xi\mapsto\rho_\xi(w_\xi)]_E
$$

的最小可能序号作临时秩，同样在无效处填零。

若 $C\lhd D\lhd E$，取一次达到最小序号的 $D$ 的表示 $w$，再取任一 $C$ 经 $D$ 的表示 $v$。在 $E$ 几乎处处，$v\restriction\xi$ 在 $w_\xi$ 几乎处处有效。把它按 $w_\xi$ 求和得 $u_\xi$，上一段保证 $u_\xi\in\mathcal W_\xi$，且 $u_\xi\lhd w_\xi$。直接代入两次定义可知 $u$ 是 $C$ 经 $E$ 的表示。故 $C\lhd E$ 且其临时秩严格低于 $D$。任一非空子集若没有极小元，先取其中一个 $E$，再在它以下的成员中取临时秩最小者即可矛盾。

因此定义出 $\rho=\rho_h$。所有定义和证明均可在 $V_L$ 内完成。这里的秩是关于一个具体集合上的良基关系，$V_L$ 是 ZF 模型，给出真实的秩函数，值全都小于 $L$。它在 $V_L$ 中只用 $h$ 即可定义。

## 三　每个超滤只要用一个序数保护

设 $p:V_L\to V_L$ 初等且 $p(h)=h$。若 $D\in\mathcal W_h$ 且 $p(D)\ne D$，则

$$
D\lhd p(D),\qquad \rho(D)<p(\rho(D)).
$$

事实上 $M=\{\xi<h:p(\xi)>\xi\}\in p(D)$。否则每个 $A\subseteq h$ 和 $p(A)$ 在 $p(D)$ 下等值，故 $A\in D$ 当且仅当 $A\in p(D)$，矛盾。

在每个 $\xi\in M$ 上取

$$
w_\xi=\{A\subseteq\xi:\xi\in p(A)\}.
$$

这是 $\xi$ 上的超滤。函数商通过 $[f]\mapsto p(f)(\xi)$ 保序嵌入 $h$，故 $w_\xi\in\mathcal W_\xi$。又对 $A\subseteq h$，在 $M$ 上有 $A\cap\xi\in w_\xi$ 当且仅当 $\xi\in p(A)$，得到所需的表示。因为 $p$ 固定秩函数，就有严格不等式。

## 四　可数次递归封住所有缺口

按下式递归，完全没有选择步骤：

$$
\beta_0=h,\qquad \beta_{n+1}=\rho(D_{\beta_n}).
$$

令 $Z$ 为所有非平凡初等 $t:V_h\to V_h$ 中满足 $\mathrm{Fix}(t)\in D_{\beta_n}$ 对所有 $n$ 成立的图。它在 $V_L$ 中由 $h$ 与一列超滤定义。

假设 $t\in Z$。图 $t$ 是 $V_h$ 的一个子集，故可取 $p=e(t)$。由初等性 $p:V_L\to V_L$ 初等。这里对每个固定公式可先把初等性相对化到集合 $V_h$，然后沿 $e$ 搬运，不需要 $V_{h+1}$ 中有自己语言的真值谓词。且 $p\restriction V_h=t$。

由 $e(\mathrm{Fix}(t))=\mathrm{Fix}(p)$，$p$ 固定每个 $\beta_n$。特别地 $p(h)=h$，又 $p$ 固定每个 $\rho(D_{\beta_n})$，故第三节迫使它固定每个 $D_{\beta_n}$。它也固定整列，因为它固定自然数。于是

$$
p(Z)=Z.
$$

若 $Z$ 非空，取 $t\in Z$ 使 $\kappa=\operatorname{crit}(t)$ 最小。每张非平凡图都移动某个序数，否则按秩归纳逐点恒等。$p=e(t)$ 既然固定 $Z$，就必须固定由 $Z$ 定义的最小临界点 $\kappa$。但 $p(\kappa)=t(\kappa)>\kappa$。矛盾，故 $Z$ 为空。

## 五　其余高度不需测度的正规性

若 $q$ 是足够高秩段的初等自图，固定 $h$ 与该列超滤，临界点小于 $h$，则 $t=q\restriction V_h$ 非平凡。对其中任意一个超滤 $D$，由 $q(D)=D$ 可知 $\mathrm{Fix}(t)\in D$。为完整起见递归取 $A\subseteq h$ 使

$$
\xi\in A\ \Longleftrightarrow\ \xi\notin q(A\cap\xi).
$$

在 $t(\xi)>\xi$ 处，右边等价于 $\xi\notin q(A)$。若移动点集属于 $D$，则 $A,q(A)$ 在 $D$ 下真值相反，和 $q(D)=D$ 冲突。因此 $t\in Z$，已证不可能。秩段取 $V_{h+\omega}$ 绰绰有余。
