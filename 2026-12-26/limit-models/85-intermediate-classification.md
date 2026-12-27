# 有标模有限表与 ZF 中间模型的分类

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [78](78-normal-intermediate.md) 至 [84](84-small-profile-families.md)。仍在原来的外部 ZFC 加 I0 背景，$G=P[k]$，$\lambda_h=k^{\circ h}(\lambda)$，$d:\omega\to\omega$ 非降。在 $G$ 中给每个 $\lambda_h$ 一个非主正规测度 $U_h$，同高度使用同一个测度。设 $\vec u$ 为 $(U_{d_i})_i$ 的树 Prikry 泛型，$K=G[\vec u]$。特别可以取 [77](77-critical-model-order.md) 的任一列 $\vec u=\vec\rho_{\mathcal A}$。对外部理想的约定见 82 §4。

**定理。** 对任意传递 ZF 中间模型 $G\subseteq R\subseteq K$，取

$$
 \mathcal I_R=\{J\subseteq\omega:\vec u|J\in R\},\qquad
 O_{\mathcal I_R}=\langle[\vec u|J]_{=^*}:J\in\mathcal I_R\rangle.
$$

则

$$
 \boxed{\quad
    O_{\mathcal I_R}\in R
       \quad\Longrightarrow\quad
      R=L(X_*,k|\Theta,O_{\mathcal I_R}).
  \quad}                                                            \tag{1}
$$

这里 $R$ 不用满足任何预设的选择原理。当各高度在 $d$ 中的出现次数有共同的有限上界时，第 5 节将证明 (1) 的前提自动成立，此时 $R\mapsto\mathcal I_R$ 将全部这些中间模型与包含有限集的 $\omega$ 上理想按包含关系一一对应，允许全幂集为最大理想。

一般情形必须区分有标模有限表 $O_{\mathcal I_R}$ 和 82 式 (3) 中由 $R$ 自动给出的全体相应正规泛型列及其高度列 $B_R$。后者不标记这些列在 $\vec u$ 中对应哪些原始位置。下一稿给出固定高度的例子，其中相同的 $\mathcal I_R$ 可以对应不同模型。本文只处理按正规测度取的列扩张；没有把 (1) 应用于完整低图列或一般非正规测度。

## 1　怎样在 $R$ 中查候选

令 $\mathcal I=\mathcal I_R$，记 $S_{\mathcal I}=L(X_*,k|\Theta,B_R)$，$T_{\mathcal I}$ 为 (1) 最右边。由 82 §3 已有

$$
            S_{\mathcal I}\subseteq R,\qquad S_{\mathcal I}
                        \subseteq T_{\mathcal I},\qquad
                (\forall J\in\mathcal I)\ \vec u|J\in S_{\mathcal I}.
                                                                    \tag{2}
$$

假定 $O_{\mathcal I}\in R$，则 $T_{\mathcal I}\subseteq R$。为证反向，设 $z\in R,\ z\subseteq T_{\mathcal I}$，打算证明 $z\in T_{\mathcal I}$。以下用 83 §4、84 §5 带有标表的版本。给它取地面名字 $\tau$。按 80 §1、83、84 取实际滤子通过的条件及全部地面见证。用 $a$ 记固定根，用 $p$ 记 83 的齐次条件，用 $H_h$ 记 84 缩小后的大集。支撑记为 $S$，即在同一长度 $n>|a|$ 时，对 $p$ 合法的两个尾前缀 $s,t$，

$$
           s\sim t\quad\Longleftrightarrow\quad
                   (a^\frown s)|(S\cap n)=(a^\frown t)|(S\cap n).
                                                                    \tag{3}
$$

这里 $\sim$ 只比较同一尾强迫里剩余名字的纯相等。$S$ 在地面模型中。

固定 $n,\alpha$ 满足 84 式 (2)，即实际尾前缀 $r=\vec u|[|a|,n)$ 的各项至多为 $\alpha$，而 $u_n>\alpha$。稍后选取在 $R$ 中能列出的一列这样的下标和界。以下构造在 $R$ 内使用它所给的 $z,B_R,O_{\mathcal I}$ 及地面参数，不使用未知的实际前缀 $r$。

