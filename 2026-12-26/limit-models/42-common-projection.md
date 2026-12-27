# 第二套种子的一次投影同时在两个基底上泛型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿无条件使用 [25](25-iterated-comparison.md)–[29](29-exact-seed-ranges.md)、[31](31-ordinal-comparisons.md) 的计算及 [迭代 03](../iterations/03-prikry-presentation.md) 的 Prikry 强迫，不使用 39 的额外表示假设。仍令

$$
 z=J_1\cdot J,\quad p=z\circ J,\quad
 t_n=p^{\circ n}\cdot J,\quad a_n=p^{\circ n}\cdot z,\quad
 p_n=a_n\circ t_n.
$$

在 $N=M[p]=M[J]$ 中，令 $\widehat e_m:N_m^p\to G_p$ 为 $p$ 系统的扩张首次极限，$e_m=\widehat e_m|M$，$B_p=e_0(X)$，$W=V_{\lambda_*}^P$。用 31 式 (1) 记

$$
       F:G_p\longrightarrow G,\quad F\widehat e_0=\widehat I_0,
       \quad F(B_p)=X_*,\quad F|B_p=F|{\rm Ord}=\mathrm{id} .
$$

最后两个限制的等式意为各自域上的恒等。真实种子

$$
                          b_n=e_{n+1}(p_n|V_\lambda)
$$

属于 $B_p$。由 29 及 [主 36](../main/36-absolute-tail-ranges.md)，整列对 $F$ 送出的种子测度并不在 $G$ 上泛型。本稿给出一个同时泛型的投影。

## 1　投影的逐项公式

令 $i=J|V_\lambda$，$i_p=p|V_\lambda$。对 $c\in X$ 为 $V_\lambda$ 上的映射码时定义

$$
             \rho(c)=\{v\in V_\lambda:c(v)\in z(i)\}.
$$

其他输入用空集。低秩图一律平坦编码。于是 $\rho\in M$，且

$$
             p(\rho)(i_p)=z(i),\qquad \rho_*(\mu_p)=\mu_J .       \tag{1}
$$

第一式将 $v$ 处的检验写成 $p(v)\in p(z(i))$ 即可。第二式对 $A\subseteq X$ 用 $z(i)\in p(A)\iff i\in J(A)$。两测度在 $N$ 中按种子定义，对 $X$ 的全部子集均适用。

置 $\bar\rho=e_0(\rho)\in G_p$。则

$$
                        \bar\rho(b_n)=x_{2n+2}.                  \tag{2}
$$

首先把 (1) 的第一式按普通 $p^{\circ n}$ 作应用，把二阶作用按混合映射理解，得

$$
             \bar\rho(b_n)=e_{n+1}\big(a_n(t_n|V_\lambda)\big).
$$

这是因为 $e_0=e_{n+1}\circ p_n\circ p^{\circ n}$。令 $s=2n+3$。由 29 §1，$F e_{n+1}=I_s\circ t_{n+1}$ 于所需低部，且 $F$ 固定 $B_p$ 的每个成员。又

$$
 \begin{split}
         a_n&=J_{2n+1}\cdot t_n,\qquad
         t_{n+1}=a_n\cdot J_{2n+1},\\
         t_{n+1}\cdot(a_n\cdot t_n)
             &=a_n\cdot(J_{2n+1}\cdot t_n)
               =a_n\cdot a_n=J_{2n+2}.
 \end{split}
$$

故该值是 $I_s(J_{s-1}|V_\lambda)$，正是 (2)。

## 2　两个泛型

置 $U'=\widehat e_0(\mu_J)$，$\mathbb P'$ 为把原始种子强迫沿 $\widehat e_0$ 搬到 $G_p$ 的像。更具体地，从 $\mu_J,J|V_\lambda,X,\lambda,\operatorname{crit}J$ 写出 iterate 03 的合法点、先后关系和条件，再取像。$F$ 把它们送到 $G$ 的 $U=U_k,\mathbb P$。令 $c_n=x_{2n+2}$。则 $\vec c$ 同时是 $G_p$ 上的 $\mathbb P'$ 泛型和 $G$ 上的 $\mathbb P$ 泛型。这对它的每条无限子列也成立。

大模型一边由原始子列泛型。小模型一边，每个 $c_n\in B_p$，故 $F$ 的初等性反映全部合法点和先后关系检验。由 (1)，

$$
        U'=(\bar\rho)_*(\widehat e_0(\mu_p)).
$$

因此 $G_p$ 中每个 $U'$ 大集最终包含 $c_n$。还需要一个准确的起始位置，以避开选择好 stem 见证的困难。若 $D\in U'$ 同时在 $\widehat e_m$ 的值域中，则 $\bar\rho^{-1}(D)$ 在该值域内，因为 $\bar\rho$ 已在更早的 $\widehat e_0$ 的值域中。由 iterate 03 §1 用于 $p$ 的准确尾判据，有

$$
                 n\ge m\quad\Longrightarrow\quad c_n\in D .
$$

并且 $c_i\in\operatorname{ran}\widehat e_m$ 对所有 $i<m$ 成立，因为 $b_i$ 如此。

