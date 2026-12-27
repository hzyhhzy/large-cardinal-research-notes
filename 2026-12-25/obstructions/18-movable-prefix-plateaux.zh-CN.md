# 18　任意延长的前缀与恰在边界结束的平台

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本文在[第 53 篇](../main/53-down-to-p2.zh-CN.md)的假设下工作。动机是绕开外部的 $\operatorname{cf}(\Omega)=\omega$。这里证明一种很窄的失败形态，尚未排除这种形态，不能把下文当作矛盾证明。

## 一　对候选图的递归筛选

取 $W=V_{\Omega+\omega}$，将 $h,\Omega$ 置为常元。候选图均为 $W$ 的初等自图，固定这两个常元，临界点小于 $h$。若取初等图的有限复合生成的幺半群，另准许恒等图。

对 $\xi\le\Omega$ 递归给定以下数据。已有 $b\restriction\xi$ 后，取 $Q_\xi$ 为所有候选 $p$，要求有

$$
d:p(\xi)\longrightarrow\Omega,\qquad d\restriction\xi=b\restriction\xi ,
$$

使 $p$ 从带 $b\restriction\xi$ 这个额外常元的结构初等地映入带 $d$ 的结构。等价地，直接要求

$$
p(b\restriction\xi)\restriction\xi=b\restriction\xi .
$$

这里函数图属于 $W$，故不必在递归中猜尚未确定的 $b_{p(i)}$。记 $G_\xi$ 为 $Q_\xi$ 生成的有限复合幺半群。令

$$
b_\xi=\min\{v<\Omega:\sup_{p\in G_\xi}p(v)=\Omega\}.
$$

**存在性。** 全部递归数据由 $h$ 定义，计算发生在 $W$ 以上有界的秩余量内，且均可在第 53 篇的 $V_L$ 和真高图的定义域中正确进行。若遇到首个没有最小值的 $\xi$，则该 $\xi$ 以及之前的数据都由 $h$ 定义。于是

$$
g(v)=\sup_{p\in G_\xi}(p(v)+1)
$$

处处小于 $\Omega$。由第 52 篇的有界性，可数次迭代的上确界也小于 $\Omega$。由 $\operatorname{cf}=\omega$ 的 $g$ 闭点组成的集合无界，序型必为 $\Omega$，详见[第 17 篇第二节](17-high-support-ideal.zh-CN.md)。真高图固定 $h$ 便保持该图表，限制至 $W$ 属于 $Q_\xi$，故逐点固定这个闭点集，矛盾。

取 $\eta<\xi$，因 $p(\eta)\ge\eta$，把 $p(b\restriction\xi)$ 截到 $p(\eta)$ 即有 $Q_\xi\subseteq Q_\eta$。所以 $b$ 单调非降。并且

$$
p\in G_\xi,\quad v<b_\xi\qquad\Longrightarrow\qquad p(v)<b_\xi .
$$

否则取 $q\in G_\xi$ 将 $b_\xi$ 送得任意高，则 $qp$ 也将 $v$ 送得任意高。为此使用有限复合，不需要假定候选图集合本身封闭。

完整 $b\restriction\Omega$ 定义后，每张固定 $h$ 的真高图都保持它，限制至 $W$ 属于所有 $Q_\xi$。

## 二　必有终末平台

令 $r=\sup_{\xi<\Omega} b_\xi\le b_\Omega<\Omega$。对 $v<r$ 令

$$
t(v)=\min\{\xi:b_\xi>v\},\qquad c(v)=b_{t(v)}.
$$

$t$ 由 $h$ 定义，故用 $\phi_r$ 将其定义域降到 $X$，由有界性，$\sup t[r]<\Omega$。所以 $r$ 实际取得。设 $m$ 为其首次出现，$b$ 在 $[m,\Omega)$ 恒等于 $r$。

后面会用到 $\Omega$ 对序数加法封闭。否则有 $\eta,\nu<\Omega$ 满足 $\eta+\nu=\Omega$，因为可把使和超过界的第二加数缩为首个达到界者。此时由 $\eta$ 和 $\nu$ 定义了一条短共尾列，与第 52 篇冲突。

## 三　长平台只能出现在闭点，其共尾性是唯一能移动它的临界点

