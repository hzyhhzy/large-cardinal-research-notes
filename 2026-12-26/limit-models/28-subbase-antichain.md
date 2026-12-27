# 由所有无限子列给出的不可比较初等底集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [26](26-different-grounds.md)、[27](27-incomparable-grounds.md)。仍取

$$
        p=(J_1\cdot J)\circ J,\qquad
        \ell=\widehat I_0(p),\qquad d_i=(x_0\circ\cdots\circ x_{i-1})^+(x_i).
$$

对无限 $A=\{a_0<a_1<\cdots\}\subseteq\omega$，写 $\Pi_A:M\to M_A$ 为按该枚举的稀疏映射，令

$$
             \mathcal B_A=\Pi_A(B_p),\qquad
             \mathcal G_A=L(\mathcal B_A,\ell|\theta).
$$

在 $M_A$ 这正是把同一有限项用于其原始见证 $J_0^A$ 后得到的首次极限扩张基底。特别 $\mathcal G_\omega=G_p$。所有这些集合及模型都在同一个 $M$ 内考虑。

**定理。** $\mathcal B_A\subsetneq X_*$，且 $(\mathcal B_A,\in)\prec(X_*,\in)$。各 $\mathcal G_A$ 与 $G$ 共享 $W,\theta$，且

$$
    \mathcal G_A\cap X_*=\mathcal B_A,\qquad
    d_i\in\mathcal B_A\iff i\notin A,\qquad
    x_i\in\mathcal B_A\iff i<a_0\ \text{或}\ i=a_{2h}\ (h\ge1).    \tag{1}
$$

任意两个不同的无限 $A,D$ 给出互不包含的 $\mathcal B_A,\mathcal B_D$，从而它们的 $\mathcal G_A,\mathcal G_D$ 也互不包含。这包括 $A,D$ 只差有限项的情形。每个 $\mathcal G_A$ 与 $G$ 也互不包含。另有

$$
                  \mathcal B_A\in M_D\quad\Longleftrightarrow\quad
                                A\subseteq^*D .                   \tag{2}
$$

这里 $D$ 在 (2) 中还允许有限，此时 $M_D=G$。

## 1　统一公式

[主稿 27](../main/27-expanded-sparse.md) 的扩张提升把前两稿的计算带到 $Q_A$，保持 $X_*,k|\theta$ 及 $\theta$，将 $\vec x$ 送到 $\vec x_A$。由 27 §1 的 $F|\theta=\operatorname{id}$ 和 $F(k_p)=\ell$，有 $k_p|\theta=\ell|\theta$。而 $\ell$ 是对 $k$ 作同一个有限项，故该图也保持。因而 $\mathcal G_A$ 有上述解释，且给出 (1) 中的第一式和初等包含。初等性在此仅比较两个集合结构，因而对外层模型绝对。

写 $y_n=p^{\circ n}(x_0)$，则

$$
 y_0=x_0,\qquad x_{2n+2}^+(y_{n+1})=y_n^+(x_{2n+1}).
                                                                    \tag{3}
$$

在 $n=0$ 时，令 $t_1=p\cdot J=z\cdot J_1$，则
$J_2\cdot t_1=(J_2\cdot z)\cdot(J_2\cdot J_1)=E_0^3\cdot E_1^3$，用 27 §3 的 $I_3$ 搬运。再施 $p^{\circ n}$，由 $p\circ J=J^{\circ3}$ 知 $p(x_i)=x_{i+2}$ 对 $i\ge1$ 成立，因为 $x_i=J(x_{i-1})$。这给出 (3)。

对任意 $A$，用 (3) 将 $x_j$ 改成 $x_{a_j}$ 得唯一的 $y_n^A$。将 27 式 (2)、[主稿 33 §4](../main/33-prefix-reading.md) 一起搬运，得

