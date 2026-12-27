# 不同长度的有序块给出新的纯底模嵌入

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [71](71-shifted-measures.md) 的符号。设块 $S_i$ 严格分开，$|S_i|=d_i+1$，其中 $d_i$ 非降，$\delta=\sup_i d_i\le\omega$。记

$$
                y_i=q_{d_i,\delta}(p_i),\qquad
                    R=G_\delta[\vec y].
$$

**定理。** $\vec y$ 是 $G_\delta$ 上 $Q_\delta$ 的树 Prikry 泛型。存在一个在原始 $N$ 中可定义的初等嵌入

$$
                  H:M\longrightarrow R\subseteq M
$$

满足

$$
 \begin{gathered}
      H(\vec x)=\vec y,\qquad H(\lambda)=\lambda_\delta,\qquad
      H(\kappa_i)=\rho_i,\qquad H(\Theta)=\Theta,\\
      H(X_*)=X_*^{(\delta)},\qquad
      H(k|\Theta)=k_\delta|\Theta,\qquad H(G)=G_\delta .
 \end{gathered}                                                     \tag{1}
$$

关于类的像指其定义的像。特别

$$
 R=L(X^{\vec S}),\qquad X^{\vec S}=(V_{\lambda_\delta+1})^R,\qquad
                 (V_{\lambda_\delta})^R=(V_{\lambda_\delta})^{G_\delta}.
                                                                    \tag{2}
$$

$\delta=\omega$ 时底板高度就是 $\lambda_*$。[73](73-expanded-block-limit.md) 将提升到全扩张模型，给出 $X^{\vec S}$ 上方的真见证。

## 1　精确截面与泛型

在 $G_\delta$ 中考虑递增的初等子类

$$
       \mathscr C_i=q_{d_i,\delta}\big[G_{d_i}\cap\mathscr R_{b_i}\big].
$$

这些类可在 $N$ 作外部比较。$G_{d_i}$ 在 $G$ 内由 $\mathscr R_0$ 中的参数定义，故交的初等性由公式对该类的相对化得到。所有有限步 $q_{a,b}$ 都在 $G$ 内由这些参数及自然数定义，因此 $i<i'$ 时

