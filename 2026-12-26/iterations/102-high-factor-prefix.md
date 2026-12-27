# 高因子在所有较低层的限制可放进同一有限坐标模型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [55](55-bounded-seed-factors.md)、[60](60-finite-powers.md)、[89](89-sparse-bounded-bases.md)、[96](96-sparse-bounded-maps.md) 和 [97](97-finite-coordinate-maps.md)。简写

$$
 \begin{gathered}
      C_m=[0,m),\quad \mathcal L_m=\mathcal D_{C_m},\quad
             \mathcal A_j=\mathcal D_{\omega\setminus\{j\}},\\
      U_j=U_{\sigma_j}:M\to\mathcal A_j,\quad
      l_m=\ell_{C_m}:M\to\mathcal L_m,\quad q_m=q_{C_m}:\mathcal L_m\to P .
 \end{gathered}
$$

$\sigma_j$ 跳过 $j$，$q_m l_m=I_m$。这里 $C_m$ 是下标集，不作平稳分割下标之用。$\mathcal L_m=L(R_{[m,\infty)})$，$q_m$ 亦即 55 的 $q_{[m,\infty)}$，由共用的低图及有界求值表示。

给每个 $j$ 取高因子

$$
            E_j:\mathcal A_j\to M,\qquad E_j U_j=J_j .
$$

它就是在 $J_j$ 为起点时 60 §2 的单步因子，逐点固定 $B(i_j)$ 和 $Y$，$\nu<\operatorname{crit}E_j<\Theta$。这张类图和 98 中的 $E_i^r$ 不是同一种记号。

**结论。** 有

$$
 \begin{gathered}
       E_j|\Theta\notin M,\qquad
                 (\forall\eta<\Theta)\quad E_j|\eta\in\mathcal L_{j+1},\\
       l_m(E_j|\eta)=E_j|l_m(\eta) \quad(j<m,\ \eta<\Theta),       \qquad (1)\\
       E_j\restriction\mathcal L_j=q_{j+1}^{-1}q_j:
                                  \mathcal L_j\to\mathcal L_{j+1}.
                                                                    \qquad (2)
 \end{gathered}
$$

而且对于任意 $m>j$，$F=C_m\setminus\{j\}$，有

$$
        E_j(\mathcal D_F)=\mathcal L_m,\qquad
                       q_m E_j|\mathcal D_F=q_F.                 \tag{3}
$$

第一式取类定义的像。这里 $q_F$ 按 97 用有限下标集。若取 $M[E_j|\Theta]$，则这个模型恰好是 $M[J_j]=N_j$，仍需要从 $j$ 开始的整条高根尾列。特别 (1) 只给出逐段内化。

## 1. 原模型中的限制

按 [主 22 §1](../main/22-intersection.md)，$E_j|\eta$ 在 $N=N_0$ 中且各值均在 $M$，$\eta<\Theta$ 时它属于 $M$。更一般地，任意 $z\in\mathcal A_j$ 若在 $M$ 中可由 $X$ 满射，则 $E_j|z\in M$。反向若 $E_j|\Theta\in M$，因 $U_j|\Theta\in M$，得到 $J_j|\Theta\in M$，不可能。$E_j$ 在 $\nu$ 以下逐点固定由 $B(i_j)$ 的良序码，在 $\nu,\Theta$ 上用复合为 $J_j$。这给临界点界。$E_j|\Theta$ 在 $N_j$ 中由 $J_j$ 构造，反向由 $J_j|\Theta$ 和低图可恢复 $J_j|H$，故有本稿开头的模型等式。

## 2. 在 $\mathcal A_j$ 内计算同一个 $l_m$

给 $j<m$，有

$$
   l_m|\mathcal A_j:\mathcal A_j\longrightarrow\mathcal D_F
      \quad\text{是用 }I_m|V_\lambda\text{ 和 }Y\text{ 在 }\mathcal A_j
                              \text{ 内作的有界种子超幂}.          \tag{4}
$$

参数在 $\mathcal A_j$，因为其中有从 $m$ 开始的整条低根列。$E_j$ 固定这些参数，既由低根列在 $Y$ 上的码，也可用 $\mathcal A_j$ 内 $Y$ 及这条列均可用 $\lambda$ 枚举。$I_m$ 在 $B(i_j)$ 成员上的逐点低图由自然延拓给出。

