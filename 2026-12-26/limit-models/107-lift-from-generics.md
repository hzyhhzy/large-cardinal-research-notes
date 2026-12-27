# 两列泛型之间的包含给出全模型上的初等映射

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [103](103-coherent-projections.md)–[106](106-finite-term-transfer.md)。高度列非降无界，$G[\vec v]\subseteq G[\vec u]$。取 103 所给的 $r,s$ 和函数表，记

$$
 \vec h=\vec d^{\,r},\quad \vec g=\vec e^{\,s},\quad
 A=A(\vec h),\quad B=A(\vec g).
$$

保留位枚举为 $a,b$，遗漏位枚举为 $c_i=i+h_i,d_i'=i+g_i$。写 $S=q_{0,\omega}:G\to G_\omega$。

**定理。** 有 $P$ 中的 $G_\omega$ 上树泛型列 $\vec z$ 和初等映射

$$
 \begin{gathered}
       U:P\longrightarrow G_\omega[\vec z]\subseteq P,\qquad
       U(\vec t)=\vec z,\quad U(t_{b(n)})=t_{a(n)},\\
       U|P[B]=R,\qquad U\Pi_B=\Pi_A,\qquad U|S[G]=\mathrm{id}.
                                                                    \tag{1}
 \end{gathered}
$$

这里 $R$ 为 104 式 (3) 的比较图。若两扩张相等，用 105 §1 所选的根和表可使

$$
                         G_\omega[\vec z]=P.                      \tag{2}
$$

此时 $U$ 或为恒等，或在 $H_*=L_\Theta(X_*)$ 上给出一张属于 $G$ 的真见证，保持第二轮的首次极限基底和极限见证。未要求预先有任何低图在更大的基底上提升。

## 1　把各根写成有限项

令 $R_0=R|G_\omega$。两张 $\Pi$ 都保持 $G_\omega$ 的定义，且逐点固定 $S[G]$，由 [24 式 (9)](24-finite-factorization.md) 及 [迭代 05](../iterations/05-sparse-iteration.md)。故

$$
                R_0:G_\omega\to G_\omega,\qquad
                 R_0|S[G]=\mathrm{id}
$$

初等，特别固定 $\mathbb T_\omega$ 及 $S(Q)$。此处使用的 $G_\omega$ 是 $P[B]$ 和 $P[A]$ 的共同内模型。置 $z_i=R_0(t_i)$。保留位上 $z_{b(n)}=t_{a(n)}$，因 $R\Pi_B(\vec t)=\Pi_A(\vec t)$。

用 104 的两组种子 $b_i,\beta_i$，以及 105 的 $e_A,e_B$。置

$$
           \xi_i=e_A(b_i)=g_{A\cap c_i}(t_{c_i}),\qquad
              p_j=t_{a(0)}^+\circ\cdots\circ t_{a(j-1)}^+ .
$$

这里 $p_j$ 仅在 $X_{**}$ 上求值。由 105 式 (4)、(5)，