从 $\mathcal P_{n,\alpha}$ 里选候选 $s$。对每个 $J$ 使 $E_{n,\alpha,J}$ 非空，要求存在某个 $v\in\mathcal V_{n,\alpha,J}$，使 84 式 (1) 的整张真假表在**所有**涉及 $s$ 的条目 $\xi$ 上都给出 $s$ 那一端指定的方向。若 $s$ 是首端就要求 $\varepsilon_\xi$，若是末端就要求 $1-\varepsilon_\xi$。不涉及它的条目不受限制。对不同 $J$ 只需逐个满足这个存在量词，不要求在 $R$ 中作选择表。

这确实是 $R$ 内的检验。所有允许的 $v$ 若有无限域，都已按原序枚举出现在 $B_R$ 中，有限域时就在地面。解码 $\Phi$ 只用这些实参和相对可构造层的满足关系，其值在相应传递模型中一致。由 84 第 1 节，实际 $r$ 一定通过。取所有通过的

$$
                  (a^\frown s)|(S\cap n)
$$

构成的集合 $C_{n,\alpha}\in R$。

## 2　候选总数有统一的小界

令 $\mathfrak c=2^{\aleph_0},\ \nu=2^{\mathfrak c}$，在共同低秩中计算。则

$$
                      K\models |C_{n,\alpha}|\le\nu.              \tag{4}
$$

事实上，若两个候选给出不同的支撑限制，由 (3) 它们不等价，故有一个同时涉及二者的条目 $\xi$。在 $J_\xi$ 这一组，两端必须给出相反的要求。于是它们不可能用同一套各组真假表通过所有检验。

在 $K$ 中可对每个支撑限制取一个按地面良序最小的通过前缀。由 84 引理，每组至多有 $\mathfrak c$ 张不同的表，且有不依赖选择的实数编码。对这个前缀，在每组取最小的可用表码。上段就给出了从整个 $C_{n,\alpha}$ 到这些实数码族的单射。组数至多 $\mathfrak c$，所以

$$
                     |C_{n,\alpha}|\le\mathfrak c^{\mathfrak c}
                                          =2^{\mathfrak c}.
$$

并未在 $R$ 里选出任何真实的代表列。这里只在 $K$ 里估计一个已经属于 $R$ 的可良序集合。

## 3　由候选读回实际支撑

若高度无界，取全部充分晚的断点 $n$，即 $d_{n-1}<d_n$，令 $\alpha_n=\lambda_{d_{n-1}}$。由各项的高度区间和 84 的最终条件，满足其式 (2)。这些断点及各个界都能在 $G$ 中列出。

若高度最终固定且 $\mathcal I$ 只含有限集，82 §3 已证 $R=G$。否则固定一个无限 $J_0\in\mathcal I$。对充分晚的 $j\in J_0$ 取

$$
                     n=j+1,\qquad\alpha_n=u_j .
$$

实际尾列严格递增，故仍满足 84 式 (2)。而 $\vec u|J_0\in R$，所以这些点和界也在 $R$ 中组成一列。这一处只固定一个已经能在 $R$ 内取到的无限子列，并没有预先取得全部下标类的代表。

两种非平凡情形都得到 $R$ 中的一列 $C_{n,\alpha_n}$，所取 $n$ 无界。给每个这样的集合按有限序数元组的地面良序排列。由 (4)，其序型小于 $\nu^+$，而 $\nu^+<\lambda$。在 $K$ 中把实际 $\vec u|(S\cap n)$ 在这些集合中的序号依次写下，所得可数序数列属于 $V_\lambda^K=V_\lambda^G$，故已在 $G$。以它作为地面参数，在 $R$ 内可逐一取回所有这些实际限制，再取并。于是

$$
                           \vec u|S\in R,\qquad S\in\mathcal I.    \tag{5}
$$

## 4　完成有标情形

