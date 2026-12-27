# 由有界种子生成的底集检验有限支撑

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [55](55-bounded-seed-factors.md)、[57](57-i1-bounded-ultrapower.md)、[58](58-exact-bounded-intersection.md)。写 $B(y)=[y^+[X_*]]_Y$，其中 $y\in X_*$ 是 $Y$ 上临界列共尾于 $\lambda_*$、自然延拓在 $X_*$ 上初等的低图。以下不假定 $y$ 有高层真提升。$B_i=B(x_i)$，$R_A=\bigcap_{i\in A}B_i$。若 $y\in X_*$，记

$$
                     S(y)=\{i:y\notin B_i\}.
$$

此集有限。由 $Y$、$X_*$ 上一阶可定义的单值运算在 $X_*$ 中取闭包，用 $\langle D\rangle$ 表示由 $D\subseteq X_*$ 和 $Y$ 生成的闭包。这里包括唯一存在时求原像等运算，不使用序数良序替任意非空集合指定成员。

## 1. 并的闭包

对任意 $A,E\subseteq\omega$ 有

$$
                 \langle R_A\cup R_E\rangle=R_{A\cap E}.
                                                                    \tag{1}
$$

向右由 $R_{A\cap E}\prec X_*$。若 $A,E$ 不同，令 $i=\min(A\triangle E)$，例如 $i\in A\setminus E$。置

$$
             D=A\setminus\{i\},\qquad
             t=g_{A\cap i}(x_i)=g_{E\cap i}(x_i).
$$

则 $t\in R_E$。事实上 $t\in R_{E\cap i}$，且任一 $j>i$ 的 $B_j$ 都含 $x_i$ 和先前的全部低图，故也含 $t$。此外

$$
                           t^+[R_D]\subseteq R_A
$$

由 [56 式 (4)](56-single-deletion-models.md) 及 [58 §3](58-exact-bounded-intersection.md) 的删项公式。故用 $t$ 对 $R_A$ 各元求存在时的唯一原像，即有 $R_D\subseteq\langle R_A\cup R_E\rangle$。对称情形完全相同。

从小到大重复删除一侧独有的下标。对任一 $z\in R_{A\cap E}$，作到两侧在 $S(z)$ 所在的有限段上一致，此时 $z$ 已在两侧底集中，故属于原闭包。这证明 (1)。

## 2. 每张低图的有限支撑

对一个低图 $y$，考虑检验

$$
                         R_A\subseteq B(y).
                                                                    \tag{2}
$$

若它对某个 $A$ 成立，则存在唯一最小的有限集 $F(y)$，且

$$
 \begin{aligned}
                   R_E\subseteq B(y)
                   &\iff F(y)\subseteq E ,\\
                F(y)\cap S(y)&\ne\varnothing .
 \end{aligned}                                                     \tag{3}
$$

具体取 $r$ 使 $y\in I_r[X]$。先证 (2) 蕴涵 $R_{A\cap r}\subseteq B(y)$。给 $z\in R_{A\cap r}$，取严格递增 $f:\omega\to\omega$ 逐点固定 $r$ 且 $f(r)>\max(S(z)\cup\{0\})$。则 $z\in R_{f[A]}$。由 [58 式 (4)](58-exact-bounded-intersection.md) 的稀疏初等映射有 $\Pi_f(y)=y$、$\Pi_f(R_A)=R_{f[A]}$ 及 $\Pi_f(B(y))=B(y)$。这些集合的构造在目标中使用相同的 $X_*,Y$。故 $z\in B(y)$。

这样只需在 $r$ 的各子集上检验。由 (1) 及 $B(y)\prec X_*$，两次成功的下标集的交仍成功。于是有唯一最小的成功集，它就是 $F(y)$。由 57，$y\notin B(y)$，因此 $y\notin R_{F(y)}$，证明 (3) 的第二行。若无任何 $A$ 成功则不定义 $F(y)$。

并且对任意严格递增的 $f$ 有

$$
                         F(\Pi_f(y))=f[F(y)] .
                                                                    \tag{4}
$$

正向包含如上。反向若某个真子集成功，它为 $f[L]$，其中 $L\subsetneq F(y)$，沿 $\Pi_f$ 反映即知 $L$ 成功，矛盾。因这里只用有限删除集，成功性在稀疏目标和原模型中按同一 $X_*$、同一有限多张低图计算。

## 3. 有限前缀的识别

令 $\mathscr B$ 为 $P$ 中的一个集合，其成员是 $X_*$ 的子集。若 $C\in\mathscr B$，不要求它由某个低图定义。事实上有

$$
              R_A\subseteq C\quad\Longleftrightarrow\quad
                     (\exists n<\omega)\ R_{A\cap n}\subseteq C .
                                                                    \tag{5}
$$

因为 $C\in P$，可取 $r$ 使 $C\in I_r[M]$。对所有 $i\ge r$ 有 $J_i(C)=C$，从而对固定 $r$ 的任意稀疏映射 $\Pi_f$ 有 $\Pi_f(C)=C$。用 §2 原证明逐个处理 $z\in R_{A\cap r}$ 即得。这里没有要求 $C$ 在稀疏目标中仍由同一个定义给出，直接用它作为参数。相同证明对每个 $C\in G$ 也适用，因为 $G$ 的 $X_*$ 子集都在 $P$ 中。

故在 $P[R_A]$ 内，$R_A$ 可给出 $\mathcal P^P(X_*)$ 上的一个滤子

$$
                      \mathcal H_A=\{C\in\mathcal P^P(X_*):R_A\subseteq C\}.
$$

在 $M_A$ 中这滤子恰由递减的有限前缀底集 $R_{A\cap n}$ 生成。反过来其交就是 $R_A$。这不保证一组可数生成元已在 $P[R_A]$，也不保证能读回整列原根。

## 4. 关于 (3) 的适用范围

对原来真根的低图，$F(x_i)=\{i\}$。因为 $R_{\{i\}}=B_i$，且空集不可能。更一般地取 $N$ 内的任一真根 $w$，其高图最小支撑是 $D$。由 [28](28-seed-hulls.md) 得 $g_D[X_*]\subseteq w[X_*]$，故 $R_D\subseteq B(w|Y)$。因此

$$
                   \varnothing\ne F(w|Y)\subseteq D .
$$

等号及相反方向的高层提升均未由此得到。