$$
 \begin{aligned}
       p_{g_i}(z_{d_i'})
             &=R_0(e_B(\beta_i))=e_A(R(\beta_i))\\
             &=S(F_{s+i})(\xi_0,\ldots,\xi_{l_{s+i}-r-1}).        \tag{3}
 \end{aligned}
$$

这些等式只用 $R\Pi_B=\Pi_A$ 和标准低图的计算，不用逆向的模型包含。由 $p_j$ 单射，取唯一原像给出 106 §2 所需的整列有限项。各项所用的下标和函数表全部在 $G$，唯一原像运算在失败处填默认值。

## 2　代换后恰为另一列的标准交织

把 $\vec t$ 代换为 $\Omega_{\vec h}(\vec w)$，其中 $\vec w$ 是 $G$ 上 $\mathbb T(\vec h)$ 泛型。固定 103 中的实际源前缀 $\vec u|r$，在此前缀下取读名条件的余树，视为 $\vec w$ 强迫中的空根条件。这棵树强迫 $v'_j=F_j(\vec w)$ 组成 $\mathbb T(\vec e)$ 泛型，因把前缀加回后就是原条件下的源泛型。

代换后，$\xi_i^\Omega=S(w_i)$，$p_j^\Omega=t_0^+\circ\cdots\circ t_{j-1}^+$。所以 (3) 的右边变成 $S(v'_{s+i})$，其唯一原像是 $q_{g_i,\omega}(v'_{s+i})$。保留位的各个值变成标准 $t_n$。亦即逐项有

$$
                  \vec z^\Omega=\Omega_{\vec g}
                                  \big((v'_{s+i}:i<\omega)\big).
$$

右边所用尾列为 $\mathbb T(\vec g)$ 泛型，由 106 性质一，整条代换列对 $G_\omega$ 泛型。再用 106 §3，$\vec z$ 本身对 $G_\omega$ 泛型，且在 $P$ 中。

## 3　提升和目标

原列 $\vec t$ 对 $G_\omega$ 的树泛型性由 [18](18-projected-generics.md) 在第二轮应用恒等投影得到。若 $\vec t$ 经过一条件 $C\in G_\omega$，则 $\vec z$ 经过 $R_0(C)$。这只须对每个有限前缀应用 $R_0$。故按名字定义

$$
                  U(\tau_{\vec t})=R_0(\tau)_{\vec z}.
$$

由强迫定理得到良定义及初等性。在 $G_\omega$ 上它就是 $R_0$，对 $\vec t_B$ 的值为 $\vec t_A$。对 $P[B]=G_\omega[\vec t_B]$ 中的每个旧名字求值，故与 $R$ 一致，证明 (1)。

现在假定原来两扩张相等。用 105 式 (1) 及其沿 $e_A$ 的像，所有 $\xi_i$ 可以在 $G_\omega[\vec z]$ 中一并取到。具体地，对 $j<s$ 取有限多个旧参数 $e_A(Y_j)\in G_\omega$，对 $j\ge s$ 则用

$$
                 e_A(Y_{s+i})=p_{g_i}(z_{d_i'}).
$$

所有 $p_{g_i}$ 所用的 $t_{a(n)}=z_{b(n)}$ 已知。将 $S(H^0_{r+i})$ 施于这些值的相应有限前缀，即得到 $\xi_i$。整张函数表属于 $G_\omega$，因为原表在 $G$ 并可沿 $S$ 取像。由 $\xi_i=p_{h_i}(t_{c_i})$ 反读余下的 $t_{c_i}$，即得 $\vec t\in G_\omega[\vec z]$，证明 (2)。

最后，整个构造可在 $G$ 中用集合参数逐个计算有界限制。104 用到的两张稀疏图由扩张模型内的迭代给出，$R$ 对给定集合的作用由种子表示确定，$U$ 对给定集合的作用再用名字求值。各处可取首个足够大的层收集所有代表和名字，结果不依赖选择。因此 $U|H_*\in G$。在 (2) 下，

$$
                   U(\lambda_*)=\lambda_*,\quad
                   U(X_*)=X_*,\quad U(\Theta)=\Theta,
$$

前一个等式来自 $R$，另两个由模型和定义得到。$U$ 固定 $S(X_*)$ 及 $S(k|H_*)$，均属 $S[G]$。若 $U|W$ 恒等，则 104 §3 表明 $R$ 恒等，继而 $\vec z=\vec t$ 且 $U$ 恒等。否则其临界列共尾于 $\lambda_*$，由同一局部 Kunen 检验。所以 $U|H_*$ 是所称真见证。

(2) 还没有给出 $U$ 属于有限项代数，也不能仅从 $\vec z$ 与 $\vec t$ 共用无穷多个项推出它们删去不同长度前缀后逐项相同。
