# 从有界种子支撑到普通值域和精确支撑

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [79](79-hull-support.md)、[84](84-two-base-recovery.md)、[85](85-tuples-and-ancestors.md)、[87](87-successor-comparison.md) 的记号。在首次极限底集 $X_*$ 上，低图均在 $X_*$ 中，$k=J_\omega|Y$。$p_F=g_F|Y$ 为实际有限有序根组的复合，空集给恒等。若用小写 $q$ 表示低图，则大写 $\widetilde q$ 表示已另有依据的高层真提升。

## 1. 低图的精确支撑和因子

取 $k$ 的 I1 低图根 $q$。对任意 $A\subseteq\omega$，定义

$$
                     \mathcal E_A=\bigcap_{i\in A}x_i^+[X_*].
$$

则有

$$
 \begin{aligned}
            R_A\subseteq B(q)
              &\iff \mathcal E_A\subseteq q^+[X_*]\\
              &\iff (\exists F\subseteq A\text{ 有限})\
                               p_F^+[X_*]\subseteq q^+[X_*].
 \end{aligned}                                                      \tag{1}
$$

正向由 79 得有限 $F$ 使 $B(p_F)=R_F\subseteq B(q)$，再由 85 的普通复合平方及 87 式 (4) 得最后一行。最后一行推出首行右端，因为 85 的值域交给 $p_F^+[X_*]=\mathcal E_F$。首行右端推出左端，因为 $[\mathcal E_A]_Y=R_A$。有限时直接用 85，无限时 $\mathcal E_A=I_0^A[X_A]$，见 [主 33 §4](../main/33-prefix-reading.md) 在稀疏模型中按 $\Pi_A$ 的版本。也可直接取 $r$ 使 $z\in\mathcal E_A$ 属于 $I_r^A[X_A]$，在 $p_{F_r}^+$ 下取唯一原像，$F_r$ 是 $A$ 的前 $r$ 项。因这些低图都在 $I_r^A[X_A]$ 内，原像也在其中，故 $z\in I_0^A[X_A]$。

设 $F$ 有限非空，$n=|F|$，$h$ 为 85 的祖先图，$p=p_F=h^n$，$h_n=k$。则 (1) 的 $R_F\subseteq B(q)$ 还等价于存在一张 I1 低图或恒等图 $d$，满足

$$
                 q\circ d=p,\qquad d\circ h=p,\qquad
                          d\cdot h=q .                             \tag{2}
$$

当包含成立时令 $d=q^{-1}p$，由值域包含得 $d^+=(q^+)^{-1}p^+$ 是 $X_*$ 上的初等自嵌入。取 $h$ 处的值，$p^+(h)=k=q^+(q)$，故 $d^+(h)=q$，从而 $d\circ h=q\circ d=p$。$n\ge2$ 时 $d(\lambda_j)=\lambda_{j+n-1}$，临界列共尾。这里还用若临界列在 $\lambda_*$ 有界，则取其上确界 $\gamma$ 得 $Y$ 内非平凡的 $V_{\gamma+2}$ 自嵌入，违反 Kunen 定理。$n=1$ 时 82 给出恒等因子。

反过来，对任一 I1 图或恒等图 $d$，只要 $d\circ h=p$，令 $q=d\cdot h$，则 $q\circ d=p$，且 $q\cdot q=q(d(h))=p(h)=k$，故 (2) 给出所需根及包含关系。$q$ 由 $d$ 唯一确定，$d$ 也由 $q$ 唯一确定。这个结论只在低秩层成立，尚未断言 $d$ 和 $q$ 有真提升。

## 2. 见证已有高层真图时

若 $\widetilde q\in N$ 是 $H_*$ 上 $J_\omega$ 的真根，低图为 $q$，则

$$
      \widetilde q\in D_A
        \quad\Longleftrightarrow\quad R_A\subseteq B(q)
        \quad\Longleftrightarrow\quad F(q)\subseteq A .
                                                                    \tag{3}
$$

最后一个 $F(q)$ 指 79 式 (3) 的低图最小支撑。因此它与 [28](28-seed-hulls.md) 的高层最小支撑完全一致。

正向由 28 的有限支撑和普通值域包含。反向由 (1) 先取有限 $F\subseteq A$ 使 $p_F^+[X_*]\subseteq q^+[X_*]$。实际的 $g_F,\widetilde q$ 存在于 $N$ 内。要用 [17 §3](17-ordinal-root-test.md)，还需提升这个值域包含到 $\Theta$。为避免把低图上的表示直接用到任意序数参数，可按下列方法处理。

取 $r$ 足够大，使 $F\subseteq r$、$\widetilde q\in O_r$，后者由 [主 28](../main/28-finite-support.md)。由 17 §3 及 [26 §3](26-common-application.md)，有

$$
                g_{[0,r)}[H_*]\subseteq\widetilde q[H_*].
$$

这里 17 给序数上的一致性，26 再给低图及 $H_*$ 一致性。由 28 §1 的有限生成公式，$g_F[H_*]$ 是由 $g_{[0,r)}[H_*]$ 和有限多个属于 $p_F^+[X_*]$ 的参数经求值得到。后者已经在 $\widetilde q[H_*]$ 里，故有 $g_F[H_*]\subseteq\widetilde q[H_*]$。用 17 §3 得 $\widetilde q\in O_F\subseteq D_A$，证明 (3)。

还可只检验 $\nu$ 以下的序数。设 $F$ 非空有限，则

$$
 \widetilde q\in O_F
   \quad\Longleftrightarrow\quad
      (\forall\alpha<\nu)\ \widetilde q(\alpha)\le g_F(\alpha).
                                                                    \tag{4}
$$

正向 17 已知。反向 87 式 (1) 给 $\widetilde q|\nu=b_q|\nu$，同样 $g_F|\nu=b_{p_F}|\nu$，因真图和相应有界种子映射在低端相同，所以送同一良序码到相同的良序码。再用 87 式 (4) 和本节有限生成论证即可。更低的判据是 $p_F[\lambda_*]\subseteq q[\lambda_*]$，但仅有在 $\lambda_*$ 以下的逐点支配尚未由此证明足够。

## 3. 直接恢复 $e$ 的完整低端

设 $A$ 无限，$e=I_0^A$。用 83 的 $D_A^0$ 有

$$
                   e[X_A]=\bigcap_{q\in D_A^0}q^+[X_*].
                                                                    \tag{5}
$$

右向由 (1)，反向因 $D_A^0$ 含全部实际 $x_i$，$i\in A$。因此 $L(X_*,R_A)$ 中给定 $k$ 的低图这一额外的 $X_*$ 元素，直接取 (5) 的传递坍缩的逆，就得到 $e|X_A$。这里 $X_A$ 为传递集合，$e|X_A$ 是到 (5) 所给结构的同构。此法无需先取 84 的两个枚举，代价是计算中多用了一个低图参数。
