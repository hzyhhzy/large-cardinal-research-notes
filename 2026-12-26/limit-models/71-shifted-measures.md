# 有序块投影精确给出移位测度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [迭代 03](../iterations/03-prikry-presentation.md)、[主 22](../main/22-intersection.md)、[主 26](../main/26-independent-roots.md)。此后几稿用两个连续的首次极限。起点和第一极限为

$$
 \begin{gathered}
     N=M[J],\quad M=L(X),\quad
     \widehat I_r:N_r\longrightarrow G=P[k],\quad
          P=L(X_*),\quad k=J_\omega,\qquad X_*=(V_{\lambda_*+1})^P,\\
     i_r=J_r|V_\lambda,\qquad x_r=I_{r+1}(i_r)\in X_*,\qquad
                      M=G[\vec x].
 \end{gathered}
$$

记 $\mathscr R_r=\widehat I_r[N_r]$。$Q$ 是 $G$ 中 $k$ 的种子测度，载于低图集合 $Z\subseteq X_*$。

再从 $G$ 继续同样的扩展迭代，记

$$
       G_0=G,\qquad G_d=P[k_d]\quad(d<\omega),\qquad
       q_{d,e}:G_d\longrightarrow G_e\quad(d\le e\le\omega).
$$

这里 $k_{d+1}=k_d\cdot k_d$，有限 $d$ 时设 $a_d=k_d|V_{\lambda_*}^P$，作为平坦图。令

$$
 \begin{gathered}
      P_e=q_{0,e}(P),\quad X_*^{(e)}=q_{0,e}(X_*),\quad
       \lambda_e=q_{0,e}(\lambda),\\
      Q_e=q_{0,e}(Q),\qquad Z_e=q_{0,e}(Z),\qquad
          t_h^e=q_{h+1,e}(a_h)\quad (h<e).
 \end{gathered}
$$

