# 38　用一次额外的点检验把整座塔送下去

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

> **后续反证已排除原始条件。** 见[共同端点的最小性](../obstructions/09-tower-point-no.zh-CN.md)。第一节单独定义的共同测度塔没有假设第二节的额外点检验，因此需要单独研究。

这是在[统一回应反证](36-UR-no.zh-CN.md)之后的新候选。它只给一座塔和一个局部条件，不是给每个参数同时挑一座塔。以下结论都在 ZF 中作条件证明。

## 一　一个共同测度下的塔

对封闭高度 $h$ 及其正规测度 $U$，记 $\mathsf T(h,U)$ 为以下性质。给定任意 $P\subseteq V_h$，都有一座保持 $P$ 的吸收塔 $B$，其共同端点集 $A_B$ 属于 $U$。每次可重新选择塔。

明确地，塔的第 $\xi<h$ 层由 $i<h$ 编号的图 $K_i^\xi$ 构成。每张图对 $(V_h,\in,P,B_{<\xi})$ 初等。同行临界点同为 $d_\xi>\xi$，层间临界点严格递增。要求

$$
K_i^\xi K_t^\xi=K_t^\xi\quad(i<t),\qquad
K^\xi_{d_\eta}(d_\xi)=d_\eta\quad(\xi<\eta).
$$

复合从右向左读。端点集为

$$
A_B=\{\lambda>0:\forall\xi<\lambda\quad K^\xi_\lambda(d_\xi)=\lambda\}.
$$

$B_{<\xi}$ 是先前所有层的图按下标打包的单个谓词。$A_B$ 的成员是封闭高度。所有层的临界点都低于 $h$。

这个性质直接给出[原先的平稳回应塔](../early/stationary-response-tower.zh-CN.md)在 $V_h$ 上的满类模型。先对空参数取一座 $J$。以后对 $P$，把 $P,J,A_J$ 打包，取回应 $B$。$A_B$ 与 $A_J$ 相交，取一点 $\lambda$。第零层第 $\lambda$ 张图保持 $A_J$，把第零层临界点送到 $\lambda$。故该临界点属于 $A_J$。所有其他要求由定义得到。另取第一行可知[第 33 篇](33-readout.zh-CN.md)的 $N(h,U)$ 成立。

## 二　新的原始条件

在封闭高度 $L$ 给**一座**上述形式的吸收塔 $B$，不必另有谓词 $P$，也不事先要求 $A_B$ 平稳。记第一行为 $k_i=K_i^0$，其共同临界点为 $h=d_0$。取

$$
\lambda\in A_B,\quad \lambda<t<L,\qquad
H_{\lambda,t}=k_\lambda^+(k_t).
$$

其中 $k_\lambda^+$ 表示先对有界秩截段搬运再取并。只加一次检验

$$
\boxed{\qquad \lambda\in H_{\lambda,t}(A_B\cap\lambda).\qquad} \tag{*}
$$

这可以完全在有界高度读出。任取 $u>t$，$k_\lambda$ 和 $k_t$ 均固定 $k_u(h)$，所以将 $k_t$ 先限制到这个高度就够了。

称此单次条件为 $\mathsf D(L)$。该名称只用于本篇及直接后续，不与第 32 篇的 $D(h,\theta)$ 混用。

## 三　检验本身产生共同测度

在 $h$ 上取第一行的导出测度

$$
U=\{X\subseteq h:h\in k_t(X)\}.
$$

它不依赖于 $t$。对 $s<t$ 和 $X\subseteq h$，

$$
k_s(X)= k_s(k_t(X)\cap h)= k_t(X)\cap k_s(h)
$$

给出所需等价。它是正规测度，非主性、完备性及对角交封闭均由临界点得到。沿 $k_\lambda$ 搬运用有界截段定义 $U$ 的等式，就有

$$
Y\in k_\lambda(U)\quad\Longleftrightarrow\quad
\lambda\in H_{\lambda,t}(Y)\qquad(Y\subseteq\lambda).
$$

因此 $(*)$ 等价于 $A_B\cap\lambda\in k_\lambda(U)$。

现在任取 $P\subseteq V_h$，在 $V_\lambda$ 上以 $k_\lambda(P)$ 作参数。截取所有 $\xi,i<\lambda$ 的 $K_i^\xi$ 到 $V_\lambda$。它们固定 $\lambda$，因为 $\lambda=K_\lambda^\xi(d_\xi)$ 且同行吸收。每张图都保持 $k_\lambda(P)$。

* 第一层用 $k_i k_\lambda=k_\lambda$。
* 对 $\xi>0$，由于 $d_\xi>h$，$K_i^\xi$ 固定 $P$，且保持第一行的图、固定下标 $\lambda$，所以固定 $k_\lambda(P)$。

先前层的限制仍被保持，$d_\xi<\lambda$ 由第 $\lambda$ 张图将它送到 $\lambda$ 得到。于是截塔是对 $k_\lambda(P)$ 的有效回应，端点集恰为 $A_B\cap\lambda$，属于 $k_\lambda(U)$。

这些都是 $V_L$ 内的集合判断。沿 $k_\lambda$ 把存在断言拉回，得到一座对 $P$ 的塔，端点集在 $U$ 中。对每个 $P$ 可以分别这样做，故

$$
\boxed{\mathsf T(h,U),\qquad V_L\models\mathrm{ZF}+\exists x,W\ \mathsf T(x,W).}
$$

这里不是把反射得到的存在判断合成一个函数。使所有输入对应的第一张图统一确定已经会违反第 36 篇。

## 四　一次检验还能覆盖任意高的目标

记 $S_0=\{\nu<L:k_\nu(h)=\nu\}$。由 $(*)$ 有 $S_0\cap\lambda\in k_\lambda(U)$。每张第二层图 $q=K_i^1$ 保持第一行的图、$S_0$，并固定 $U$，因为其临界点严格高于 $h$ 且是封闭高度。因此

$$
\tau=q(\lambda)\in S_0,\qquad S_0\cap\tau\in k_\tau(U).
$$

由于 $\lambda>d_1$，这些 $\tau$ 在 $L$ 内无界。对任意 $h+\omega\cdot3<\gamma<L$，取 $\tau>\gamma+\omega$。置

$$
e=k_\tau\restriction V_{\gamma+\omega},\qquad
k'_i=k_i\restriction V_{k_\tau(\gamma)}\quad(i<\tau).
$$

它们满足[第 34 篇](34-self-measure.zh-CN.md)的 $D^\circ(h,\gamma)$。$U_e=U$，$e(U)=k_\tau(U)$，新端点集为 $S_0\cap\tau$。全部见证都在 $V_L$。所以

$$
\boxed{V_L\models\mathrm{ZF}+\exists h,U\
\big(\mathsf T(h,U)\land Y^\circ(h)\big).}
$$

并且 $Y^\circ$ 的外图始终可以导出此处同一个 $U$。

## 五　待检查的风险

1. 条件 $(*)$ 不能无条件由两层相交来代替。后面一层的临界点导出的测度可能包含前面一层的端点，但与带指定下标搬运过来的 $k_\lambda(U)$ 是不同对象。
2. 限制到 $V_\lambda$ 时，原来做检验的 $\lambda$ 消失了。拿到 $\mathsf T(h,U)$ 没有自动得到更小的 $\mathsf D$。若证明了这种下降，则会反证整个候选。
3. 这里只是模型下界。尚未证明该条件相对一致。
