# 扩张里全部正规泛型列的识别

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [78](78-normal-intermediate.md) 的记号。地面模型 $G=P[k]$，$\lambda_h$ 上取非主正规测度 $U_h$。高度列 $d:\omega\to\omega$ 非降，$\vec u$ 为 $(U_{d_i}:i<\omega)$ 的树泛型，$K=G[\vec u]$。以下 $d,e$ 可以最终恒定，也可以无界。同高度总用同一个测度。

## 1　泛型列不会引入额外的点

给另一非降列 $e:\omega\to\omega$ 和 $K$ 中的
$\vec v\in\prod_i\lambda_{e_i}$。有下列三项等价。

1. $\vec v$ 为 $G$ 上 $(U_{e_i}:i<\omega)$ 的树泛型。
2. $\vec v$ 最终严格递增，且对 $G$ 中的每一列 $H_h\in U_h$，充分晚的每个 $v_i$ 都属于 $H_{e_i}$。
3. 有 $m<\omega$ 及 $G$ 中严格递增的 $f:[m,\omega)\to\omega$，使

$$
                     e_i=d_{f(i)},\qquad v_i=u_{f(i)}
                                          \qquad(i\ge m).          \tag{1}
$$

使用尾部定义的 $f$，以便容许一个新加的有限开头。$e$ 及所有自然数编码都在 $G$ 内，由 [81 §2](81-ideal-choice.md) 的低秩保持。第一项推出第二项，由把树的所有后继同时限制在给定大集并要求其大于先前各项得到。第三项推出第一项，由 [77 §1](77-critical-model-order.md) 的子列投影及任意给定有限前缀下的树尾同构。

为证第二项推出第三项，取 $\vec v$ 的地面名字 $\tau$。给任意条件，保持其根 $a$，用 78 §1 将树加强为按高度取大集的递增列条件。对每个合法尾前缀 $s$ 及 $i<\omega$，定义

$$
                 F_i(s)=\alpha
$$

若有一个根为 $a^\frown s$ 的条件强迫 $\tau(i)=\check\alpha$。只取 $\alpha<\lambda_{e_i}$；若不存在就用一个空标记。条件同根相容，故定义良好。

现取一个额外变量 $\xi$ 属于高度 $e_i$，要求不同于 $s$ 的各项。对每个给定的 $i$、长度和插入位置，把按高度与大小排列的合并元组按

$$
                              F_i(s)=\xi
$$

是否成立着色。用 78 §2 同时齐次化所有这些要求，取大集 $H_h\in U_h$。颜色只能是否定，因为同一种次序型有实现可以只改变插入值 $\xi$ 而保持全部 $s$ 不变。故凡 $s$ 按这些大集取值，都有

$$
                F_i(s)\in H_{e_i}\quad\Longrightarrow\quad
                             F_i(s)\in\operatorname{ran}s.        \tag{2}
$$

高低不同的各 $H_h$ 已限制在两两不交、按高度递增的序数区间内。

这个加强对任意条件可作，故实际滤子通过其中某个。对每个 $i$，可将实际前缀取到足够长使 $F_i(s)=v_i$，由决定值的真值引理。第二项保证充分晚的 $v_i$ 属于 $H_{e_i}$，再由 (2) 知它取自原尾列且对应高度相同。两列在相应尾部都严格递增，所以有 (1)。证毕。

## 2　一个不依赖子列原下标的参数

固定任意含 $G$ 的传递 ZF 内模型 $R\subseteq K$，置

$$
 \begin{aligned}
     \mathcal I_R
         &=\{J\subseteq\omega:\vec u|J\in R\},\\
     B_R &=\{(e,\vec v)\in R:e\text{ 非降且 }\vec v
         \text{ 为 }G\text{ 上相应高度列的树泛型}\}.
 \end{aligned}                                                     \tag{3}
$$

