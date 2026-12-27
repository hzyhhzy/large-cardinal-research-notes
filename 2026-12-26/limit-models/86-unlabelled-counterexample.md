# 相同的全部保留子列可以给出连续统多个不同的 ZF 模型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [80](80-ideal-intersections.md)、[82](82-normal-generic-points.md)、[85](85-intermediate-classification.md)。仍用 $K=G[\vec u]$ 和非降高度列 $d$。假定每个高度的使用次数**没有共同的有限上界**。这包括普通的单一正规测度 Prikry 强迫，以及高度趋于无穷但有任意长恒值段的情况。

**定理。** 存在一个含所有有限集的理想 $\mathcal I$ 及 $G$ 与 $K$ 之间的传递 ZF 模型 $R_D$，由所有 $D\subseteq\omega$ 编号，使得

$$
 \begin{gathered}
       R_\varnothing=S_{\mathcal I}=L(X_*,k|\Theta,
                                      \mathscr B_{\mathcal I}(\vec u)),
       \qquad R_\omega=T_{\mathcal I}=L(X_*,k|\Theta,O_{\mathcal I}),\\
       R_D\subseteq R_E\iff D\subseteq^*E,\qquad
                    R_D\vee R_E=R_{D\cup E},                     \tag{1}\\
       (\forall D)\quad \mathcal I_{R_D}=\mathcal I,\\
       (\forall Z\in G)(\forall D,E)\quad
                  \mathcal P(Z)\cap R_D=\mathcal P(Z)\cap R_E .
 \end{gathered}
$$

故即使检验每个旧集合的全部子集，也不能区分这些模型。固定同一条实际泛型时，85 §5 对高度重复次数的界恰好区分了「是否每个 ZF 中间模型均由保留的子列理想决定」这两种情况。

## 1　下标的安排

在地面中选一列严格分开的有限连续段。每段内部的 $d_i$ 必须相同。每段取一个深度 $h\ge1$，长度为 $2h+1$，要求每个整数深度都出现无限多次。若 $d_i$ 最终恒定，直接在恒定尾部排列。否则任意晚仍有任意长的恒定段，所以也能依次选出。

在深度 $h$ 的一段，依次把位置标上行号

$$
                        0,1,2,\ldots,h-1,h,h-1,\ldots,2,1,0 .
$$

即段内从左起下标为 $j$ 的位置用 $\min(j,2h-j)$。所有未用位置标为第零行。写 $C_i$ 为行号 $i$ 的位置集。令

$$
 \begin{split}
           \mathcal I &=\{J\subseteq\omega:
                         (\forall i)\ |J\cap C_i|<\omega\},\\
           A_D&=\bigcup\{\text{所选段}:\text{深度在 }D\},\\
           \mathcal I_D&=\{J\in\mathcal I:J\subseteq A_D\},\\
           R_D&=L(X_*,k|\Theta,\mathscr B_{\mathcal I}(\vec u),
                                  O_{\mathcal I}|{\mathcal I_D}).
 \end{split}                                                       \tag{2}
$$

深度从 $1$ 起始，忽略 $0\in D$ 与否不影响任何模有限结论。最后一项指模有限表的限制，$\mathcal I_D$ 不必含段外位置的有限集。$J\in\mathcal I$ 在全部未用位置中只取有限多项，因而 $O_{\mathcal I}|{\mathcal I_\omega}$ 就能恢复 $O_{\mathcal I}$，缺少的有限项任填。另由 82 式 (6) 得 (1) 的两个端点。

若 $D\setminus E$ 有限，则 $J\in\mathcal I_D$ 在 $A_D\setminus A_E$ 中只取有限项，因为这些段的行号有共同的有限界。故 $R_D\subseteq R_E$。两张限制表按 $A_D,A_E$ 分段拼接即可算出 $D\cup E$ 的表，由模有限类的唯一性和替代公理得到并公式。

## 2　取两条同时经过指定条件的泛型

反设 $D\setminus E$ 无限而 $R_D\subseteq R_E$。则

$$
                        O_{\mathcal I}|{\mathcal I_D}\in R_E .
$$

