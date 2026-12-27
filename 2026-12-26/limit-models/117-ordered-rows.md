# 两种稀疏有序积前后相接的精确正规形

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 [104](104-sparse-comparison.md)、[114](114-converse-by-seeds.md) 的 $G$ 中，对非降无界列 $\vec h,\vec g$ 写

$$
      A=A(\vec h),\quad B=A(\vec g),\quad
      a,b:\omega\to\omega\text{ 分别递增枚举 }A,B .
$$

也容许有限非降列，对应余有限保留集。记 $\mathsf Q_{\vec h}$ 为相容有限前缀分布。写 $\mathsf Q_{\vec h}\otimes\mathsf Q_{\vec g}$ 时，取两行各自的有限前缀，并把第一行的量词全部放在第二行前面。每个变量仍只取有限前缀的像律。

**定理。** 令 $C=a[B]$，$\vec p$ 是保留位置为 $C$ 的唯一非降列。则

$$
                \mathsf Q_{\vec h}\otimes\mathsf Q_{\vec g}
                           \ \simeq\ \mathsf Q_{\vec p},             \tag{1}
$$

其中同构的两个方向逐坐标只读两行各自的有限前缀或输出的有限前缀。若 $H,G_0,P_0$ 为三列在 $n$ 以下（含 $n$）的计数函数，则

$$
                    P_0(n)=G_0(n)+H(n+G_0(n)).
$$

数式来自 $C$ 的递增枚举 $a\circ b$。两行都是无限行时，这里没有把第二行的第一个变量移动到一个有自然数下标的「第一行末尾」。也没有把 (1) 当作两个独立树强迫的直积。

## 1　联合种子

第一、第二行的稀疏种子分别记为 $\alpha_i,\beta_i$。按 [迭代 05](../iterations/05-sparse-iteration.md)，

$$
           \Pi_A\Pi_B=\Pi_C,\qquad \Pi_A(X[B])=X[C].
$$

第二式来自保留列的参数定义。于是

$$
  h=\Pi_A(\Pi_B|X_*):X[A]\to X[C],\qquad
           y_i=h(\alpha_i),\quad z_j=\Pi_A(\beta_j).
$$

对任意 $R\subseteq X_*^{l+m}$ 属于 $G$，记

$$
            D_R=\{t\in X_*^l:R_t\in\mathsf Q_{\vec g}|m\}.
$$

有限种子公式给出

$$
                t\in D_R
      \iff ((\Pi_B|X_*)\circ t,\vec\beta|m)\in\Pi_B(R).
$$

虽然后面的关系在 $P[B]$ 中计算，公式两边的各个集合参数均属于 $P$。对全称式施 $\Pi_A$，代入 $\vec\alpha|l$，再用第一行种子公式，得到

$$
            R\in(\mathsf Q_{\vec h}|l)\otimes(\mathsf Q_{\vec g}|m)
       \iff (\vec y|l,\vec z|m)\in\Pi_C(R).                        \tag{2}
$$

## 2　生成

对第二行令 $D_m,L_m,\vec b^{\,m}$ 如 104 §1，记 $\ell_m=L_m|X_*$。有

$$
       X[C]=\bigcup_m\Pi_A(\ell_m)[X[A]],\qquad
       \Pi_A(\ell_m)(\alpha_i)
           =(z_0^+\circ\cdots\circ z_{m-1}^+)^{-1}(y_i).
                                                                    \tag{3}
$$

这是把 $X[B]=\bigcup_m\ell_m[X_*]$ 和有限普通复合的求值公式沿 $\Pi_A$ 取像。若第二行只有有限项，就只用最后阶段，$L_m$ 为恒等。正延拓在 $X[C]$ 内计算。

给 $x\in X[A]$，取 $f\in P$ 使 $x=\Pi_A(f)(\vec\alpha|l)$。则

$$
       \Pi_A(\ell_m)(x)
              = \Pi_A(L_m(f))(\Pi_A(\ell_m)\circ(\vec\alpha|l)).
$$

由 104，$L_m(f)\in P[B]$ 可用 $\Pi_B$ 和有限个 $\beta_i$ 表示。于是等式右侧全部可用 $\Pi_C$ 及有限个 $y_i,z_j$ 表示。按 (3) 得 $X[C]$ 的全部生成。

与 $C$ 的标准种子相互作有限表示，按 (2) 得到 (1)，细节如 114 §4。有限第一行时，同一描述使用相应的有限种子；空行给恒等映射。

## 3　唯一性和限制

$\mathsf Q_{\vec p}$ 的任一保持相容前缀分布的有限读表自映射，逐项几乎处处为恒等。无限情形用 104 §2–3 的种子比较，直接从相容推前开始，不需要实际泛型。有限情形同理，令保留集余有限，稀疏图就是最后一个有限复合。比较图固定共尾的 $\lambda_{n+P_0(n)}$，在低秩上的局部 Kunen 检验使它固定 $Y$，从而也固定每个种子。两个方向有有限读表推前的非降正规形必相同，也可直接用 111 的序数计算。由此 (1) 的每个坐标在模零意义下均唯一。

有限多行的结论沿 (1) 归纳，保留枚举是相应的普通复合，任意加括号给出的变换按上述唯一性相同。即使某行最前面的有限个坐标对这一行自身的泛型扩张无影响，也不能由此认为在更早的一整行之后删去这些坐标只影响正规形的有限开头。例如取 $a(n)=2^n$，在第二行前增加一个零高度，原来 $b(n)$ 变成 $b(n)+1$，故合成枚举之差 $2^{b(n)}$ 无界。两种正规形甚至不能有共同泛型扩张，见 104 式 (5)。