对 $P$ 的像按其定义取类。有限 $e$ 时 $P_e=P,\ X_*^{(e)}=X_*$。$\lambda_\omega=\lambda_*$，而 $P_\omega=L(X_*^{(\omega)})$ 是第二个首次极限的纯底模。沿这两段迭代 $\Theta$ 不变。所用的迭代存在、内部可定义、低秩一致性及极限生成，均取 [Schlutzenberg，第 4、6 节](https://arxiv.org/pdf/2006.01077) 在相应起点上的结论。

## 1　精确逐项读数

每个 $\mathscr R_r\prec G$ 为扩展迭代像，随 $r$ 递增，并为 $G$ 所穷尽，含有全部 $x_i$（$i<r$）。若集合 $A\subseteq Z^m$ 在 $\mathscr R_r$ 中，且 $r\le b_0<\cdots<b_{m-1}$，则

$$
       (x_{b_0},\ldots,x_{b_{m-1}})\in A
                              \iff A\in Q^{\otimes m}.           \tag{1}
$$

最左变量为最外层量词。单变量情形是 iterate 03 §1 和 [18 式 (1)](18-projected-generics.md)。关乎补集时也适用，因为 $Z,Q$ 在 $\mathscr R_0$ 内。若已代入所有较早变量，所得截面仍属于 $\mathscr R_{b_{m-1}}$，故可先消去末变量，再归纳。

每个 $z\in G$ 均能写成

$$
          z=\widehat I_0(f)(x_0,\ldots,x_{r-1}),\qquad f\in N.   \tag{2}
$$

事实上取 $z=\widehat I_r(z_r)$，用有限次扩展超幂的标准种子表示 $z_r$，再送入极限，见主 22 §3。这里 $Q$、取测度的底集和关系等都是 $\widehat I_0$ 下面相应对象的像。在定义域之外可给代表函数补默认值。同样，$G_e$ 由 $q_{0,e}[G]$ 和全部 $t_h^e$ 通过有限求值生成。

## 2　一个块恰上移相应的次数

对 $d\ge0$ 定义

$$
    f_d(z_0,\ldots,z_d)
            =z_0^+\big(z_1^+(\cdots z_{d-1}^+(z_d)\cdots)\big).
$$

只有一项时原样输出。这里 $+$ 是低图的自然延拓，坏输入用固定默认值。则在 $G$ 中

$$
 \boxed{\qquad (f_d)_*Q^{\otimes(d+1)}=Q_d .\qquad}             \tag{3}
$$

两侧在 $X_*$ 的全部 $G$ 子集上比较。$G_d,G,P$ 对这些子集一致。此断言不要求 $Q$ 自身属于 $P$。有限次内部迭代把 $Q_d$ 作为集合给出于 $G$ 内。

为证明，写 $m=d+1$，暂在 $k$ 生成的代数中使用 [63](63-finite-range-division.md) 的 $E_i^m$ 记号。$q_{0,m}$ 在 $P$ 上为普通幂 $k^{\circ m}$，有限标准种子 $t_i^m$ 正是 $E_i^m$ 的低图。令

$$
                     T=E_0^m\circ\cdots\circ E_{d-1}^m .
$$

由同高度的标准分解，

$$
                          T\circ k_d=k^{\circ m}.                \tag{4}
$$

这是逐项把降序的后继算子改写为升序的种子算子，亦见 [迭代 28 式 (2)](../iterations/28-seed-hulls.md)。这里实际只需在低秩上作用，若用到 $X_*$ 子集，则先取其所属的有界 $L$ 层，在 $P$ 上按适当延拓作用。

在这组种子上 $q_{0,m}(f_d)$ 的值就是 $T(a_d)$，因最后的种子为 $a_d$。故对 $B\subseteq X_*$ 属于 $G$，有

$$
 \begin{aligned}
   f_d^{-1}(B)\in Q^{\otimes m}
       &\iff T(a_d)\in q_{0,m}(B)=T(k_d(B))\\
       &\iff a_d\in k_d(B)\iff B\in Q_d.
 \end{aligned}
$$

首步为逐末变量使用扩展超幂的种子判据，见 [迭代 20 §1](../iterations/20-rk-root-correspondence.md)。这就得到 (3)。

## 3　作实际的块代入

取严格分开的非空有限块

$$
       S_i=\{s_{i,0}<\cdots<s_{i,d_i}\},\qquad
       \max S_i<\min S_{i+1}=b_{i+1},\qquad b_i=\min S_i.
$$

对本节可不要求 $d_i$ 单调。写

$$
           p_i=f_{d_i}((x_h)_{h\in S_i}),\qquad
                \rho_i=g_{S_i\setminus\{\max S_i\}}
                                  (\kappa_{\max S_i}).
$$

则 $p_i\in Z_{d_i}$ 且临界点为 $\rho_i$。由 (1)、(3)，对任意 $B\in\mathscr R_{b_i}$ 且 $B\subseteq Z_{d_i}$，

$$
                          p_i\in B\iff B\in Q_{d_i}.               \tag{5}
$$

用 $Q_d,Z_d$ 及有限低图运算在 $\mathscr R_0$ 内。特别 (5) 是每一块上的准确判据，不用删去有限开头。若 $d_i>0$，有

$$
                  \lambda_{d_i-1}<\rho_i<\lambda_{d_i}
$$

且同长各块的临界点按自然下标严格递增，见 [迭代 23](../iterations/23-iterated-root-support.md)。特别若 $d_i=d$ 恒定，$\rho_i$ 共尾于 $\lambda_d$。若 $d_i$ 非降无界，则 $\rho_i$ 共尾于 $\lambda_*$。

(3) 同时说明 $\rho_i$ 的相应推前是 $k_{d_i}$ 在临界点 $\lambda_{d_i}$ 处的通常正规测度。确实在该测度的种子 $a_{d_i}$ 取临界点即 $\lambda_{d_i}$。此结论仅使用低秩的幂集一致性。