如 80 §2、83 §1 的解码，这张表在 $K$ 中由一些地面参数、$\mathscr B_{\mathcal I}(\vec u)$、$O_{\mathcal I}|{\mathcal I_E}$ 和 $\vec u|J$ 唯一定义，其中 $J\in\mathcal I$。来自有限多个实际子列或模有限类成员的参数，可把所用下标取并，再将各自的有限修正编码在地面参数里。

取一棵实际通过的条件，强迫上述解码，按 78 §1 加强为一个固定根 $a$ 及一列逐高度大集 $H_i$，后续按高度取值并严格递增。在 $D\setminus E$ 中选出严格递增的正整数 $h_0<h_1<\cdots$。对每个 $h_j$，在根之后依次选一个深度 $h_j$ 的整段，要求它与 $J$ 不交。事实上所有此深度的段合起来只用第 $0$ 至 $h_j$ 行，故 $J$ 在其中只取有限多个位置，而此深度有无限多个段。

在每个刚选出的段内，把高度列延长一项，仍取该段的同一高度。其它位置按原次序保留。得到非降高度列 $d'$。用 $d'$ 的树强迫，取根 $a$ 和同一列 $H_i$ 的递增条件。在它以下，对临时泛型 $\vec w$ 作两次投影。

* 在每个延长段略去最后一项，得到 $\vec v$。
* 在每个延长段略去最初一项，得到 $\vec v'$。

两列的高度都是原来的 $d$，且在刚选出的这些段以外逐项相同。由 [77 §1](77-critical-model-order.md) 的投影论证，它们都是 $G$ 上原强迫的泛型，并通过刚才强迫解码的条件。两列给出的 $\vec v|J,\vec v'|J$ 完全相同。在 $A_E$ 上它们也逐项相同，所以给出的 $O_{\mathcal I}|{\mathcal I_E}$ 相同。这里使用的是 $d'$ 强迫所强迫的两个投影性质，不要求原始 $K$ 中有额外的泛型。

## 3　无标参数相同而有标表不同

两列的点可以按在 $\vec w$ 中的下标匹配。每个延长段中，两列各漏掉对方一个点。未匹配的点在各自原列的下标都是第零行。其余匹配点的下标在同一段内相差一位，或者在段外相同，因此行号至多相差一。

对 $\vec v$ 中按 $\mathcal I$ 取出的任意无限子列，它在未匹配的位置只能取有限多项。后面的每一项都有 $\vec v'$ 中的对应项，次序和高度保持不变。对应位置仍按 $\mathcal I$ 取出，因为任一固定行只会接收到原来相邻的至多三行中的点，每行只有有限多。匹配函数及所有用到的取下标函数都在地面模型中。因此 82 的定义给出

$$
                         \mathscr B_{\mathcal I}(\vec v)
                            =\mathscr B_{\mathcal I}(\vec v').
$$

反方向用相同的匹配。各个临时扩张内计算的这些集合在共同外层也是同一集合，因为成员均由地面尾下标函数和有限改动给出。两次解码使用相同的实参和相对可构造层，在共同外层得到相同对象。

可是将每个刚选出段的最高行位置各取一次，得到一个 $L\in\mathcal I_D$。确实每种高度的行号 $h_j$ 只取了一次。两列在 $L$ 的每个位置取的是 $\vec w$ 中相邻而不同的值，故

$$
                  [\vec v|L]_{=^*}\ne[\vec v'|L]_{=^*}.
$$

两次必须解出的 $D$ 表不相同，矛盾。于是得到 (1) 的包含必要性。

## 4　对子列和旧集合的共同回答

每个 $R_D$ 都夹在 $S_{\mathcal I}$ 和 $T_{\mathcal I}$ 之间。由 82 式 (7) 和 80 式 (2)，两端保留的原子列下标恰好都构成 $\mathcal I$。故中间各个 $R_D$ 也相同。由 78、85 式 (7)，它们在任意旧集合上的幂集完全相同。

因此在这个例子中，$R_\varnothing$ 虽然逐个含有 $\vec u|J$ 对一切 $J\in\mathcal I$，却不包含将每个 $J$ 对应到其实际模有限类的整张表。$R_\omega$ 包含此表。对 $\mathcal P(\omega)/\mathrm{Fin}$ 取任一连续统大小的几乎不交无限集族，就在二者之间得到连续统多个两两不可比较的模型。