为证 (4)，$l_m(\mathcal A_j)=\mathcal D_F$ 且 $l_m U_j=\ell_F$，由 97 式 (2)、(5)。故限制映射的目标恰由该限制的值域和 $Y$ 生成，因为连 $\ell_F[M]$ 和 $Y$ 也足够。等号和隶属按低图和 $Y$ 求值计算，如 55 §1，所得传递坍缩与内部计算相同。内部低图的源底集是 $B(i_j)$，不需要 $\mathcal A_j$ 含有整个 $X$。

由 (4) 定义的传递及 $E_j$ 固定参数，

$$
            E_j l_m(z)=l_m E_j(z)\qquad(z\in\mathcal A_j).        \tag{5}
$$

此外对 $z\in\mathcal A_j$ 且 $E_j|z\in M$，还有整图等式

$$
                     l_m(E_j|z)=E_j|l_m(z).                      \tag{6}
$$

事实上任一 $y\in l_m(z)$ 可写成 $l_m(f)(c)$，其中 $f:V_\lambda\to z$ 在 $\mathcal A_j$，$c\in Y$，由 (4) 的目标传递性和有界表示。若 $z$ 为空便无须证明。由于 $E_j$ 逐点固定 $V_\lambda$ 并固定其整体，$(E_j|z)\circ f=E_j(f)$。于是

$$
  l_m(E_j|z)(y)=l_m(E_j(f))(c)=E_j(l_m(f))(c)=E_j(y),
$$

末式用 $E_j$ 逐点固定 $Y$。取 $z=\eta$ 得 (1) 中整图公式。$l_{j+1}(\eta)\ge\eta$，取限制便有 $\mathcal L_{j+1}$ 中的图。

## 3. 高层上的交换

用 (4) 在 $\mathcal A_j$ 定义目标 $\mathcal D_F$，沿 $E_j$ 取像，目标变成 $\mathcal L_m$。故 $q_m E_j$ 在 $\mathcal D_F$ 上是到 $P$ 的初等映射，逐点固定 $Y$。再由 (5) 得

$$
       q_m E_j\ell_F=q_m E_j l_m U_j
                       =q_m l_m J_j=I_m J_j=\tau_F=q_F\ell_F .
$$

$\mathcal D_F$ 由 $\ell_F[M]$ 和 $Y$ 求值生成，得到 (3)。取 $m=j+1$ 就是 (2)，因 $F=C_j$。

同一论证还有一个稀疏形式。给严格递增的 $f:\omega\to\omega$，若 $f$ 固定 $[0,j+1)$，则

$$
 \begin{aligned}
        E_j U_f(z)&=U_f E_j(z)\qquad(z\in\mathcal A_j),\\
        U_f(E_j|z)&=E_j|U_f(z)
                   \qquad(z\in\mathcal A_j,\ E_j|z\in M).
 \end{aligned}                                                     \tag{7}
$$

这是 (4) 换成 96 式 (3)，新种子取 $V_\lambda$，内部参数 $t_{\operatorname{ran}f}\in B(i_j)$ 被 $E_j$ 固定。取 $z=\eta<\Theta$ 得所有这类 $U_f$ 的精确限制公式。若 $z$ 是序数，(5)、(7) 的逐点等式适用于所有序数，不受 $\Theta$ 的限制。

## 4. 任意有限前缀的相容图

对 $m<n$ 记

$$
              E_{m,n}=E_{n-1}\circ\cdots\circ E_m
                             \restriction\mathcal L_m .
$$

则

$$
       E_{m,n}=q_n^{-1}q_m,\qquad
         E_{m,n} l_m=l_n J_{m,n},\qquad
          \underset{m}{\operatorname{lim}_{\longrightarrow}}
                         (\mathcal L_m,E_{m,n})=P .               \tag{8}
$$

这里 $J_{m,n}=J_{n-1}\circ\cdots\circ J_m$。第一式逐步用 (2)，第二式再用 $I_n J_{m,n}=I_m$。末式由 $\bigcup_m I_m[M]=P$，且每个 $I_m[M]\subseteq q_m[\mathcal L_m]$。这条直极限用的是包含关系递增的 $\mathcal L_m$ 以及高临界点因子。它与 [63](63-two-low-parts.md) 里按包含递减的另一列模型和低临界点映射不同。

特别 $q_m(\xi)$ 对固定序数 $\xi$ 随 $m$ 非增，故终究常值。对每个固定的 $\xi$，亦有 $E_m(\xi)=\xi$ 对充分大的 $m$ 成立。
