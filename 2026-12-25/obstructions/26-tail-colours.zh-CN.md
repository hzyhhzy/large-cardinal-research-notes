# 26　应用尾列给出的局部颜色和精确反射

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这里另取一条不预设向外图的分析路线。所得条件对单 Berkeley 有实质限制，暂未形成矛盾。精确的用途是在所有低高度上用同一个参数记录一个越来越难实现的最小临界点。

## 一　把高图的所有尾部同时截断

设 $q$ 是足够高的初等自图，固定 $\delta$。令 $c=\operatorname{crit}(q)$，$\lambda=\sup_n q^n(c)<\delta$。可取 $\delta$ 为普通 Berkeley 基数，按[第 21 篇](21-ordinal-choice.zh-CN.md)选一份这样的图。取自图

$$
q_n=q^n(q\restriction V_\delta)
$$

作用于 $V_\delta$。它们的临界点依次为 $c_n=q^n(c)$，而每个 $\beta<\delta$ 都被充分晚的 $q_n$ 固定。证明见[第 24 篇](24-first-gap.zh-CN.md)。若 $\delta$ 只是极限高度，凡有需要也可以先取更高的不动极限高度来定义图，然后截断到 $\delta$。

给定极限序数 $x\in(\lambda,\delta)$，在 $q_i(x)=x$ 对所有后续 $i$ 成立以后，截取列 $\langle q_i\restriction V_x\rangle$。允许两列各自丢掉有限个初项后逐项相等，称相应等价类为 $G_x$。这是一个秩小于 $x+\omega$ 的集合，并且可从充分晚的任一单项 $q_i\restriction V_x$ 读出。事实上如 $t:V_x\to V_x$ 为初等图，则对 $A\subseteq V_x$ 可以定义

$$
t^+(A)=\bigcup_{\beta<x}t(A\cap V_\beta).
$$

对这里来自高图的 $t=q_i\restriction V_x$，取 $t_0=t$，$t_{m+1}=t^+(t_m)$，按图编码作这一运算，所得为 $t_m=q_{i+m}\restriction V_x$。这利用 $q_i$ 在 $x$ 上的共尾性及 $q_i(q_j\restriction V_x)=q_{j+1}\restriction V_x$，后式由应用列定义沿 $q^i$ 搬运得到。

把 $t$ 称作 $G_x$ 的根，当且仅当它是 $V_x$ 的非平凡初等自图，有临界点小于 $\lambda$，固定 $\lambda$，临界列共尾于 $\lambda$，而以上递归得到的每一项都是 $V_x$ 上的初等自图并且整列属于 $G_x$。定义

$$
d(x)=\min\{\operatorname{crit}(t):t\text{ 是 }G_x\text{ 的根}\}.
$$

显然 $d(x)<\lambda$。对任一 $y<x$，若 $y>\lambda$ 为极限，则 $G_y$ 可按截断从 $G_x$ 读出。

## 二　每张根都读得出下方的全部颜色

若 $u$ 是 $G_x$ 的根，且 $\lambda<y<x$ 是极限序数，则

$$
u(G_y)=G_{u(y)},\qquad u(d(y))=d(u(y)).
$$

为看清第一式，用 $u_m$ 表示上节的递归。对充分大的 $m$，$u_m$ 恰等于某个 $q_i\restriction V_x$，此时 $u_m$ 固定 $y,u(y)$。按递归定义

$$
u(u_m\restriction V_y)=u_{m+1}\restriction V_{u(y)}.
$$

为验证此式，对任意高于该限制图秩的 $\beta<x$，将 $u_m$ 的图截在 $V_\beta$ 后再取 $u$ 像。无论用哪个更高截断，在 $V_{u(y)}$ 上的函数图都相同。由 $G_y$ 的单项读取即得第一式，第二式由最小值定义得到。这里用到 $y+\omega\le x$。所有由 $G_y$ 确定的集合及其计数均可在 $V_x$ 算出。涉及初等性时，$V_y$ 的满足关系可以在 $V_{y+\omega}$ 中判定。

若 $u(y)=y$，则 $d(y)$ 被 $u$ 固定。由于 $u$ 在其临界点与 $\lambda$ 之间没有不动点，