由 (5) 和 $z\subseteq T_{\mathcal I}$，直接应用 80 式 (7)，得 $z\in T_{\mathcal I}$。归纳于秩就得 (1)。

若仅知 $B_R\in R$，同一个证明用 83、84 的无标版本仍给出

$$
                   z\in R,\ z\subseteq S_{\mathcal I}
                             \ \Longrightarrow\ z\in T_{\mathcal I}.
                                                                    \tag{6}
$$

这是因为此时同样得到 (5)，而 $S_{\mathcal I}\subseteq T_{\mathcal I}$。不能直接把 (6) 右边换成 $S_{\mathcal I}$。80 式 (8) 的最终反读要对给定 $J$ 使用满足 $v=^*\vec u|J$ 的参数。只知道某个 $v$ 是具有相应高度的子泛型列，并不足以检验这个条件。

此外，对任意地面集合 $E$，由 78 已有

$$
       \mathcal P(E)\cap S_{\mathcal I}
           =\mathcal P(E)\cap R
           =\mathcal P(E)\cap T_{\mathcal I}
           =\bigcup_{J\in\mathcal I}\big(\mathcal P(E)\cap G[\vec u_J]\big).
                                                                    \tag{7}
$$

这里用 (2) 及 80 式 (2) 保证三模型的理想相同。即使 (1) 前提未知，(7) 也成立。

## 5　各高度只有有界有限多个位置时

设存在 $b<\omega$ 使 $|d^{-1}\{h\}|\le b$ 对每个 $h$ 成立。给 $l<b$，按从零起计数，令 $a_l(h)$ 为高度 $h$ 第 $l$ 个位置，定义在确有该位置的 $D_l\subseteq\omega$ 上。令

$$
       \mathcal I_l=\{E\subseteq D_l:a_l[E]\in\mathcal I\}.
$$

这些数据在 $G$ 中。以下在 $S_{\mathcal I}$ 内对 $l$ 归纳，同步识别所有

$$
                    C_{l,E}=[(u_{a_l(h)}:h\in E)]_{=^*},
                                      \qquad E\in\mathcal I_l.     \tag{8}
$$

有限 $E$ 时取所有在各高度合法的值组成的函数集即可。

设已识别较小 $l$ 的类。对无限 $E\in\mathcal I_l$，用 $B_R$ 中高度列正好是 $E$ 的递增枚举的各个泛型，按 $E$ 重编号，得到候选 $v$。对每个 $j<l$ 和 $F\subseteq E$ 属于 $\mathcal I_j$，要求

$$
              (\forall^* h\in F)\quad v(h)>w(h)
                                  \qquad(w\in C_{j,F}).
$$

这是模有限条件，换 $w$ 的代表不影响它。实际的第 $l$ 列满足此条件。另一方面，对任一通过的候选，由 82 式 (1) 知充分晚时 $v(h)$ 都是某个高度 $h$ 的实际位置值。如果无限多次用了更早的位置，则有某个固定 $j<l$ 被使用无限多次，设这些高度的集合为 $F$。因 $\vec u|a_j[F]$ 可由 $v|F$ 直接恢复，而且 $F$ 作为实数在 $G$，故 $F\in\mathcal I_j$。此时上式不可能成立。

所以通过检验的候选都最终逐点大于等于实际第 $l$ 列。其最终逐点序的最小等价类正是 (8)。这一识别只用先前已识别的整张表，候选及其模有限改动都在 $B_R$ 中，因此可在 $S_{\mathcal I}$ 以替代公理同时对每个 $E$ 得出 (8)。

最后把 $J\in\mathcal I$ 按 $b$ 个可能的 $l$ 拆开。每个分量的模有限类已给出，有限次拼接后得到唯一的整个模有限类。故 $O_{\mathcal I}\in S_{\mathcal I}$，由 (1)、(2) 得

$$
                           R=S_{\mathcal I}=T_{\mathcal I}.
$$

用 80 的格公式及 81 的选择阈值，即得定理所述分类。