$$
    q_{d_i,d_{i'}}[G_{d_i}\cap\mathscr R_{b_i}]
                    \subseteq G_{d_{i'}}\cap\mathscr R_{b_{i'}}.
$$

故 $\mathscr C_i$ 递增。它们穷尽 $G_\delta$。事实上每个给定对象有某个有限阶段 $e\le\delta$ 的代表，这个代表也属于某个 $\mathscr R_r$。取 $d_i\ge e,\ b_i\ge r$ 即可。它们都含 $Q_\delta,Z_\delta$，且 $\mathscr C_i$ 包含全部 $y_h$（$h<i$），因为计算它们所用的 $x$ 下标都小于 $b_i$。

由 71 式 (5)，沿 $q_{d_i,\delta}$ 有

$$
       B\in\mathscr C_i,\ B\subseteq Z_\delta
                  \quad\Longrightarrow\quad
                        (y_i\in B\iff B\in Q_\delta).             \tag{3}
$$

这条规则可直接证明泛型性。用 [18 §1](18-projected-generics.md) 的树强迫 $\mathbb T(Q_\delta)$。对任一稠密集，将能作该集中某棵树的根的前缀标秩零，再按有测度一的后继已获较小秩标新秩，直至稳定。未标者若有即给出与稠密性矛盾的条件。取足够晚的 $i$，则稠密集、标秩表、实际前缀都在 $\mathscr C_i$。若秩为正，由 (3) 下一项将秩严格降低。故必到达零秩。在当前的初等子类中取相应的树，所有后续实际项都由 (3) 落在树上。由此得到 $\vec y$ 泛型。没有同时为各个零秩前缀选择树。

本论证也适用于删去有限开头并在前面放入任意固定的有限列。只需在足够晚的位置让所有有限参数落在相应子类中。若 $\delta<\omega$，则 $d_i$ 最终常值为 $\delta$，把后段的 $\mathscr C_i$ 换成 $\mathscr R_{b_i}$，用 71 式 (5)，也得 $\vec y$ 在 $G$ 上为同一个 $Q_\delta$ 的树泛型。

## 2　从种子表示取初等映射

对 $A\in\mathscr R_0,\ A\subseteq Z^l$，有

$$
    (y_{i_0},\ldots,y_{i_{l-1}})\in q_{0,\delta}(A)
                        \iff A\in Q^{\otimes l}
                         \quad(i_0<\cdots<i_{l-1}).               \tag{4}
$$

因为 $q_{0,\delta}(A)$ 属于每个 $\mathscr C_i$，按 (3) 依次消去最后变量，得到 $q_{0,\delta}(A)\in Q_\delta^{\otimes l}$，再用初等性。

依 71 式 (2) 定义

$$
 K\big(\widehat I_0(f)(x_0,\ldots,x_{r-1})\big)
            = q_{0,\delta}(\widehat I_0(f))(y_0,\ldots,y_{r-1}).
                                                                    \tag{5}
$$

对任一固定公式和有限多个此类代表，在 $G$ 中取相应真值集合 $A\subseteq Z^l$，其中用同一最长前缀，忽略不需要的参数。这个真值集合在 $\mathscr R_0$ 中。由 71 式 (1) 及 (4)，两边同时满足公式。对等号即为良定义，并得 $K:G\to G_\delta$ 初等。公式也给出 $K(x_i)=y_i$，且 $K$ 在 $\mathscr R_0$ 上按 $q_{0,\delta}$ 作用。

原来的 $\vec x$ 也按第 1 节的精确截面论证为 $G$ 上 $\mathbb T(Q)$ 的泛型，其扩张正是 $M$。记两边实际滤子为 $U,V$。每个被 $\vec x$ 通过的条件，其根及全部更长的实际有限前缀在取 $K$ 后都是 $\vec y$ 的相应前缀。所以 $K[U]\subseteq V$。定义

$$
                         H(\tau_U)=K(\tau)_V\quad(\tau\in G).
$$

由强迫定理，任一真公式都由 $U$ 中某个条件强迫，再经 $K$ 搬到 $V$ 中，故得良定义和初等性。$H$ 限于 $G$ 就是 $K$，又把泛型列送到泛型列。所有构造都可在 $N$ 内对给定集合参数计算，代表式无需指定代表的统一选择函数。

## 3　确定目标

$\lambda,\Theta,X_*,k|\Theta$ 皆由 $\widehat I_0$ 给出，故由 (5) 得 (1) 中相应的像。每个 $p_i$ 的临界点 $\rho_i<\lambda_{d_i}$，故 $q_{d_i,\delta}$ 不移动它。因 $\kappa_i=\operatorname{crit}x_i$，得到 $H(\kappa_i)=\rho_i$。此外 $G=L(X_*,k|\Theta)$ 作为类的定义被送到 $G_\delta$。$G_\delta\subseteq G\subseteq M$，而 $\vec y\in M$，因为 $G$ 中可用内部迭代计算所需的 $q_{d_i,\delta}$ 在低对象上的值，并且 $\vec x\in M$。因此 $R\subseteq M$。

最后将 $M=L(V_{\lambda+1})$ 及 $V_\lambda^M=V_\lambda^G$ 的相应内部陈述施 $H$，得 (2)。在 $R$ 中，$\lambda_\delta$ 具有可数共尾度，且 $q_{0,\delta}(\lambda_*)$ 的大小为 $\lambda_\delta$，后者由 [迭代 09 §1](../iterations/09-first-limit-enlargement.md) 的枚举或对其内部陈述取像。若 $0<\delta<\omega$，这给出在 $G$ 与 $M$ 之间保持全部 $V_{\lambda_\delta}$ 而使 $\lambda_\delta$ 奇异的扩张 $G[\vec y]$，见下一段的低秩比较。纯底模 $R$ 自身是 $G_\delta$ 上的扩张。

有限 $\delta$ 时，$G[\vec y]$ 和 $R$ 有相同的 $X_*$ 子集。确实 $G,G_\delta$ 在这些子集上一致，树强迫本身也相同。一个子集名对各个 $u\in X_*$ 的决定表，以有限前缀为下标，记录有同根条件强迫 $u$ 属于该名字的情形。此表可由一个 $X_*$ 子集编码，故属于 $G_\delta$。在真实泛型前缀上，对每个 $u$ 看最终真值即可。因为一旦通过某个决定条件，随后每个实际前缀都有相同的决定条件可取，且同根条件不能强迫相反结论。这使原来在 $G[\vec y]$ 的子集也在 $R$。低于 $\lambda_\delta$ 的秩段及 $\lambda_\delta$ 上方的第一层由此一致，用 (2) 和按秩归纳即可。