$$
d(y)<\operatorname{crit}(u).
$$

特别地，若 $x$ 的共尾性不可数，则取实现 $d(x)$ 的一张根。它在 $x$ 以下的闭点中所有可数共尾的点都固定。于是 $d(y)<d(x)$ 在某个闭无界集的所有可数共尾点上成立。这里不能删掉对共尾性的限制。

## 三　较高临界点的精确颜色

另取足够高的初等自图 $p$，固定 $\delta,q\restriction V_\delta$，临界点 $h\in(\lambda,\delta)$，令 $L=p(h)$。它保持整张表 $\langle G_y,d(y)\rangle_{\lambda<y<\delta,\ y\text{ 极限}}$，因为可以从一个 $V_\delta$ 上的图计算后续尾项。故 $d(h)=d(L)$。令 $U$ 为 $p$ 在 $h$ 导出的正规测度。

对任意 $\xi<\lambda$，定义

$$
A^\xi=\{y\in(\lambda,\delta):y\text{ 为极限且有临界点 }\xi\text{ 的 }G_y\text{ 根}\}.
$$

则以下三条等价。

1. $h\in A^\xi$。
2. $A^\xi\cap h$ 包含 $h$ 上一个闭无界集。
3. $A^\xi\cap h\in U$。

第三条和第一条由 $h\in p(A^\xi\cap h)=A^\xi\cap L$ 等价。第二条蕴含第三条。为从第一条得第二条，取一张根 $u:V_h\to V_h$。在 $h$ 中有闭无界多个 $y$ 满足 $V_y\prec V_h$，并且 $u_m[y]\subseteq y$ 对每个 $m$ 成立。前者可逐个公式取最小秩见证界，利用封闭高度的小秩有界性来做，后者用 $h$ 正则即可。对这样的 $y$，每个 $u_m\restriction V_y$ 都是初等自图，且对 $m$ 足够大，其临界列仍以 $\lambda$ 为上确界。沿上节的图截断计算，$u^+(u_m)$ 限制在 $V_y$ 等于 $(u\restriction V_y)^+(u_m\restriction V_y)$。实际只需逐个 $z\in V_y$ 的函数值，先在 $V_y$ 内取足够高的截断，使其沿 $u$ 的像覆盖 $z$ 以及相应函数值，再用不同截断相容性。故 $u\restriction V_y$ 是 $G_y$ 的根。

由此有一个不使用任何同时选择的等式

$$
d(h)=\min\{\xi<\lambda:\{y<h:d(y)\le\xi\}\text{ 包含闭无界集}\}.
$$

一方面取最小根得上界，另一方面 $U$ 集中于 $d(y)=d(h)$。第三条也说明临界点谱在同一 $h$ 上与向外图的选择无关，只要向外图保持这些尾列。

## 四　一个严格分层和当前障碍

取实现 $d(h)$ 的 $u$，令 $r=p(u)$。它是 $G_L$ 的根，临界点 $d(h)$。若 $r(h)=h$，按第二节便需 $d(h)<d(h)$。所以 $r(h)>h$，且

$$
d(r(h))=r(d(h))>d(h).
$$

特别地，任何实现最小值的 $u$ 都不允许 $\mathrm{Fix}(u)\in U$。相反，$q_i\restriction V_h$ 的充分晚的尾项都满足该条件。因为 $p$ 保持整列，故这些尾项搬运至 $L$ 后仍固定 $h$。

取 $r$ 的闭点集与 $h<y<L$ 的相应反射高度相交，得到闭无界多个 $y$ 满足 $d(y)\le d(h)$。在其中可数共尾的点上，严格小于。另一方面，按上一节在 $L$ 做同样的测度论证（可直接用 $p(U)$，因 $p$ 固定整张表），则 $d(y)=d(h)$ 在这个正规测度下几乎处处成立。两者不冲突，因为测度可以集中于 $r$ 不连续的正则基数。

因此若要直接推出矛盾，需要在某个恰好取得同一最小值的下层点处证明真正的不动，或者把读出 $d$ 的办法降到只用更低的参数。只有闭点而没有不动点，不足以使该步成立。