现在按 iterate 03 §3，给任意稠密集作下降秩及对角交，得到任意晚的好前缀。对下标为 $q(0)<q(1)<\cdots$ 的无限子列，取长度 $l$ 使前缀好且稠密集已在 $\operatorname{ran}\widehat e_{q(l)}$ 中。此前缀也在同一值域内，故好前缀的尾集见证可以在该值域里取。上段从 $q(l)$ 起的准确判据保证剩余子列全在所给尾集内。这就得到泛型性。

## 3　把固定序数的比较提升到 $\lambda$

对无限 $B=\{b(0)<b(1)<\cdots\}\subseteq\omega$，写 $B^{\rm e}=\{b(2n+2):n<\omega\}$。令 $C\subseteq B^{\rm e}$ 无限。由 [主 27](../main/27-expanded-sparse.md) 对 $B$ 的扩张稀疏提升，前两节在 $Q_B$ 中同样适用。即 28 的 $\mathcal G_B,\mathcal B_B$ 与 $G,X_*$ 之间有 31 的 $F_B$，而 $\vec x_C$ 同时对两边泛型。

置

$$
       R_{B,C}=\mathcal G_B[\vec x_C],\qquad
       Z_{B,C}=V_{\lambda+1}^{R_{B,C}} .
$$

则有初等类映射

$$
   L_{B,C}:R_{B,C}\longrightarrow M_C,\qquad
   L_{B,C}|{\rm Ord}=\mathrm{id},\quad
   L_{B,C}|Z_{B,C}=\mathrm{id},\quad
   L_{B,C}(Z_{B,C})=X_C.                                      \tag{3}
$$

确实 $F_B$ 把每个经过 $\vec x_C$ 的条件送到经过同一列的条件。前缀逐点固定，且每个后续种子都固定，故尾集要求也保留。于是对名字按 $F_B$ 取像后在同一列求值得 (3)。$F_B$ 固定 $W$ 的每个成员，故提升映射在低部固定 $V_\lambda$，继而固定每个 $Z_{B,C}$ 成员。

于是

$$
 \begin{gathered}
    R_{B,C}=L(Z_{B,C}),\qquad
    R_{B,C}\cap X_*=\mathcal B_B,\qquad
       Z_{B,C}\prec X_C,\qquad Z_{B,C}\subsetneq X_C,\\
    Z_{B,C}\in M_D\iff B\subseteq^* D,\qquad
         Z_{B,C}\notin M_C .                                   \tag{4}
 \end{gathered}
$$

第一式从 $M_C=L(X_C)$ 反映。第二式的反向包含显然。若 $z\in R_{B,C}\cap X_*$，则它是 $W$ 的子集，故被提升映射固定，而 $\mathcal B_B$ 的像是 $X_*$，遂 $z\in\mathcal B_B$。第三式由 (3) 给出。若 $Z_{B,C}\in M_D$，则 $\mathcal B_B\in L(Z_{B,C})\subseteq M_D$，由 28 得 $B\subseteq^*D$。反向因 $R_{B,C}\subseteq M_B$。特别 $B\setminus C$ 无限，故 $Z_{B,C}\notin M_C$，这也保证真包含。两个类模型 $R_{B,C},M_C$ 互不包含。

## 4　从 $X$ 读出这个新底集

取 [迭代 09](../iterations/09-first-limit-enlargement.md) 的 $d_m^C:V_\lambda\to W$、$D_0^C:X\to W_C$，后者的定义域这里取完整 $X$。则

$$
                     Z_{B,C}=(D_0^C)^{-1}[\mathcal B_B].          \tag{5}
$$

因为 $\vec x_C\in R_{B,C}$，各 $d_m^C$ 在其中由同一公式算出。对 $x\in Z_{B,C}$，$D_0^C(x)\in R_{B,C}$，又 $x\in X_C$，所以 $D_0^C(x)\in X_*$。由 (4) 即得它在 $\mathcal B_B$ 中。反过来，若 $D_0^C(x)\in\mathcal B_B$，按

$$
                    x=\{v\in V_\lambda:d_0^C(v)\in D_0^C(x)\}
$$

得 $x\in R_{B,C}$。

固定 $C$ 时，对于所有 $B$ 满足 $C\subseteq B^{\rm e}$，这些 $Z_{B,C}$ 两两不可包含。事实上若 $Z_{B,C}\subseteq Z_{B',C}$，取 $z\in\mathcal B_B$，把各 $(d_m^C)^{-1}[z]\subseteq V_\lambda$ 合在一个低秩码中。该码在 $Z_{B,C}$，故也在 $Z_{B',C}$。由 $W=\bigcup_m d_m^C[V_\lambda]$ 可在 $R_{B',C}$ 恢复 $z$。按 (4) 得 $\mathcal B_B\subseteq\mathcal B_{B'}$，由 28 得 $B=B'$。例如取 $C=\{4,8,12,\ldots\}$，可令 $b(0)=0$，每两个相邻的指定偶位之间任选一个奇位，得到连续统多个这样的底集。它们对同一 $M_C$ 都有 (3) 的固定序数比较，却没有一个作为集合属于 $M_C$。

这些结论不蕴含 39 的全阶绝对性。比较的源是新得到的 $L(Z_{B,C})$，目标为 $M_C$，还需连接 $M_C$ 与 $M$。
