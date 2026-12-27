# 46　逼近一个副本，自动给出任意高的过渡图

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇只问[第 43 篇](43-directed-cover.zh-CN.md)的副本彼此在多大范围内能共同扩大。它不以类量词的强弱作假设，也不要求旧的高处吸收表。得到的低处模型却能看见[第 45 篇](45-class-limit.zh-CN.md)的二阶覆盖，还能把过渡图在**任意高**的真实秩段上作相容延拓，所有这些有向极限均良基。

## 46.1　有一个副本在低处可被其他副本逼近

在裸覆盖中取 $N$，记 $a=d_N$。要求存在非空有向子族 $\mathcal B$，其每个成员 $M$ 都满足

$$
M\subseteq N,\qquad d_M<a.
$$

加上一条局部条件：

> 若 $x\in N$，且对某个 $M\in\mathcal B,\ \alpha<a$ 有 $\operatorname{rank}(x)<e_M(\alpha)$，则 $x\in\bigcup\mathcal B$。

这个条件只看副本、它们的包含和给定秩界。没有要求某个副本是其全部前身的并。第 5 节会证明那一项不可能。

## 46.2　有向性自动锁定一个边界

对 $M\in\mathcal B$ 令

$$
\nu_M=\sup g_{MN}[a],\qquad \beta_M=g_{MN}(a).
$$

若 $M\subseteq P$，由于 $g_{MP}$ 在序数上不减且 $g_{MN}=g_{PN}g_{MP}$，有 $\nu_M\ge\nu_P,\ \beta_M\ge\beta_P$。可先取一个 $\nu_M$ 最小的成员，再在包含它的成员中取 $\beta_M$ 最小者。此后只保留包含最后所取成员的部分。它在旧族中共尾，仍有向，而且并集不变。

于是 $\nu_M=\nu,\ \beta_M=\beta$ 为常数。对保留部分中每对 $M\subseteq P$ 都有

$$
g_{MP}(a)=a
$$

因为 $g_{PN}(g_{MP}(a))=g_{PN}(a)$。又

$$
a+\omega<\nu<\beta<\delta,\qquad\operatorname{cf}\nu=a .
$$

这里 $g_{MN}(d_M)=a$，因 $d_M+\omega\cdot2<a$，第一项成立。$\beta$ 是大于 $a$ 的封闭高度，$g_{MN}[a]$ 的上确界严格低于它，共尾性由严格递增和 $a$ 的正则性得到。

## 46.3　自动出现的低处覆盖

对每个保留的 $M$ 定义

$$
F_M=g_{MN}\restriction V_a,\qquad K_M=F_M[V_a].
$$

把 $F_M$ 看作到 $V_\nu$ 的映射。由 $g_{MN}(a)=\beta$，它初等地映入 $V_\beta$。而 $V_\nu\prec V_\beta$，证明同[第 43 篇第六节](43-directed-cover.zh-CN.md)。具体而言，先为 $V_a$ 中所有来自 $V_\alpha$ 的参数的某个固定存在公式取统一见证秩界 $\zeta<a$。把界沿 $g_{MN}$ 搬到 $V_\beta$，得到针对全部 $V_{g_{MN}(\alpha)}$ 参数的统一界 $g_{MN}(\zeta)<\nu$。取遍 $\alpha<a$ 即得到初等包含。故 $F_M$ 初等地映入 $V_\nu$，且值域共尾。其临界点是 $d_M$，并且 $F_M(d_M)=a$，所以 $K_M\cap V_a=V_{d_M}$。

若 $M\subseteq P$，则 $F_M=F_P(g_{MP}\restriction V_a)$。因此 $K_M\subseteq K_P$。任给 $y\in V_\nu$，可取保留的 $M$ 和 $\alpha<a$ 使 $\operatorname{rank}(y)<g_{MN}(\alpha)$。于是

$$
\operatorname{rank}(e_N(y))<e_M(\alpha).
$$

由局部条件，有一个保留的 $P$ 含 $e_N(y)$。于是 $y=g_{PN}(z)$ 对某个 $z\in V_\delta$ 成立。由于 $g_{PN}(a)=\beta>\nu$，必有 $z\in V_a$，故 $y\in K_P$。这就证明了

$$
\boxed{\{K_M:M\in\mathcal B\text{ 且仍保留}\}
\text{ 是从 }V_a\text{ 到 }V_\nu\text{ 的裸覆盖。}}
$$

## 46.4　全部秩段上的延拓和良基极限

先明确一个记号细节。用原来的有向偏序给这份覆盖**编号**。若两个 $K_M$ 作为集合碰巧相同，仍允许两个编号。对 $M\subseteq P$ 规定过渡图为 $F_P^{-1}F_M$。本文只要求对编号偏序中的可比对给相容延拓。若坚持按 $K_M$ 实际包含的所有可比对给出延拓，以下证明仅保证二阶性质，不保证每一份高处延拓都能这样赋值。

