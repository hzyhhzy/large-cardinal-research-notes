# 121　让序数加法在第一层谓词上直接由复合实现

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[120](120-return.zh-CN.md)说明单色的一次低段回程并不加强两图吸收。本篇换一种要求。每张图都在原来的同一宇宙中作用，任意两个下标相加时只承诺在一层谓词上实现复合。相加时是否吞去左项，由序数加法本身决定。不同次序、不同结合方式均有检验内容。

下列为候选公理和条件定理，不含相容性结论。

## 1　规则

照[80](80-predicate-window.zh-CN.md)，取封闭高度 $\Lambda$。每给一个 $P\subseteq V_\Lambda$ 和一个闭无界集 $C\subseteq\Lambda$，都要有一族保持 $P$ 的初等自图

$$
u_\alpha:V_\Lambda\longrightarrow V_\Lambda,\qquad
0<\alpha\le H,\qquad
\operatorname{crit}(u_\alpha)=h\in C,\qquad
H=u_1(h).
$$

再写 $u_0=\mathrm{id}$。唯一的方程是

$$
\boxed{\quad
u_\alpha(u_\beta(A))=u_{\alpha+\beta}(A)
\qquad(A\subseteq V_h,\ \alpha+\beta\le H).
\quad}
\tag{1}
$$

把包括末项 $H$ 的版本记为 $A^+(\Lambda)$，不包括末项、把两个上界都改成严格小于的版本记为 $A^-(\Lambda)$。这是在 $\Lambda$ 以上量化集合，允许一张实际的有界表。$H$ 随见证而变，不在选见证前给它设下一个真低上界。

对任意有限分段 $\alpha=\alpha_0+\cdots+\alpha_{k-1}$，有

$$
u_\alpha(A)=u_{\alpha_0}\circ\cdots\circ u_{\alpha_{k-1}}(A).
$$

只须由右向左归并，始终在原来那个 $A$ 上使用 (1)。这没有把 (1) 用于任意高秩的输入。

## 2　可读出的低处结构

置 $s_\alpha=u_\alpha(h)$，特别 $s_0=h$，$s_1=H$。每个 $s_\alpha$ 都封闭，且

$$
u_\alpha(s_\beta)=s_{\alpha+\beta}.
$$

若 $\alpha<\gamma$，取非零的尾长 $\beta$ 使 $\gamma=\alpha+\beta$，便有 $s_\gamma=u_\alpha(s_\beta)>u_\alpha(h)=s_\alpha$。所以整列严格递增。$H$ 是封闭高度，故各有界初段中的有限序数和仍小于 $H$。

若 $\alpha<\gamma$，则

$$
u_\gamma(A)\cap V_{s_\alpha} = u_\alpha(A).
\tag{2}
$$

这是因为 $u_\beta(A)\cap V_h=A$。因此每个 $A$ 的整列像在这些指定位置上互为初段。

当 $\alpha<\omega^\xi$ 且 $\beta\ge\omega^\xi$ 时，$u_\alpha$ 固定 $u_\beta(A)$。于是

$$
\bigl(u_{\omega^\xi}:\xi<H\bigr)
$$

给出一列严格递增首像的吸收图，任意较小项固定任意较大项对每个低处谓词的像。整列比 $h$ 还长，且连同全部高图一起真实给出。只给这列吸收式还不能直接推出 (1)。例如

$$
u_1\bigl(u_\omega(u_1(A))\bigr)=u_\omega(u_1(A))
$$

也由 (1) 强制，因为 $1+(\omega+1)=\omega+1$。两图吸收式本身只要求在 $A\subseteq V_h$ 时 $u_1(u_\omega(A))=u_\omega(A)$，并不允许把 $u_1(A)$ 直接作为输入。

把 $u_\alpha$ 应用于 $u_\beta$ 的有界截段并取并得到 $w=u_\alpha\cdot u_\beta$，$\beta>0$。则 $w$ 的临界点是 $s_\alpha$，并且

$$
w(s_{\alpha+\gamma})=s_{\alpha+\beta+\gamma},\qquad
w(u_{\alpha+\gamma}(A))=u_{\alpha+\beta+\gamma}(A)
$$

只要有关下标合法。这是 $(a\cdot b)\circ a=a\circ b$ 及 (1)。故也取得了秩段中段的插入操作。

## 3　一层末项增加一个真正的低模型

**定理。** 任取 $A^+(\Lambda)$ 的一份回应，便有

$$
\boxed{\quad A^-(h),\qquad
 V_\Lambda\models\mathrm{ZF}+\text{“无界多个 }A^-\text{ 高度”。}\quad}
$$

外部的这批 $h$ 在 $\Lambda$ 中平稳。

取 $e=u_H$，$L=e(h)=s_H$。对每个 $\alpha<H$ 有 $\alpha+H=H$，故

$$
u_\alpha(L)=L,\qquad
u_\alpha(e(B))=e(B)\quad(B\subseteq V_h).
$$

这些图限制到真实 $V_L$ 后，仍有共同临界点 $h$，第一张的首像仍为 $H$，且满足整个严格版本 (1)。整个限制后的表以及检验初等性用到的真值关系都属于 $V_\Lambda$。

现给任意 $B\subseteq V_h$ 及闭无界 $D\subseteq h$。有 $h\in e(D)$。每张限制图都保持谓词 $e(B)$，故这份表在 $V_\Lambda$ 中解决 $A^-(L)$ 对 $e(B),e(D)$ 的特定问题。沿 $e$ 拉回即得 $A^-(h)$ 对 $B,D$ 的回应。整个 $A^-(h)$ 只用 $\Lambda$ 以下的有界秩，内外判断相同。这对每个 $B,D$ 成立，无需同时选择它们的回应。

同理，$A^-(\Lambda)$ 对每个实际临界点 $h$ 都给 $V_h$ 上的同类规则，将长度界改成包括 $h'$ 本身，其中 $h'$ 是在这份低处回应中新产生的公共临界点。证明是在原高处取末图 $e=u_{\omega^{h+1}}$，把 $\alpha\le h$ 的表放在它下方。因为 $h<H$ 且 $H$ 封闭，该末图在严格版本中已经给出。

## 4　先检查三个可能的误推

* 不能把 $s_\eta$ 在极限 $\eta$ 处定义成先前各项的上确界。这里的每个 $s_\eta$ 都封闭。例如 $\theta=\sup_n s_n$ 可数共尾且严格小于 $s_\omega$。从 $u_1,u_\omega$ 已可按 120 取得第一次迭代模型上的一层回程。
* 不能把下标加法的方程提升到全部高秩输入，甚至不能无条件提高到 $V_{h+2}$。取 $\alpha=1,\beta=\omega$ 就会要求 $u_1$ 固定 $u_\omega$ 搬运后的整个可数超滤测试，见 [80.4](80-predicate-window.zh-CN.md)。
* 不能取 $\alpha$ 遍历 $\Lambda$。由第 2 节严格递增，届时会得到一张首像在 $\Lambda$ 中无界的实际选取表，违反[第 104 篇](104-no-listed-rows.zh-CN.md)。这里 $A^+$ 的整张表的首像至多 $s_H<\Lambda$，而在 $V_{s_H}$ 中作出的严格行的长度是 $H<s_H$，首像也由正则性有界。

这三条未击中 (1)。仍须查它是否能迫使某张图在没有显式假设时保持足够多的高秩参数。