对任何实际出现的值 $s$，称 $b^{-1}(\{s\})\cap\Omega$ 为平台，首次位置记 $m_s$，平台的序型记 $\ell_s$。假定 $\ell_s\ge2$，取平台内的 $j>m_s$。

对任意 $v<s$ 和 $p\in Q_j$，

$$
p(v)<c(v),\qquad p(t(v))=t(p(v)),\qquad p(c(v))=c(p(v)).
$$

第一式由 $t(v)\le m_s<j$ 及复合幺半群的结论。第二式由 $p(v)<s$ 可知目标端在 $m_s$ 之前或当下已见一个超过 $p(v)$ 的值，实际最早位置只依赖已知前缀，第三式随即成立。

若某个 $v<s$ 有 $c(v)=s$，则 $p(s)=c(p(v))\le s$ 对任何 $p\in Q_j$ 成立，有限复合也固定 $s$，违背 $b_j=s$。故

$$
c[s]\subseteq s.
$$

尤其 $s$ 为极限序数。若其共尾性为 $\omega$，由连续性每个 $p$ 都固定 $s$，仍矛盾。定义

$$
C_s=\{w<s:\operatorname{cf}(w)=\omega,\ c[w]\subseteq w\}.
$$

它在 $s$ 中无界。所有 $p\in Q_j$ 逐点固定 $C_s$，因 $p(v)<c(v)$ 及可数共尾处的连续性。对每个 $w\in C_s$，$p$ 还把 $C_s\cap w$ 作为一个集合固定。确实，在 $w$ 以下判断 $c$ 的值只需已知前缀，且 $p(w)=w$。因此每个这样的 $p$ 都逐点固定 $\operatorname{otp}(C_s)$ 以下的全部序数。

取 $p\in Q_j$ 移动 $s$，这样的生成元必须存在。令 $\rho=\operatorname{cf}(s)$。若临界点高于 $\rho$，则 $p$ 在 $s$ 连续，而 $p[s]\subseteq s$，不可能移动它。合并两侧有

$$
\boxed{\ \operatorname{crit}(p)=\rho=\operatorname{otp}(C_s)<h\ }.
$$

因而不同长平台的这些临界点严格增加。对任意两长平台值 $u<s$，$C_u=C_s\cap u$，且 $C_s$ 无界，故其序型严格较小。特别地，在末平台 $r$ 前共有少于 $h$ 个长平台。

## 四　先前平台长度必须很大

令

$$
L_s=\sup\bigl(\{1\}\cup\{\ell_u:u<s,\ \ell_u\ge2\}\bigr).
$$

若 $L_s<s$，则 $\ell_s<s$。非平凡情形取长平台，令 $\nu=c(L_s)+1<s$。一旦 $j=m_s+\nu$ 仍在该平台，对每个 $p\in Q_j$ 有 $p(L_s)<c(L_s)<\nu$。在前缀 $b\restriction j$ 中，首次持续严格超过 $L_s$ 步的平台值就是 $s$。在 $p(b\restriction j)$ 中，首次持续严格超过 $p(L_s)$ 步的平台值仍是 $s$，因为前面各平台持续不超过 $L_s\le p(L_s)$，而当前平台已持续至少 $\nu$ 步。由初等性 $p(s)=s$，矛盾。

特别地终末平台不可能满足 $L_r<r$。再取首个满足 $\ell_s\ge s$ 的长平台，则

$$
L_s=s,\qquad \ell_s=s .
$$

前式由最小性和上一段得出。若 $\ell_s>s$，取 $j=m_s+s$，在 $b\restriction j$ 中，首次持续至少其自身值那么多步的平台值为 $s$。在任意目标延长中也仍如此，又会迫使 $p(s)=s$。故只余等号。

这意味着在首个达到自身值的平台以前，已有 $\operatorname{cf}(s)$ 个长度共尾于 $s$ 的长平台，它们的临界点严格递增并共尾于 $\operatorname{cf}(s)$。这里共尾由临界点数目及 $\operatorname{cf}(s)$ 的正则性得到。

**尚存缺口。** 在 $j=m_s+s$ 之前，前缀看不出当前平台会足足持续 $s$ 步。等读出这一点时，$j$ 恰可落在下一个平台。因此平台长度恰等于边界不能按严格大于来处理。首个 $b_\xi=\xi$ 也未必是首个 $b[\xi]\subseteq\xi$，二者不能互换。