对任何一个 $\Lambda$ 满足 $a+\omega<\Lambda<\delta$ 且为极限，再取一份共尾子族，使 $g_{MN}(\Lambda)$ 在其中为常数，只须取该序数最小的一个 $M$ 再取其上方。于是所有保留的 $M\subseteq P$ 都满足 $g_{MP}(\Lambda)=\Lambda$。故

$$
q_{MP}=g_{MP}\restriction V_\Lambda
$$

是 $V_\Lambda$ 的初等自图，固定 $a$，限制到 $V_a$ 是 $F_P^{-1}F_M$，而且相容。所有 $g_{MN}\restriction V_\Lambda$ 共同把这套系统映入同一个 $V_{g_{MN}(\Lambda)}$。这些图在有向极限上诱导保留并反射成员关系的单射，因为可以在任意两个编号的一个共同上界处检验相等和归属。故极限确实良基。

对二阶那一层，不需要另选共尾子族，原保留部分的 $g_{MP}$ 都固定 $a$。若只知 $K_M\subseteq K_P$ 而原编号不可比，取一个共同上界 $Q$。则

$$
F_Q^{-1}F_M=(F_Q^{-1}F_P)(F_P^{-1}F_M).
$$

三图均在 $V_a$ 上共尾。取第 45 篇的加号延拓，左边和右边外层是初等图，所以里层也初等。这解释了为什么对第二阶可直接忘掉编号。

上述集合均属于 $V_\delta$，除了一点需要处理。按原 $\mathcal B$ 编号的系统未必本身属于 $V_\delta$。对固定 $\Lambda$，可改用

$$
L_M=g_{MN}[V_\Lambda]\subseteq V_\chi,\qquad \chi=g_{MN}(\Lambda)<\delta
$$

作编号，按实际包含排序。覆盖成员由 $L_M$ 唯一确定，因为其逆坍缩为 $g_{MN}\restriction V_\Lambda$，再取它在 $V_a$ 上的像就是 $K_M$。若 $L_M\subseteq L_P$，则两者的过渡图是初等的，且固定 $a$，因为两个逆坍缩都把 $a$ 送到 $\beta$。这个重编号系统属于 $V_\delta$，仍然有向且极限良基，并且给出的覆盖成员在原来的 $\{K_M\}$ 中共尾。不同 $\Lambda$ 可以使用不同的重编号。

所以用以上明确的编号版本，可得

$$
\boxed{V_\delta\models
\text{“存在一份二阶覆盖，其过渡图在任意高的真实秩段上有共尾的良基延拓系统”}.}
$$

若原条件只以局部逼近叙述，低处这一项是推论，而非附加公理。

## 46.5　逼近范围为什么不能直接改为全部

若有 $\bigcup\mathcal B=N$，仍按第 2 节锁定 $\nu,\beta$。任取 $y\in V_\beta$，由并集等式知 $e_N(y)\in M$ 对某个保留的 $M$ 成立。于是 $y=g_{MN}(z)$，且由 $g_{MN}(a)=\beta$ 有 $z\in V_a$。这迫使 $y\in V_\nu$，与 $\nu<\beta$ 矛盾。例如单取 $y=\nu$ 已足够。

反过来，局部逼近的最强边界刚好可写成

$$
e_N^{-1}[\bigcup\mathcal B]\cap V_\beta=V_\nu.
$$

左边对任何保留成员的低处值域取并，所得即为第 3 节的覆盖。特别地，若取最小边界前还有某个旧 $M$ 满足 $g_{MN}(\alpha)>\nu$ 对某个 $\alpha<a$，则第 1 节会要求 $e_N(\nu)\in\bigcup\mathcal B$，矛盾。因此原先每个 $\nu_M$ 其实都相同。这个计算给出不能再往前多取一个位置的精确限制。

## 46.6　若希望低处也有稳定子

可另行要求对所有 $\delta+\omega<\zeta<\rho$，凡存在一份共尾初等副本 $F:V_\delta\to V_\zeta$，临界点 $c$ 封闭且 $F(c)=\delta$，则在 $V_\zeta$ 中逐点固定 $F[V_\delta]$ 的初等自图能把 $c$ 送到 $\delta$ 中无界多的位置。这只是[第 41 篇](41-pointwise-stabilisers.zh-CN.md)的一部分。

如加此条件，$V_\rho$ 中关于 $\delta$ 的全称判断沿 $e_N$ 拉回，给出了 $V_\delta$ 中关于 $a$ 的同一判断。因此每个 $F_M$ 都拥有所需稳定子，低处覆盖是对称覆盖。由[第 44 篇](44-many-preimages.zh-CN.md)可知这时 $\mathcal B$ 不可能良序，尤其不能把它简化成一条按序数排列的逼近链。
