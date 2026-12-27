# 86　任意增长的有限轨道并没有增加强度

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[第 85 篇](85-finite-orbits.zh-CN.md)的统一候选实际上仍是 $B_1$。关键是预先把外图可用的临界点集加入谓词，然后把一张低图延伸到任意高，再把原外图送到这张高延伸的轨道上。以下给出两种强度标尺的压缩。

## 86.1　只有低处全自图时

假设 $\lambda$ 封闭，$u$ 是 $V_\lambda$ 的初等自图，临界点为 $a$。假设有同临界点的自图 $v$，其 $v(a)$ 在 $\lambda$ 内任意高。令 $a_r=u^r(a)$。给定 $n\ge1$，以普通复合和 [85.2](85-finite-orbits.zh-CN.md) 的应用运算构造

$$
w=u\circ(u^{n-1}\mathbin{\cdot} v).
$$

这里左因子为恒等图时应用结果就是 $v$。括号内的图临界点为 $a_{n-1}$，把它送到 $u^{n-1}(v(a))$。因而 $w$ 的临界轨道开头为

$$
a_0,\dots,a_{n-1},u^n(v(a)).
$$

当 $v(a)$ 无界变化时，最后一项无界。不同 $w$ 在 $V_{a_{n-1}}$ 上都等于 $u$。这是 85.3 的全部局部前提，所以

$$
V_\lambda\models\forall n\ge1\quad O_n(a).
$$

特别地，原来的 $R(\lambda)$ 已能给出平稳多个这样的 $a$，不需要上到 $B_1$。

## 86.2　把合适的低处图延到任意高，且继续固定 $\lambda$

现在假设 $B_1(\lambda)$，于是 $\lambda$ extendible。一并固定 $P\subseteq V_\lambda$ 与闭无界 $C\subseteq\lambda$。令

$$
A=\{a\in C:\text{在任意高源都有临界点为 }a\text{ 的 }B_1\text{ 见证，输入为 }P,C\}.
$$

这里使用整个宇宙的见证，但 $A$ 本身只是 $\lambda$ 的子集。将 $A,P,C$ 一起编成新谓词。对它应用 $B_1$，再按集合大小论证，得到一个临界点 $a\in C$ 在任意高源上可用。因此 $a\in A$。取对应的一张低处自图 $u$，它的临界点为 $a$，并保持 $A,P,C$。故每个 $u^r(a)$ 都属于 $A$。

定义应用尾项

$$
u_r=u^r\mathbin{\cdot}u .
$$

其临界点为 $u^r(a)$，每一项也保持 $P$。取任意高的 $f:V_\alpha\to V_\beta$，临界点 $\lambda$，且 $H=f(\lambda)>\alpha$。让 $\alpha$ 超过 $\lambda+\omega$，以便 $f$ 作用在图和尾项的整段定义上。于是 $H$ 封闭，$t=f(u)$ 是 $V_H$ 的初等自图，且

$$
f(u_r)=t^r\mathbin{\cdot} t .
$$

对任意 $\xi<H$，右边的应用尾项最终固定 $\xi$。具体证明见[平行手稿的第二节](../obstructions/24-first-gap.zh-CN.md)。这里重述所需部分。取一处 $t$ 固定的极限高度 $\Gamma\in(\xi+\omega,H)$，存在性可用递增 $\omega$ 列越过 $t$ 的值后取上确界。尾项限制到 $V_\Gamma$ 即 $t^r(t\restriction V_\Gamma)$。若有序数被无穷多项移动，取最小的 $\mu$。$t$ 把这一列送到它的尾列，所以固定 $\mu$。从第零项固定 $\mu$ 出发，沿 $t$ 搬运，便知每项都固定 $\mu$，矛盾。

对 $\xi=\lambda$ 应用此结论。由替换，有一个固定的自然数 $r$，可在任意高的 $H$ 找到这样的 $f$，使

$$
t'=f(u_r),\qquad t'(\lambda)=\lambda .
$$

否则对各个 $r$ 取最小终界，再取总上界即矛盾。以下写

$$
s=u_r,\qquad b=\operatorname{crit}(s)=u^r(a)\in A.
$$

$t'$ 限制到 $V_\lambda$ 等于 $s$，因为 $f$ 在其中逐点不动。又 $t'$ 固定 $\lambda$，故固定 $P$ 这个集合。确实，在每个 $s(\xi)$ 处，$t'(P)$ 的截段为 $s(P\cap V_\xi)=P\cap V_{s(\xi)}$，而 $s(\xi)$ 在 $\lambda$ 内共尾。

## 86.3　同一个起点同时应付每个有限长度

令 $b_\ell=s^\ell(b)$，这条序列已经确定，与下面的 $n,\theta$ 无关。给定 $n\ge1$ 和任意指定的源高 $\theta\ge\lambda+\omega$。因 $b\in A$，可取一张临界点为 $b$ 的外图 $d:V_\delta\to V_\zeta$，其中 $\delta>\theta$，且有低处自图 $v_i$ 在无界多个 $i<\lambda$ 上配合它，输入仍为 $P,C$。取 86.2 中的 $t'$，使其定义域足够大，包含 $d$ 及所需的秩段。为简记写 $t=t'$。

置

$$
g=t^{n-1}(d),\qquad e=(t\circ g)\restriction V_\theta .
$$

这里 $t^{n-1}(d)$ 是在大秩段里把整个 $d$ 作为集合反复取像。其临界点为 $b_{n-1}$，把此点送到 $\lambda$，因为 $t(\lambda)=\lambda$。因此 $e$ 的临界轨道开头为

$$
b_0,\dots,b_{n-1},\lambda,
$$

并且 $e(\lambda)=t^n(d(\lambda))>\theta$。这张图的目标取 $V_{t(g(\theta))}$ 即可。由 $d(P\cap V_b)=P$ 及 $t(P)=P$ 得

$$
g(P\cap V_{b_{n-1}})=P,\qquad e(P\cap V_{b_{n-1}})=P .
$$

局部图取

$$
w_i=s\circ(s^{n-1}\mathbin{\cdot}v_i).
$$

它们保持 $P$，相应的最后一个目标为 $s^n(i)$，这些目标在 $\lambda$ 内无界。为验证吻合，把 $d\restriction V_{b+1}$ 编为 $V_\lambda$ 的子集 $F$，用关系 $y\in d(X)$ 表示。$v_i$ 的同一段编码即 $F\cap V_i$。把这一等式沿 $t^{n-1}$ 搬运，并使用 $t\restriction V_\lambda=s$，得

$$
(s^{n-1}\mathbin{\cdot}v_i)(X)=g(X)\cap V_{s^{n-1}(i)}
\qquad(X\subseteq V_{b_{n-1}}).
$$

再沿 $t$ 搬运一次得到

$$
w_i(X)=e(X)\cap V_{s^n(i)} .
$$

所以 $e$ 与这些 $w_i$ 正是所需的一份 $B_n$ 回应。自然数及指定高度均任意，轨道前缀还可预先固定。由此

$$
\boxed{ B_1(\lambda)\iff B_{<\omega}^{*}(\lambda). }
$$

证明没有要求一次性挑出高图列、外图列或者整行低处图。所有涉及任意高见证的步骤都是集合指标上的替换或单次选取。

## 86.4　实际限制

这一结果也解释了为什么把第一像前面插入有限多层、允许任意长有限前缀，甚至让所有长度共享同一条前缀序列，都还不算新的机制。若要改变强度，应限制高处延伸在低处能复现的额外对象，或要求与不同阶段的新输入发生不能由一次预选完成的关联。
