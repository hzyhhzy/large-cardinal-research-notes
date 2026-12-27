# 真见证把一条保留根子列送到另一条就足够

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿给 [107](107-lift-from-generics.md) 的逆向。非降无界高度列 $\vec h,\vec g$ 已固定。用 [104](104-sparse-comparison.md) 的

$$
  A=A(\vec h),\qquad B=A(\vec g),\qquad
  P=L(X_*),\quad G=P[k],\quad Y=V_{\lambda_*}^P,\quad
  \vec t=(t_i^\omega:i<\omega).
$$

$\vec t_A,\vec t_B$ 都按各自保留位置递增枚举。第二轮的扩张极限为 $S:G\to G_\omega$，其起始见证在极限的像为 $S(k)$，基底为 $X_{**}=S(X_*)$。$P[C]=G_\omega[\vec t_C]$，$X[C]=(V_{\lambda_*+1})^{P[C]}$。

**定理。** 假定有 $U:P\to P$，为恒等，或是 $G$ 中 $H_*$ 真见证的 proper 延拓，满足

$$
        U(X_{**})=X_{**},\qquad U(S(k))=S(k),\qquad
                      U(\vec t_B)=\vec t_A.                        \tag{1}
$$

保持极限见证可用其低码表述。则 $\mathbb T(\vec h),\mathbb T(\vec g)$ 有共同泛型扩张。更具体地，令 $c=U|Y$ 为平坦低码，$\mu_U$ 是由 $U,c$ 导出的 $X_*$ 上种子测度。恒等时取相应主测度。则有双向有限读表给出

$$
       \boxed{\quad
         \bigotimes_{i<\omega}Q_{h_i}
              \ \simeq\
           \mu_U\otimes\bigotimes_{i<\omega}Q_{g_i} .
       \quad}                                                       \tag{2}
$$

含义始终是 [112](112-prefix-criterion.md) 所说的有限前缀分布及两个复合逐项几乎处处恒等。这里的 $\mu_U$ 是标准低种子测度，不预先要求它等价于某个有限高度积。

## 1　稀疏图的等式

首先

$$
               U\Pi_B=\Pi_A,\qquad U(X[B])=X[A].                  \tag{3}
$$

由 [24 式 (9)](24-finite-factorization.md) 在第二轮的应用，$U$ 逐点固定 $S[G]$。两张稀疏图也如此，因为各有限删项均逐点固定该类，取 [迭代 05 §2](../iterations/05-sparse-iteration.md) 的稳定值即可。$G_\omega$ 中每个元素由 $S[G]$ 和有限多个 $t_i$ 通过求值得到。$U\Pi_B$ 和 $\Pi_A$ 都把 $\vec t$ 送到 $\vec t_A$，所以它们在 $G_\omega$ 上相同。再用 $P=G_\omega[\vec t]$ 中的名字求值即得第一式。第二式由在 $P$ 内从极限参数和保留根子列一致定义的 $X[C]$ 得出。没有把 $U[P[B]]$ 当作整个 $P[A]$。

对 $\vec g$ 记 $D_m,L_m,\vec b^{\,m}$ 如 104 §1，使得

$$
 \Pi_B=L_mD_m,\qquad \beta_i=L_m(b_i^m)\ (i<m),\qquad
                     X[B]=\bigcup_m L_m[X_*].
$$

写 $\delta_m=D_m|X_*,\ \ell_m=L_m|X_*,\ \pi_B=\Pi_B|X_*$。这些均为 $P$ 中的集合函数。计算它们先在 $G$ 中取低图，图在 $Y$ 上的限制有 $X_*$ 平坦码，在 $X_*$ 的作用为正延拓。低图及其作用表的可数列也能编码于 $P$，用 $P,G$ 对 $X_*$ 幂集的一致性。令

$$
       h=U(\pi_B):X_*\to X[A],\qquad
       \gamma=h(c),\qquad \zeta_i=U(\beta_i).
$$

由于 $U(X_*)=X_*$，这些定义都在同一 $P$ 中有意义。此处 $h$ 是集合函数的初等像，不是复合 $U\circ\pi_B$。

## 2　联合分布

对 $R\subseteq X_*^{1+m}$ 在 $G$ 中，$R$ 亦在 $P$ 中。令

$$
 H_R=\{z\in X_*:(\delta_m(z),\vec b^{\,m})\in D_m(R)\}.
$$

由有限积种子判据，

$$
        H_R=\{z:R_z\in\bigotimes_{i<m}Q_{g_i}\}.
$$

现在沿 $U$ 取像。因 $H_R$ 的第一个定义只用 $P$ 参数，有

