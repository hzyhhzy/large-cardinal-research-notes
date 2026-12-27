# 等化子对有界种子稀疏映射的双向封闭

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [96](96-sparse-bounded-maps.md) 及 [102](102-high-factor-prefix.md)、[103](103-high-ordinal-equalizer.md) 的符号。本篇的映射等式若无说明，都只比较 $\Theta$ 上的序数图。$U_f$ 指按递增枚举 $f:\omega\to\omega$ 的有界种子映射，$U_j=U_{\sigma_j}$，$B=l_0$，$d=d_0$。令

$$
              Z=d[\Theta]=\{\xi<\Theta:J(\xi)=U_0(\xi)\}.
$$

若 $a$ 为严格递增的 $\Theta\to\Theta$，写 $a^\flat=d^{-1}a d$ 的前提是 $a[Z]\subseteq Z$。

## 1. 不会把外面的点带进来

有

$$
 \begin{aligned}
               U_f^{-1}[Z]&=Z, & B^{-1}[Z]&=Z,\\
               (U_f^\flat)[\Theta]&=d^{-1}[U_f[\Theta]],&
              B^\flat[\Theta]&=d^{-1}[B[\Theta]],\\
               U_f^\flat U_g^\flat&=U_{f\circ g}^\flat,&
                   U_f^\flat B^\flat&=B^\flat .
 \end{aligned}                                                     \tag{1}
$$

令 $f^{(r)}$ 固定 $[0,r)$，把 $r+j$ 送到 $r+f(j)$。有

$$
                  J U_f=U_{f^{(1)}}J,\qquad
                U_0 U_f=U_{f^{(1)}}U_0 .
$$

前一式由 $J(t_{\operatorname{ran}f})=t_{\operatorname{ran}f^{(1)}}$ 和 $J(M)=M$ 的定义像。低图公式由 89 §1 的逐点最终编码，所有遗漏下标各加一。后一式用 96 的复合律。两式右侧外层图相同且单射，因此 $U_f(\xi)\in Z$ 恰当 $\xi\in Z$。相应地，

$$
                J B=l_1 J,\qquad U_0 B=B=l_1 U_0 ,
$$

由 $J$ 使整条低根列后移一格，或由 103 §2。故 $B^{-1}[Z]=Z$。其余等式用单射性及 96 即得。

由于 $\operatorname{Fix}J\subseteq Z$ 及 $B d=I_0$，

$$
                B^\flat=d^{-1}I_0,\qquad
                  I_0=B d=d B^\flat .
$$

并有

$$
        U_0^\flat=d^{-1}J d,\qquad
         B^\flat[\Theta]=\operatorname{Fix}U_0^\flat\cap\Theta ,
$$

后一个等式由 (1) 和 103 给出。$U_f^\flat,B^\flat$ 是 $N$ 中的序数函数，与各自原图在 $\nu$ 以下相同。这里未断言它们属于 $M$ 或保留 $M$ 的整个初等理论。

## 2. 两层中用同一低图计算

取 $a=U_f|\Theta$ 或 $a=B|\Theta$。有

$$
          B(a)=\widehat I_0(a^\flat)\in \mathcal L_0\cap G,\qquad
                  I_0(a)=q_m(B(a))\in P\quad(m<\omega).           \tag{2}
$$

特别

$$
        \widehat I_0(B^\flat)=T,\qquad
        a^\flat\in M\iff B(a)\in P,\qquad
        a^\flat=a\iff B(a)=I_0(a).
                                                                    \tag{3}
$$

若 $a=B|\Theta$，(2) 已由 103 的 $T=B(B|\Theta)=D^{-1}s$ 和 $\widehat I_0(d)=D$ 给出。下面证稀疏图的情形。

令 $p_r(j)=r+j$。利用 96 式 (3) 及 $l_r U_{p_r}=B$，

$$
                  B(a)=l_r(U_{f^{(r)}}|\Theta).
$$

具体地，$U_{p_r}$ 把 $U_f$ 送到 $\mathcal D_{[r,\infty)}$ 内计算的 $U_{f^{(r)}}$，它是后者的限制，在序数上为整图。给 $j<r$，$J_j$ 把上式右边的 $l_r$ 送到 $l_{r+1}$ 并把 $U_{f^{(r)}}$ 送到 $U_{f^{(r+1)}}$，故 $J_j$ 固定 $B(a)$。另一方面 $U_j B=B$，于是 $E_j$ 也固定 $B(a)$。再用 102 式 (2)，即得

$$
                   q_m(B(a))=q_0(B(a))=I_0(a).
$$

取序数上逐点最终值，得 $D B(a)=I_0(a)D$。由 $\widehat I_0(d)=D$，这个等式正给

$$
               \widehat I_0(a^\flat)=D^{-1}I_0(a)D=B(a).
$$

即得 (2)。因为扩张首次极限将 $M=L(X)$ 送到 $P=L(X_*)$，得到 (3)。

这里把 $B(U_f|\Theta)$ 送入 $P$ 与把它看成 $\mathcal L_0$ 内的函数是两件事。前者是比较映射 $q_m$ 的像。两层域分别由 $R_\omega$ 及 $X_*$ 得到，低图同为 $I_0(t_{\operatorname{ran}f})$。一旦发现两处的序数图不同，(3) 会给出 $U_f^\flat\ne U_f$，但尚不能单凭此说明 $U_f^\flat\notin M$。

## 3. 任意有界序数关系的检验

给 $A\in M$，$A\subseteq\eta^n$，$\eta<\Theta$，则

$$
      J(A)=U_0(A)
        \quad\Longleftrightarrow\quad
     (\exists C\in M)\ I_0(C)=B(A).                               \tag{4}
$$

成立时 $C$ 唯一，$C$ 也是 $\Theta$ 上的有界序数关系，且

$$
                 C(\xi_0,\ldots,\xi_{n-1})
           \iff A(d(\xi_0),\ldots,d(\xi_{n-1})).
                                                                    \tag{5}
$$

事实上 $J(B(A))=l_1(J(A))$ 且 $B(A)=l_1(U_0(A))$，故左侧恰当 $B(A)$ 被 $J$ 固定。若右侧成立，用 [Schlutzenberg 定理 4.2 证明中的 Claim 8](https://arxiv.org/pdf/2006.01077#page=22) 即知固定。

反过来，$B(A)$ 是 $M$ 中有界的序数关系，若被 $J$ 固定则由 [同文引理 6.4](https://arxiv.org/pdf/2006.01077#page=32) 属于 $G$。由于有界，$B(A)\in P$，这里用 $G,P$ 对 $\Theta$ 以下有界序数关系的一致性。令 $\widehat s:G\to G'$ 为下一次扩张首次极限，则

$$
          \widehat I_0(B(A))=\widehat s(B(A)).
$$

这是全体 $J_j$ 都固定 $B(A)$ 时的逐点最终值计算。在 $\widehat I_0$ 的目标 $G$ 内，$\widehat s$ 是按 $k$ 一致定义的类图，且 $\widehat I_0$ 送 $J$ 到 $k$。因此在 $\widehat I_0$ 的值域内，按该定义对 $\widehat I_0(B(A))$ 取唯一原像，便得 $B(A)$ 也在其值域。由 $B(A)\in P$ 得它有原像 $C\in M$。最后 $I_0(\xi)=B(d(\xi))$ 逐坐标代入，得到 (5)。

若仅假定 $A\subseteq\Theta^n$，同证仍得唯一 $C\in N$ 使 $\widehat I_0(C)=B(A)$，并有 (5)，但没有有界性就没有上面的 $C\in M$ 推论。
