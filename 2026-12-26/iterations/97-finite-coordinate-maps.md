# 有限坐标模型的有界种子映射

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [55](55-bounded-seed-factors.md)、[90](90-coordinate-bases.md)、[96](96-sparse-bounded-maps.md)。对有限 $F=\{d_0<\cdots<d_{m-1}\}$，取 $r$ 使 $F\subseteq r$，置

$$
        \tau_F=I_r\Pi_a:M\longrightarrow P,\qquad
            a\text{ 递增枚举 }F\cup[r,\infty).
$$

不依赖 $r$，因为改为 $r+1$ 时在 $\Pi_a$ 左边多接一项 $J_r$，而 $I_{r+1}J_r=I_r$。若 $F=[0,m)$，则 $\tau_F=I_m$。空集的情形 $\tau_\varnothing=I_0$。

**结论。** 存在初等映射

$$
       M\xrightarrow{\ \ell_F\ }\mathcal D_F
                         \xrightarrow{\ q_F\ }P,\qquad
          q_F\ell_F=\tau_F,\qquad \ell_F(X)=K[F] .                \tag{1}
$$

此处 $q_F$ 是有限坐标因子，与 [17 §2](17-ordinal-root-test.md) 中高根模型的同名映射无关。$\ell_F$ 在 $M$ 内可由 $\tau_F|V_\lambda$ 定义，$\ell_\varnothing=B$。有

$$
 \begin{gathered}
         \ell_F|X=\tau_F|X,\qquad q_F|K[F]=\mathrm{id},\\
    \nu<\operatorname{crit}q_F<\Theta,\qquad q_F|\Theta\notin M,\\
        U_f\ell_F=\ell_{f[F]},\qquad
          \ell_F U_{\sigma_j}=\ell_{F\setminus\{d_j\}}
                                 \quad(j<m).                      \tag{2}
 \end{gathered}
$$

最后两式对全模型成立。这里 $f:\omega\to\omega$ 任意严格递增，$U_f$ 见 96。

## 1. 底集

有

$$
        \tau_F J^{\circ m}=I_0,\qquad
        \tau_F(e_j^m)=x_{d_j}\quad(j<m),\qquad
                        [\tau_F[X]]_Y=K[F].                       \tag{3}
$$

首式由 $a$ 去掉前 $m$ 项正好是 $[r,\infty)$ 的枚举。第二式用 [极限模型 63 §3](../limit-models/63-finite-range-division.md) 的低图公式 $\Pi_a(e_j^m)=e_{d_j}^r$，再用 $I_r(e_{d_j}^r)=x_{d_j}$。这里只插入 $r$ 以下的遗漏位置，若在末尾插入一位则用 $J_s\cdot E_j^s=E_j^{s+1}$。

由前两式，左侧有界种子闭包包含 $R_\omega$ 各成员及 $x_i$（$i\in F$）。它初等于 $X_*$，见 55 §1，故由 [94 §3](94-paired-bounded-supports.md) 包含 $K[F]$。反向令 $A=F\cup[r,\infty)$。$D_m^A=I_r|X$，而 $\Pi_a[X]\subseteq S_A$。由 90 式 (3)、(4)、(5) 得 $\tau_F[X]\subseteq K[F]$。后者对 $Y$ 求值封闭，故得 (3)。

在 $P$ 中对 $\tau_F[M]$ 和 $Y$ 取有界求值闭包并坍缩，如 55 §1，按 (3) 所得正是 $\mathcal D_F=L(K[F])$。这给出 (1) 及 (2) 第一行。两因子都固定 $\nu,\Theta$，由 $\tau_F$ 固定二者。序数 $\nu$ 以下的良序码可以在 $K[F]$ 中取，故 $q_F$ 至少逐点固定到 $\nu$。$\ell_F$ 的任意给定集合限制在 $M$ 中。若 $q_F|\Theta$ 也在 $M$，则 $\tau_F|\Theta$ 同样如此，然而它逐点支配 $I_r|\Theta$，后者又支配 $J_r|\Theta$，由 55 §2 不可能。这给出 (2) 第二行。

## 2. 重编号和删除

先证

$$
                 \Pi_f\tau_F|X=\tau_{f[F]}|X .
$$