$$
 \begin{aligned}
 R\in\mu_U\otimes\bigotimes_{i<m}Q_{g_i}
 &\iff c\in U(H_R)\\
 &\iff (U(\delta_m)(c),U(\vec b^{\,m}))\in U(D_m(R))\\
 &\iff (\gamma,\vec\zeta|m)\in\Pi_A(R).
 \end{aligned}                                                      \tag{4}
$$

最后一步使用

$$
 (z,\vec y)\in D_m(R)
 \iff (\ell_m(z),\ell_m\circ\vec y)\in\Pi_B(R)
 \quad (z\in X_*,\ \vec y\in X_*^m)
$$

沿 $U$ 的像，以及 $h=U(\ell_m)U(\delta_m)$ 和 (3)。这里没有对 $U$ 的外在高层类图求像，也不用在 $\mu_U$ 与某个 $Q_{g_i}$ 之间交换积分。

## 3　低种子生成全部 $X[A]$

我们证明

$$
    X[A]=\{\Pi_A(f)(\gamma,\vec\zeta|m):
             m<\omega,\ f:X_*^{1+m}\to X_*,\ f\in P\}.             \tag{5}
$$

使用有限项时可一并代入多个有限前缀，并把嵌套的求值并为一张函数。非预期输入补默认值。这里还允许用 $X_*$ 中给出的低图的正延拓和存在时的唯一原像，因为这两种操作都由相应基底一阶定义。

先有 $X[A]=\bigcup_m U(\ell_m)[X_*]$，这是 §1 最后一条并集公式沿 $U$ 的像。固定 $m$ 及任一 $x\in X_*$。由 proper 表示取 $f:X_*\to X_*$ 属于 $P$ 使 $x=U(f)(c)$。取

$$
                         y_m=U(\ell_m)(c).
$$

由 $L_m$ 对求值的保持性沿 $U$ 取像，得

$$
                      U(\ell_m)(x)=U(L_m(f))(y_m).                \tag{6}
$$

一方面，$L_m(f)\in P[B]$ 由 104 式 (2) 可用某个 $\Pi_B(f')$ 在有限个 $\beta_i$ 上求值得到。因此 $U(L_m(f))$ 用 $\Pi_A(f')$ 及相应 $\zeta_i$ 可得。此处 $f'$ 可以取值为函数，最后再按 (6) 合成，所得单张函数的输出才要求在 $X_*$ 中。

另一方面，由 [111 §1](111-ordinal-law.md) 的有限复合公式，在 $X_*$ 上有

$$
                       \delta_m=(b_0^m)^+\circ\cdots
                                      \circ(b_{m-1}^m)^+ .
$$

沿 $L_m$ 搬运求值关系，再对所得的集合参数断言施 $U$，得到

$$
              \gamma=\zeta_0^+\circ\cdots\circ\zeta_{m-1}^+(y_m).
$$

此处正延拓解释在 $X[A]$ 上，输入、输出和各个中间值均在 $X[A]$。故可从 $\gamma,\vec\zeta|m$ 唯一反读 $y_m$。合并即得 (5)，反向包含由求值闭合直接成立。

## 4　取读表和共同泛型

按 104 式 (2)，$X[A]$ 也由 $\Pi_A$ 及 $\vec h$ 的标准种子生成。用这个表示和 (5)，将两列种子逐项写成对方的有限前缀项。这些项可在 $G$ 中用可数选择合成两张读表。具体所需的集合函数都是 $P$ 的 $X_*$ 有限幂间函数，可在 $G$ 中组成一个集合；用到的稀疏图在这些参数上的限制同样可在 $G$ 中求得。

两个种子判据 104 式 (2) 和本稿 (4) 分别给出两个方向的推前。对两个方向的复合，每一项在相应真实种子上都回到原值，故逐项在相应有限分布下几乎处处回到原值，得 (2)。

$\mu_U$ 在 $G$ 中允许几乎处处选择。对见证域为 $X_*$ 的关系，用 $U$ 和种子 $c$ 反映一项见证并取 proper 表示。一般集合见证域先用序数和 $X_*$ 覆盖，每个输入取最小可用序数码，再在 $X_*$ 上选择，见 [101 §1](101-infinite-permutations.md)。于是由 [113 §3](113-prefix-selection.md)，把目标高度列临时改成在 $\vec g$ 前面加一个任意高度，便有共同泛型扩张。删去这一项后仍是 $\vec g$ 泛型，且不改变扩张，因首项本来就在 $G$ 中。这就证明了定理。

同样可以任意增减两列各自的有限开头。与 107 合并，对非降无界高度列，存在相同扩张的两条泛型，当且仅当**各自删去某个有限开头后**出现 (1) 的真见证或恒等。没有断言两条任意指定的泛型生成相同模型，也没有从这个等价条件得出高度列最终逐项相同。
