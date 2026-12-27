# 34　固定输入上的统一预测函数

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

延用 [33](33-local-fork-tower.md)。令 $x=\min T$，其中 $T$ 是该稿第 4 节定义的输入集。故 $x<L$，$x$ 是外界正则基数且

$$
                     f(x)=r(x)=\sup_{u<x}G(u).
$$

以下 $G(x),r(x)$ 等在 $x$ 以下的记号都指外界值，另有标明时除外。称 $h$ 属于 $\mathcal H_x$，若它是高度 $G(x)$、固定 $p,x$ 的真图。

## 1　输入高度的类

对每个 $v<\theta$，令 $E(v)$ 是所有高度 $\rho$ 的类，要求有一个 [33](33-local-fork-tower.md) 的局部见证，输入为 $v$，且 $V_\rho$ 中有

$$
                              f(v)=r(v).                         \tag{1}
$$

这里不指定上像。只取 $v$ 是不可数正则的情形，其他 $E(v)$ 为空。这个定义对高度本身是局部的。只要极限高度 $\rho$ 及其图在更高的极限秩段中，该段即可正确判断其是否为见证。特别不在定义里要求任何外界递归的停止位置。

由 $x\in T$ 及 (1) 在 $x$ 处的真实性，$E(x)$ 是无界的类。对每个 $v<x$，$E(v)$ 有界。先看高度超过 $G(L)+\omega^2$ 的见证。其局部序号有界，否则 $v\in T$。上像低于 $L$ 时根本没有此高度的见证。上像等于 $L$ 时局部序号就是该高度在 $D_L$ 中的序号，所以有界序号只对应有界多个高度。若上像 $y>L$，则在 $V_\rho$ 内，由 (1) 和 [33 (3)](33-local-fork-tower.md) 知其局部序号为 $r(y)$。在该段中 $r(y)>G(L+1)$。这里用到了 $y$ 是正则基数而 $L$ 为无限初始序数，故 $y>L+1$。内部的 $G(L+1)$ 严格超过每个低于 $\rho$ 的真实 $D_L$ 成员，因为这些成员及其见证都已被正确看见。因此一旦 $\rho$ 充分高，局部序号也超过任意预定的界，矛盾。

由替代，$\bigcup_{v<x}E(v)$ 有公共高度界。进一步有

$$
                      \forall v<x\quad \sup E(v)<r(x).           \tag{2}
$$

取一个高度 $\tau$ 属于 $E(x)$ 的局部见证 $(d,e,x)$，使 $\tau$ 超过上述公共界和 $G(L)+\omega^2$ 并留余量。任意 $\rho\in E(v)$、$v<x$，在 $V_\tau$ 中沿 $e^n$ 搬运，得到

$$
                           e^n(\rho)\in E(e^n(v)),\qquad e^n(v)<x .
$$

都没有超过公共界。由 [33 (2)](33-local-fork-tower.md) 的逃逸计算得 $\rho<r(x)$。若某个 $E(v)$ 共尾于 $r(x)$，则在 $V_\tau$ 中沿 $e$ 搬运整个集合，得到 $E(e(v))$ 共尾于 $e(r(x))>r(x)$，也不可能。故 (2) 成立。

## 2　一个取遍全体序数的种子值

定义

$$
                    t(v)=\operatorname{otp} E(v) \quad (v<x).
$$

由 (2)，$t:x\to r(x)$。整个表可由 $p,x$ 在 $V_{G(x)}$ 内正确算出。因为 $v<x$ 的全部见证都低于 $r(x)$，统一打包也在 $G(x)$ 之下。故

$$
                    \forall h\in\mathcal H_x\quad h(t)=t.
$$

记 $E(x)$ 的第 $i$ 个高度为 $\rho_i$，从零编号。对一切充分大的 $i$，任取该高度的一张实现 $x$ 的局部见证上图 $e$，记其上像为 $y$。则

$$
          \boxed{e(t)\restriction x=t,\qquad e(t)(x)=i.}           \tag{3}
$$

在 $V_{\rho_i}$ 中，表 $t$ 的定义转移到以 $y$ 为输入上界的定义。对每个 $v<x$，这里仍正确算出全部 $E(v)$。对 $x$ 自身，则算出 $E(x)\cap\rho_i$，正好有序型 $i$。这一步是定义的直接转移，没有把作为对象的 $x$ 当成属于 $e$ 的值域。

## 3　预测 OD 对象

固定一种从序数 $i$ 解出公式号、有限序数参数和秩段高度的无参数编码，如 [28 §3](28-all-parameters.md)。优先按最大坐标排列有限元组，同一最大坐标内再按长度和字典序。可加入一个无关的尾坐标，保证每组数据有任意大的代码。每个坐标不超过代码本身，解码为不合法数据时取空集。若在该秩段中有由该公式及这些参数唯一指定的对象，记为 $D(i)$，否则也取空集。对 $i$ 以下的有界元组良序及集合满足关系，只需比 $i$ 高的有限打包余量。

