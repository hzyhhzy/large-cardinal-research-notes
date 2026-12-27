# 44　同一个序数的逆像在同一个临界点上要有多少种

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[第 43 篇](43-directed-cover.zh-CN.md)的对称覆盖 $\mathcal A$。本篇给出一条限制。任意选择一条高处可数共尾序列，在较低的同一个临界点处，必须允许它有大量互相不相容的逆像。即使单个逆像都由一份子结构唯一确定，也不能用一张取代表的表代替全体子结构。

## 44.1　可用的断点

令 $M\in\mathcal A$，$e=e_M:V_\delta\to V_\rho$，$d=d_M$。记

$$
X_d=V_{d+1},\qquad
\Omega_d=\sup\{\operatorname{otp}({}^d d/D):D\text{ 是 }d\text{ 上正规非主测度}\},
\quad
B_e=\{e(f)(d):f:d\to V_d\}.
$$

由第 43 篇，$V_\rho$ 认为 $\delta$ 是 club Berkeley。初等性给 $V_\delta$ 认为 $d$ 是 club Berkeley，再由 $V_\delta\prec V_\rho$ 得后者也这样认为。对于 $\gamma=\Theta(X_d)+\omega\cdot 5<\delta$，在 $V_\gamma$ 上保留 $d$ 及任意有限多个参数的初等自图都可以从这个结论取到。事实上把参数和 $d$ 打成一个元组 $p\in V_\gamma$，令 $T$ 为含有有序对 $(V_\gamma,p)$ 作为元素的最小传递集。这个有序对是 $T$ 中唯一不属于 $T$ 任何成员的元素，故任何初等自图都要固定它。向 $T$ 提问后限制到 $V_\gamma$ 即可。

故可使用[主线第 53 篇](../main/53-down-to-p2.zh-CN.md)，得到

$$
\operatorname{cf}(\Omega_d)=\omega,\qquad B_e\cap\Omega_d=\sigma_e<\Omega_d.
$$

$B_e$ 含 $X_d$ 的每个成员、$d$ 及 $\Omega_d$，对 $V_\delta$ 中由已有参数唯一确定的对象封闭。若 $T\in B_e$，$T\subseteq\Omega_d$，则

$$
T\not\subseteq\sigma_e\quad\Longrightarrow\quad \operatorname{otp}(T)=\Omega_d .
$$

否则其序型属于 $B_e\cap\Omega_d$，从而小于 $\sigma_e$。递增枚举的每个下标都属于 $B_e$，每个值就都在 $\sigma_e$ 以内。

沿 $e$ 搬运可得 $V_\rho\models\operatorname{cf}(\Omega_\delta)=\omega$。这里 $V_\delta$ 对 $\Omega_d$ 和有关共尾性判断正确。$V_\rho$ 是实际的极限秩段且满足 ZF，对 $\Omega_\delta$ 的计算也正确。所有有关函数、测度、商的良序及其序型都在该秩段中，良序同构在外部仍然有效。

## 44.2　整个尾部都必须有满序型的歧义

固定任一 $M_0\in\mathcal A$ 和任意严格递增的共尾列 $c:\omega\to\Omega_\delta$。只看

$$
\mathcal D=\{N\in\mathcal A:M_0\subseteq N,\ c\in N\}.
$$

它仍按包含有向，并覆盖 $V_\rho$。对 $N\in\mathcal D$，记 $c_N=e_N^{-1}(c)$，它是 $\Omega_{d_N}$ 上的严格递增共尾列。定义

$$
T_n(a)=\{c_N(n):N\in\mathcal D,\ d_N=a\},\qquad a<\delta,\ n<\omega.
$$

没有这样的 $N$ 时填空。整个函数 $g:a\mapsto\langle T_n(a):n<\omega\rangle$ 从 $\delta$ 映到 $V_\delta$，故 $g\in V_\rho$。这一点不需要 $\mathcal A$ 本身在 $V_\rho$ 中。

**定理。** 对每个 $M\in\mathcal D$，若 $g\in M$，则有 $m<\omega$ 使

$$
\boxed{\forall n\ge m\quad \operatorname{otp}(T_n(d_M))=\Omega_{d_M}.}
$$

