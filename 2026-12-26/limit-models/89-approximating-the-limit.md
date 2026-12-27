# 逐点逼近稀疏首次极限，保持同一目标

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [71](71-shifted-measures.md) 至 [75](75-shared-coordinates.md) 的两段首次极限。固定无限、余无限的 $A\subset\omega$，按升序写

$$
               A=\{a_j:j<\omega\},\qquad
               \omega\setminus A=\{c_i:i<\omega\},\qquad
                   d_i=|A\cap c_i|=c_i-i .
$$

置 $Q_A=L(X_A,\vec v_A)$，$D_A=L(X,\vec v_A)$，

$$
               \widehat e:Q_A\longrightarrow G,\qquad
                    e=\widehat e|M_A:M_A\longrightarrow P
$$

为 [主 27](../main/27-expanded-sparse.md) 的稀疏系统的扩张首次极限及其纯部分。尤其 $e=I_0^A$。用 $W=V_{\lambda_*}^P$。

## 1　每个位置的精确公式

对于所有下标，包括不属于 $A$ 的位置，有

$$
 \boxed{\qquad
     e(x_{a_j})=t_j,\qquad
     e(x_{c_i})=q_{d_i,\omega}\big(g_{A\cap c_i}(x_{c_i})\big).
          \qquad}                                                 \tag{1}
$$

还在全部 $\mathscr R_0=\widehat I_0[N]$ 上有 $e=q_{0,\omega}$。

先给一个统一论证。$e\Pi_A=I_0$ 见 [迭代 55 式 (3)](../iterations/55-bounded-seed-factors.md)。$\Pi_A$ 逐点固定 $\mathscr R_0$，$\widehat I_0$ 把 $\widehat I_0$ 的内部定义送到 $q_{0,\omega}$，故得到对 $\mathscr R_0$ 的结论。由 $I_0(x_j)=t_j$ 得 (1) 首式。

取 $c=c_i,d=d_i$。由 [迭代 09 §4](../iterations/09-first-limit-enlargement.md)，$x_c\in I_d^A[X_A]$。因此

$$
                  I_d^A(x_c)=q_{0,\omega}(x_c).
$$

确实，写 $x_c=I_d^A(b)$，将 $I_d^A|X_A$ 在 $b$ 的求值沿 $\widehat I_d^A$ 搬运。迭代的定义像就是 $q_{0,\omega}|X_*$。故按 [主 26](../main/26-independent-roots.md) 的逐步复合，

$$
         e(x_c)=g_{A\cap c}\big(q_{0,\omega}(x_c)\big)
                         =q_{d,\omega}\big(g_{A\cap c}(x_c)\big).
$$

末式只需 $P$ 中从 $a_0=k|W$ 计算 $q_{0,\omega}(x_c)$ 的低图规则。它使用 $W$ 上的有限阶段系统、直接极限的坍缩及有界截段的并。这里 $a_j=k_j|W$ 沿用 71 的局部记号，与 $A$ 的枚举区分。每个 $v_h$ 保持 $X_*,W$，把 $a_j$ 送到 $a_{j+1}$，故所需规则从 $a_0$ 变为从 $a_d$ 出发的规则。对单一输入，这些低秩计算的传递闭包可在 $P$ 由 $\lambda_*$ 枚举，见 [主 22 §2](../main/22-intersection.md) 与 [迭代 09 §1](../iterations/09-first-limit-enlargement.md) 在下一段迭代中的版本，故可在 $H_*=L_\Theta(X_*)$ 中用低秩关系码进行。

## 2　同一目标

取任一套 [75 §3](75-shared-coordinates.md) 的分组，要求高度为上述 $d_i$。记其输出 $\vec p$，合列 $\vec z$，放

$$
        R=P[\vec p],\qquad R'=G[\vec p],\qquad
              B=(V_{\lambda_*+1})^R .
$$

有一列初等映射

$$
   H_n:M\longrightarrow R,\qquad
   \bar H_n:D_A\longrightarrow R',\qquad \bar H_n|M=H_n
$$

满足

$$
\begin{gathered}
       H_n(X)=B,\qquad H_n(X_A)=X_*,\qquad
              \bar H_n(\vec v_A)=\widehat I_0(\vec v),\\
     \boxed{\qquad(\forall u\in Q_A)(\forall^\infty n)\
                                 \bar H_n(u)=\widehat e(u).\qquad}  \tag{2}
\end{gathered}
$$

设原分组的起点为 $0=r_0<r_1<\cdots$。对 $n\ge1$，保留从第 $n$ 组起的全部原数据，把此前的输出并为单个组，使用全部实际位置

$$
                         [0,c_{r_n-1}+1).
$$

在这组中因子恰为其中属于 $A$ 的位置。所需总长度恰为 $d_{r_n-1}+r_n$，不超过被替换各组的总长度，所以仍是合法分组。新的 $\vec p^{\,n}$ 只改动有限个位置，各项在 $X_*$，故 $P[\vec p^{\,n}]=R,\ G[\vec p^{\,n}]=R'$。

记 75 给的全扩张映射为 $\widehat H_n$，取 $H_n=\widehat H_n|M$，$\bar H_n=\widehat H_n|D_A$。由 [74 式 (1)](74-intercalated-limit.md)，

$$
                \widehat H_n\widehat\Pi_A=\widehat I_0.
$$

所以 $\widehat H_n$ 把 $M_A,Q_A$ 分别送到 $P,G$，也把 $\vec v_A$ 送到 $\widehat I_0(\vec v)$。这是依参数定义的模型之像。因 $D_A=L(X,\vec v_A)$，其目标正为 $L(B,\widehat I_0(\vec v))=R'$，其中用 $X_*\in R$、$G=L(X_*,\widehat I_0(\vec v))$。限制映射的初等性来自相对化。这里没有要求各个 $\widehat H_n$ 在 $N$ 上的目标模型相同。

对 $h<c_{r_n-1}+1$，由第一组的精确选取与 (1)，有

$$
                           H_n(x_h)=e(x_h).
$$

它们在 $\mathscr R_0$ 上本来都等于 $q_{0,\omega}$。[71 式 (2)](71-shifted-measures.md) 的生成式遂给出 $G$ 上的逐点最终相等。又 $H_n(\vec x_A)=e(\vec x_A)=\vec t$，故对 $M_A=G[\vec x_A]$ 的任何固定名字求值，都有最终相等。最后将 $\vec v_A$ 纳入参数，得到全部 $Q_A$ 的 (2)。这里 $\widehat e(\vec v_A)=\widehat I_0(\vec v)$ 可直接用扩张系统的根列定义，因为 $\widehat e$ 把生成元送到 $k$。

## 3　能传递的真值

给定任何公式 $\varphi$、有限元组 $u\in Q_A$，有

$$
    D_A\models\varphi(X,u)
             \quad\Longleftrightarrow\quad
    G[\vec p]\models\varphi(B,\widehat e(u)).
$$

特别对有限元组 $u\in M_A$ 有

$$
       M\models\varphi(X,u)
             \quad\Longleftrightarrow\quad
       P[\vec p]\models\varphi(B,e(u)).
$$

对照 $M_A\models\varphi(X_A,u)\iff P\models\varphi(X_*,e(u))$，可见 [39 式 (4)](39-stable-representations.md) 的问题可在任一给定的分组扩张中检验，只须比对 $P$ 与 $P[\vec p]$ 对于 $e[X_A]$ 和 $e[\mathrm{Ord}]$ 中参数的真值。这里每个目标的 $B$ 均由原模型 $R$ 固定。下一稿说明这个固定的 $B$ 与真正的稀疏扩大底集在交方面相距多远。