$$
   \mathcal B_A=\bigcup_{n<\omega}K_n^A,\qquad
   K_n^A=\operatorname{ran}((y_n^A)^+)
            \ \cap\bigcap_{j\ge2n+1}\operatorname{ran}(x_{a_j}^+).
                                                                    \tag{4}
$$

各 $K_n^A$ 递增。这也给出在 $M$ 中由 $\vec x,A$ 统一定义全族的公式。尤其在原始移位下

$$
                 J_i(\mathcal B_A)=\mathcal B_{\sigma_i[A]},       \tag{5}
$$

其中 $\sigma_i$ 在 $\omega$ 的枚举中跳过 $i$。

## 2　有限重编号

为使用 27 的分离计算，在 $n$ 处取

$$
            s=2n+1,\quad r=a_{2n}+1,\quad
            D_n=[0,r)\setminus\{a_0,\ldots,a_{2n}\}.
$$

令 $J_{D_n}$ 是 $D_n$ 中各 $J_b$ 的降序普通复合，空时恒等。由逐个跳项，$J_{D_n}(x_j)=x_{a_j}$ 对 $j<s$ 成立。相同作用把 $J_s$ 送到 $J_r$，把 $t_n=p^{\circ n}\cdot J$ 送到

$$
                         T=J_{D_n}\cdot t_n.
$$

这里高图的作用用各跳项的混合提升。第一式也可由把 $D_n$ 递增枚举，依次跳过相应位置得到。由 (3) 及 27 §3，

$$
                     y_n^A=I_r(T|V_\lambda),\qquad T\cdot T=J_r.
                                                                    \tag{6}
$$

使用有限重编号的理由是每个 $y_n^A$ 只需前 $s$ 个实际下标。

沿用 27 §4 的 $B$ 算子和向量 $Q_i=P_{J_i}$。由 $L_{J_b}b_j=2b_j$ 对 $j<b$ 成立，且对 $j\ge b$ 等于 $b_{j+1}$，得

$$
 B_{J_b}b_j=
 \begin{cases}
     b_j/2,&j<b,\\
     \tfrac12\sum_{h<b}b_h,&j=b,\\
     b_{j-1},&j>b .
 \end{cases}
$$

因此 $B_{J_b}Q_j$ 在上面三个情形分别为 $Q_j/2,0,Q_{j-1}$。
而 $n_T=n_{t_n}B_{J_{D_n}}$，在输入向量上先处理最大的遗漏下标，再依次下降。对 $i=a_j<r$，

$$
      n_T(Q_i)=2^{-c} n_{t_n}(Q_j),\qquad
      n_T(b_i)=2^{-c} n_{t_n}(b_j),\qquad
      c=|\{b\in D_n:b>i\}|.
                                                                    \tag{7}
$$

若 $i\in D_n$ 且 $i>a_0$，则

$$
                              n_T(b_i)>0 .                        \tag{8}
$$

在删去 $i$ 时得到的非负线性组合包含系数严格正的 $b_{a_0}$ 分量。继续下降，这一分量化为严格正的 $b_0$ 分量。其余分量的系数也非负，且 27 式 (7) 给出 $n_{t_n}$ 在基上的值均非负、在 $b_0$ 上严格为正。另有 $n_T(b_r)=n_{t_n}(b_s)=0$。

## 3　两类检验

若 $i\notin A$，则 $d_i\in K_0^A$，因为 $d_i$ 在每个下标不等于 $i$ 的 $+$ 值域中。若 $i=a_j$，取任意 $2n\ge j$，由 (7) 和 27 式 (8)，$n_T(Q_i)\ne0$。按 27 §4 最后一式，把 $s,t_n$ 换成 $r,T$，得到

$$
                 P_{T\cdot C_i^r}-P_{J_r\cdot C_i^r}
                           =(P_{J_r}-P_T)\,2^r n_T(Q_i)\ne0.
$$

所以 $d_i\notin K_n^A$，得 (1) 的第二式。