甚至有一个固定的 $m$，使这一尾部条件对平稳多个 $a=d_M$ 成立。

**证明。** 写 $d=d_M$。由 $g\in M$ 及 $M$ 的坍缩，$g=e_M(\bar g)$，其中 $\bar g:d\to V_d$。所以 $g(d)\in B_{e_M}$。取 $m$ 使 $c_M(m)\ge\sigma_{e_M}$。任意 $n\ge m$ 都有

$$
T_n(d)\in B_{e_M},\qquad c_M(n)\in T_n(d)\setminus\sigma_{e_M}.
$$

第一节立即给出方框中的等式。

对固定尾部的平稳性，令 $S_m$ 收集一切确为 $\mathcal D$ 中临界点且满足该尾部条件的 $a$，把整列 $\langle S_m:m<\omega\rangle$ 也作为参数放进一个含 $g$ 的 $M\in\mathcal D$。由前段，某个 $m$ 使 $d_M\in S_m$。若 $S_m$ 非平稳，由 $M\prec V_\rho$ 且 $S_m\in M$，有某个 $C\in M$ 为避开 $S_m$ 的闭无界集。但 $C\cap d_M$ 在 $d_M$ 无界，所以 $d_M\in C$，矛盾。论证没有同时为各 $m$ 选择闭无界集。证毕。

上述最后一步实际还说明，与任何预先指定的 $M_0$ 共存时，不可能靠改变有限个可数序列坐标来消除歧义。

## 44.3　同一临界点不允许向上合并这些歧义

若 $N\subseteq P$ 且 $d_N=d_P=d$，过渡图 $g_{NP}=e_P^{-1}e_N:V_\delta\to V_\delta$ 固定 $d$，逐点固定 $V_d$。它也逐点固定 $V_{d+1}$，因为每个 $x\subseteq V_d$ 的像仍是 $V_d$ 的子集，其中逐点归属不变。继续有限多层，正规测度及每个函数商上的排序都保持，因此 $\Omega_d$ 以下所有由这些函数商表示的序数也都固定。每个 $\eta<\Omega_d$ 都有这样的表示，所以 $g_{NP}$ 逐点固定 $\Omega_d$。因而 $c_N=c_P$。

所以第 2 节给出的相异数值确实对应在同一临界点上不能共同向上扩大的副本。覆盖的有向性只能通过去往更大的临界点来实现。定理给的是**值的像集的序型**，不主张能为每个值同时选一个实现它的副本。

还有更直接的禁令。不存在函数 $a\mapsto b_a$ 为 $\mathcal D$ 中每个实际的临界点 $a$ 指定任意一条 $\Omega_a$ 的可数共尾列，不要求它来自副本。否则补空后该函数是 $\delta\to V_\delta$，取含它的 $M\in\mathcal D$，其在 $d_M$ 处的值属于 $B_{e_M}$，所有坐标都小于 $\sigma_{e_M}$，矛盾。特别地，$\mathcal D$ 不能良序，也不能为每个实际临界点挑一份代表。

## 44.4　去掉覆盖的相邻比较

第 2 节的主等式只用到了两个事实。一是每份图给出第一节的断点。二是无论追加哪个 $\delta\to V_\delta$ 的单个参数，都有一份图可以同时捕获它和已有参数。若有此性质，直接重复证明即可，无需共同的目标高度、过渡图或者选择表。

例如对[第 42 篇](42-high-collapses.zh-CN.md)的 $\mathsf U(\delta)+\mathsf S(\delta)$，可以把 $\mathcal D$ 改成所有带固定参数的合格图在足够低秩上的限制，并要求原图的源高度任意大。这里用的是“这份低记录有任意高延拓”。每个低记录只需记临界点、所给可数列的原像以及当前所需的低秩限制。要加参数时，将所有足够高原图按这一组记录分类。若每类的可行高度都有界，由替代可取统一界，矛盾。第 42 篇第 3 节保证反复出现的临界点本身是 club Berkeley。$\Omega_\delta$ 可数共尾则可把较低处的结论沿一张足够高原图搬运。于是同样有满序型歧义。这里没有把“任意高可延拓”当作在任意截短秩段中都正确的性质。