此处及以下将 $\mathcal I_R$ 作为 $G$ 中的参数，说明其存在所需的外部解释见第 4 节。下标自然数集均取自共同的 $\mathcal P(\omega)$。模型 $R$ 内可直接用 $X_*,k|\Theta$、地面测度列及是否通过全部地面稠密集定义 $B_R$。这是一个集合，故 $B_R\in R$。它只记录新的高度列 $e$ 和实际值，并未附上 (1) 中的原下标函数。

对任意 $G$ 中含所有有限集的理想 $\mathcal I$，定义 $\mathscr B_{\mathcal I}(\vec r)$ 为所有 $(e,\vec v)$，要求 $e$ 非降，$\vec v\in\prod_i\lambda_{e_i}$，且对某个 $m,f$ 如 (1) 有

$$
                    \operatorname{ran}f\in\mathcal I,\qquad
            e_i=d_{f(i)},\quad v_i=r_{f(i)}\quad(i\ge m).
$$

取 $\vec r=\vec u$ 时，第 1 节给出

$$
                       B_R=\mathscr B_{\mathcal I_R}(\vec u).      \tag{4}
$$

确实若 $\vec v\in R$，用地面参数 $f$ 就在 $R$ 取到了相应的 $\vec u|\operatorname{ran}f$。反过来只加有限开头即可。重要的是

$$
      \vec r=^*\vec r'\quad\Longrightarrow\quad
              \mathscr B_{\mathcal I}(\vec r)=
                              \mathscr B_{\mathcal I}(\vec r').    \tag{5}
$$

这对后续的同一尾强迫中两次拼接也成立。

## 3　两个参数模型

令 $\mathcal I=\mathcal I_R$，这是理想，因取子列和合并两列都可在 $R$ 内用地面下标集计算。记

$$
       S_{\mathcal I}=L(X_*,k|\Theta,\mathscr B_{\mathcal I}(\vec u)).
$$

显然

$$
            G\subseteq S_{\mathcal I}\subseteq R,\qquad
                      S_{\mathcal I}\subseteq T_{\mathcal I}       \tag{6}
$$

其中 $T_{\mathcal I}$ 用 [80 式 (1)](80-ideal-intersections.md)。后一包含因模有限表可直接计算所有允许的最终子列。对每个 $J\in\mathcal I$，

$$
                           \vec u|J\in S_{\mathcal I} .           \tag{7}
$$

无限时将 $d|J$ 及 $\vec u|J$ 按原序枚举，就是 $\mathscr B_{\mathcal I}(\vec u)$ 中的一对。有限时显然。由 80 式 (2)，$S_{\mathcal I}$ 对保留哪些子列也恰好给出 $\mathcal I$。

若 $\mathcal I_R$ 只含有限集，已经有 $R=G$。否则若 $z$ 是 $R\setminus G$ 中秩最小的一个对象，则 $z\subseteq V_\alpha^G$ 对某个 $\alpha$ 成立。由 78 式 (1)，$G[z]$ 由某个无限子列生成，违背此假设。

后续各稿将证明已有整张模有限表时 $R=T_{\mathcal I}$，并在各高度的重复次数有共同有限上界时去掉此条件。实质问题是 $R$ 虽有每个 $J\in\mathcal I$ 的实际子列，却未必预先有一张同时给出它们或其模有限类的表。

## 4　外部范围

在本组原始 ZFC 加 I0 的工作背景中，$\vec u$ 可取 77 的各个临界点列，$K\subseteq M$。外部、$M,G$ 共享 $V_\lambda$，因而外部取出的任意 $\omega$ 的子集族都是 $G$ 的成员。对这里讨论的任意中间模型，只要通常那样把它作为外部可用的类，(3) 的第一项就给出 $G$ 中的一个理想。若另在更大外部宇宙讨论抽象的树强迫扩张而不预设这个低秩一致性，则在本文及后续分类中明确要求外部定义的 $\mathcal I_R\in G$。内部 $G\subseteq K$ 的低秩一致本身不用于推断更大外部宇宙的实数族与 $G$ 一致。