现在看 $x_i$。与上式同一计算，使用 $P_{E_i^r}=2^{r-i}b_i-\sum_{h<r}b_h$，得到

$$
              P_{T\cdot E_i^r}-P_{J_r\cdot E_i^r}
                            =(P_{J_r}-P_T)\,2^{r-i}n_T(b_i).
$$

对于 $i\notin A,\ i>a_0$ 用 (8)。对于 $i=a_0$ 或 $i=a_j$ 且 $j$ 为奇数，用 (7)。事实上 $n_{t_n}(b_0)=4^{-n}$，每个 $j=2h+1<2n+1$ 的 $b_j$ 经 $B_p^h$ 变成 $b_1$，再一次变成 $3b_0/4$。这些情形在充分晚的 $n$ 均非零，故相应的 $x_i$ 都不属于 $\mathcal B_A$。

若 $i<a_0$，则 $x_i\in K_0^A$ 由先后项的合法性给出。最后要证 $x_{a_{2h}}\in K_h^A$ 对 $h\ge1$ 成立。这一部分不能只用线性模型在相应位置为零。由有限重编号，只需处理原始下标。取真提升 $w$ 的低图为 $y_{h-1}$，另记 $c=v_{2h-1},\,r'=v_{2h}$。因 $y_{h-1}\in I_{2h-1}[X]\subseteq\operatorname{ran} c$，有 $c\cdot w=k\cdot w$。故

$$
       (w\cdot c)\cdot k=w\cdot(c\cdot w)
                          =w\cdot(k\cdot w)=(k\cdot k)\cdot k .
$$

以 $w'$ 表示 $y_h$ 的真提升，则 $r'\cdot w'=w\cdot c$ 由 (3) 及提升唯一性。由于 $r'\cdot r'=k,\ r'\cdot k=k\cdot k$，上式给

$$
                 r'\cdot(w'\cdot r')=r'\cdot(k\cdot r').
$$

在低图上由单射性得到 $w'(x_{2h})=k(x_{2h})$。用 [iterations 17 §1](../iterations/17-ordinal-root-test.md) 的等化子，$x_{2h}\in\operatorname{ran}(y_h^+)$，而 (4) 的其他条件均由下标先后自动满足。得到 (1) 的第三式。

## 4　不可比较与子列读取

若 $\mathcal B_A\subseteq\mathcal B_D$，则第二式给 $D\subseteq A$。写 $D=\{a_{t_0}<a_{t_1}<\cdots\}$。若 $t_0>0$ 为偶数，则 $x_{a_{t_0}}$ 在前者而不在后者。若 $t_0$ 为奇数，则 $x_{a_{t_0+1}}$ 在前者，却因在后者对应遗漏下标或第 $1$ 项而不在后者，仍矛盾。故 $t_0=0$。每个 $a_{2h}$ 对 $h\ge1$ 必在 $D$ 中且有正偶数下标。由 $t_j\ge j$ 及这些偶数下标严格递增，逐项强制 $t_{2h}=2h$，其间的奇数下标亦相同。因此 $A=D$。

若 $A\subseteq^* D$，则 $\mathcal B_A\in M_A\subseteq M_D$。否则有任意大的 $i\in A\setminus D$。由 (5)，$d_i$ 属于 $J_i(\mathcal B_A)$，却不属于 $J_{i+1}(\mathcal B_A)$。这与 [iterations 11](../iterations/11-equalizers.md) 对 $M_D$ 成员的必要条件冲突，故得 (2)。特别取 $D=\varnothing$ 得 $\mathcal B_A\notin G$。另一方面 $G$ 含有全部 $d_i$，故与每个 $\mathcal G_A$ 互不包含。

所有 $\mathcal B_A$ 由 (4) 在 $M$ 中成族。这里的不可比较是作为集合的包含及作为基底的包含，未将不同模型仅仅按生成参数的名字区别开来。