对 $f=\sigma_s$，取 $r>s$，用 $J_s I_r=I_{r+1}J_s$，见 [极限模型 26 式 (3)](../limit-models/26-different-grounds.md)。$\sigma_s\circ a$ 的值域是 $\sigma_s[F]\cup[r+1,\infty)$，故等式成立。一般 $f$ 用 $X_*\subseteq G$ 上逐点稳定和 $F$ 有限。由 89 §3 的关系码计算，$U_f$ 在 $X_*$ 各成员上等于 $\Pi_f$，因为每个成员的传递闭包可在 $M$ 中用 $\lambda$ 枚举。因此 $U_f\ell_F$ 与 $\ell_{f[F]}$ 在 $X$ 上有相同作用，且由 90 式 (6) 两者的目标同为 $\mathcal D_{f[F]}$。两者都在 $M$ 由给定集合参数定义，故按 [17 §3](17-ordinal-root-test.md) 的最小序数分歧论证在全部序数上一致。这里固定所用的有界求值与坍缩公式，最小分歧只需对给出共同目标及相应初等映射的参数量化。也可把合法性写为共尾及 $\Delta_0$ 初等，再按 Gaifman 的归纳升级。由 $M=L(X)$ 得全等。

若 $j<m$，则 $\tau_F J_j=\tau_{F\setminus\{d_j\}}$，因为 $a\circ\sigma_j$ 正好去掉 $d_j$，后面的连续尾段不变。在 $\mathcal D_F$ 内取 $U_{\sigma_j}$ 的定义像，即按 $\ell_F(i_j)$ 计算有界求值。由定义传递，

$$
          \ell_F U_{\sigma_j}
                    = b^{\mathcal D_F}_{\ell_F(i_j)}\ell_F .
$$

后一个复合在 $X$ 上的作用就是 $\tau_F J_j|X$。整个目标由复合的值域及 $Y$ 求值生成，因第一步的种子属于 $Y$，经第二步送入 $Y$，可把两次求值合并。按 55 §1 或 96 §1 的同构计算，此复合恰为 $\ell_{F\setminus\{d_j\}}$。此证同时给

$$
                  K[F]\cap B(\ell_F(i_j))=K[F\setminus\{d_j\}],
                                                                    \tag{4}
$$

用 [57 式 (3)](57-i1-bounded-ultrapower.md)，这里 $B(\cdot)$ 在 $X_*$ 上计算。

## 3. 祖先图和末段

令 $u_F=\ell_F(i_0)$，$k_0=k|Y$，$k_{l+1}=k_l\cdot k_l$。由 (3)，$\ell_F(i_m)=k_0$，因为 $a$ 把 $m$ 之后的整段移到 $r$ 之后，$\Pi_a(i_m)=i_r$。故

$$
        \ell_F(i_{m+l})=k_l,\qquad
           u_F^{\circ m}=g_F|Y,\qquad
                     u_F\text{ 是有序元组 }\vec x_F\text{ 的祖先图}.
$$

后两式在 $m>0$ 时直接用 (3) 的第二式与 [85 式 (1)](85-tuples-and-ancestors.md)。这里应用的低图运算在 $K[F]\prec X_*$ 和 $X_*$ 上一致。$m=0$ 时取 $u_\varnothing=k_0$。

给任意严格递增 $f$，记 $A=\operatorname{ran}f$，$F'=\{d_j:j<m,\ j\in A\}$，$l=|F'|$。令 $a'$ 枚举 $(A\cap m)\cup[m,\infty)$，写 $f=a'\circ h$，则 $h$ 固定 $[0,l)$。把 (2) 用于 $a'$ 的有限删除，得到

$$
             \ell_F U_f=\ell_{F'} U_h,\qquad
                       \ell_F(\mathcal D_A)\subseteq\mathcal D_{F'}.
                                                                    \tag{5}
$$

对右式，$\ell_F(\mathcal D_A)$ 指参数定义的像。左式两边的目标都是在 $\mathcal D_{F'}$ 中按 $\ell_{F'}(t_{\operatorname{ran}h})$ 取有界求值所得的内模型。若 $A$ 包含 $[m,\infty)$，则 $h=\mathrm{id}$，右式为相等。特别

$$
                \ell_{[0,m)}(\mathcal D_A)\subseteq\mathcal D_{A\cap m}
$$

对任意 $A$ 成立，有限 $A$ 可先扩大为 $A\cup[m,\infty)$。