令

$$
                         F(v)=D(t(v)) \quad (v<x).
$$

则 $F:x\to V_{r(x)}$ 且 $F$ 由 $p,x$ 在 $V_{G(x)}$ 里唯一指定。因而

$$
 \begin{gathered}
        \forall h\in\mathcal H_x\quad h(F)=F,\\
        \forall Q\in\mathrm{OD}\quad
        \text{任意高处存在输入为 }x\text{ 的局部上图 }e
             \text{ 使 } e(F)(x)=Q,\quad e(F)\restriction x=F .     \tag{4}
 \end{gathered}
$$

后一项由 (3) 及解码的绝对性。$e(F)(x)$ 是种子值，不是说 $Q$ 属于 $e$ 的值域。这里没有证明能预测任意非 OD 对象。

## 4　平稳纤维

对每个 $\xi<x$，

$$
               A_\xi=\{v<x:v>b\text{ 正则},\ F(v)=\xi\}
                    \ \text{在 }x\text{ 中平稳}.                 \tag{5}
$$

若有反例，取最小反例 $\xi$。这个计算在 $V_{G(x)}$ 中正确，涉及的参数被每个 $h\in\mathcal H_x$ 固定，所以每个这样的 $h$ 固定 $\xi$。取 (4) 中 $Q=\xi$ 的上图。它的配对下图 $d\in\mathcal H_x$ 在 $x$ 以下与 $e$ 相同，故 $e(\xi)=\xi$。于是 $x\in e(A_\xi)$。对任意 $x$ 上的 club $B$，有 $x\in e(B)$，由 $e[x]\subseteq x$ 共尾即得。这排除了反例。

若给 $A_\xi$ 另加一个关于 $v,F\restriction v$ 的固定局部条件，而该条件在 $x,F$ 处成立，且其对 $v\le x$ 的计算在较高的上述秩段中正确，证明同样有效。只需保证求最小反例时所用的其他常元也被全部 $h\in\mathcal H_x$ 固定。因而可以反复添加“先前全体纤维在本点以下平稳”等条件。这里得到的平稳集合集中在正则基数上，不能直接当作共尾数为 $\omega$ 的平稳分割使用。

## 5　种子超滤与同时不动点

每个高局部上图 $e$ 产生一个 $x$ 上的超滤

$$
                           U_e=\{A\subseteq x:x\in e(A)\}.
$$

它包含全部 club，而且

$$
                    \forall h\in\mathcal H_x\quad
                         \operatorname{Fix}_x(h)\in U_e .        \tag{6}
$$

这里 $\operatorname{Fix}_x(h)=\{v<x:h(v)=v\}$。[27 §6](27-unbounded-upper-fork.md) 的端点计算在局部见证上仍成立，故 $e(h)(x)=x$，正是 (6)。这个结论使用以 $x$ 本身为种子的超滤，不必先将它再沿 $e$ 取像。

设 $\mathcal U$ 是所有满足 (6) 的 $x$ 上的超滤组成的集合。任一足够高的真图 $j$ 若固定 $x$ 和 $G(x)$，则

$$
                   \forall U\in\mathcal U\quad j(U)=U .          \tag{7}
$$

因为 $j(\mathcal U)=\mathcal U$，且 $j\restriction V_{G(x)}\in\mathcal H_x$，所以 $j(U)$ 包含 $\operatorname{Fix}_x(j)$。对任意 $A\in U$，$j(A)$ 与这组不动点的交包含在 $A$ 中，从而 $A\in j(U)$。这一步也可对照 [Goldberg 引理 4.9 证明的第一种情形](https://arxiv.org/pdf/2106.05916#page=20)。

尤其若 $Q\subseteq x$ 为 OD，取 (4) 中的 $e$，就有

$$
         d^{-1}[Q]\cap x=
           \{\zeta<x:\{v<x:\zeta\in F(v)\}\in U_e\}.                \tag{8}
$$

由 (7)，右边的集合被所有如上 $j$ 固定。对 $Q$ 为 $\delta$ 上取自然数值的 OD 函数，同理 $Q\circ(d\restriction\delta)$ 也是所有这些 $j$ 的不动对象。若某个这种 $j$ 满足 $\sup_n j^n(\operatorname{crit}j)=\delta$，则它固定的 $\delta\to\omega$ 函数在此轨道上常值。不能据此以该轨道为参数定义 $Q$ 后套用 (4)，因为 (4) 只涵盖 OD 目标。而且 (5) 不能加强为每个 $A_\xi$ 都属于某个 $U_e$。当 $\xi=m(x)$ 时，它与实现这个临界点的下图的不动点集不相交，故在所有这些超滤中都为零。
