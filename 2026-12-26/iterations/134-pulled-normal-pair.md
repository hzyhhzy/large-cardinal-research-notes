# 三条高层列在原始高度的三个超滤子

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [133](133-high-normal-pair.md)。为避免改变参数，特取 $t_0$ 为一个 $\lambda\to V_\lambda$ 双射的序数关系码，$t=I_0(t_0)=B(t_0)$，编出 130 的 $Y,z$。$t_0$ 也可空置。记

$$
        \eta=e_\kappa=E\beta,\qquad
        a=U\gamma,\qquad
        \gamma=\sup_{i<\kappa}e_i,\qquad
                       \gamma<\beta<a<\eta<J\gamma .
$$

对 $b=\beta,a,\eta$ 三个种子，令

$$
     D_b=\{C\in\mathcal P^M(\gamma): b\in J(C)\}.
$$

这些都在 $M$，因为 $J$ 在 $\mathcal P^M(\gamma)$ 上的限制属于 $M$，见 [102](102-high-factor-prefix.md) 和编码引理。$D_b$ 在 $M$ 对长度小于 $\kappa$ 的列完备，含每个尾段。后者因为 $J[\gamma]\subseteq\beta$。记由 $J,\kappa$ 在 $\kappa$ 上导出的正规测度为 $D$，则

$$
                  D_\eta=(e|\kappa)_*D .                          \tag{1}
$$

这是 $J(e|\kappa)(\kappa)=e_\kappa=\eta$。

## 1. 与三个尾判据对应

对 $b$ 依次取 $\beta,a,\eta$，分别记 $b[m]=\beta_m,\zeta_m,\eta_m$。则

$$
        b[m]=I_{m+1}(J^{\circ m}(b)),\qquad
         C\in D_b\iff b[m]\in I_0(C) \quad(m<\omega).              \tag{2}
$$

对 $\beta$，用 [106](106-high-critical-sequence.md) 的 $I_{m+1}(\beta_m)=\beta_m$。对 $\eta$，用 $I_{m+1}(\eta_m)=\eta_m$，因为 $l_{m+1}$ 固定该项且 $\eta_m<\beta_{m+1}$。对 $a$，用 $J^{\circ m}U\gamma=U_m\gamma_m$ 及

$$
    I_{m+1}U_m\gamma_m=q_{m+1}l_{m+1}U_m\gamma_m
                     =q_{m+1}l_m\gamma_m=\zeta_m.
$$

最后因 $I_0=I_{m+1}J^{\circ(m+1)}$，即得第二式。

更一般地，对所有 $A\in\mathcal P^P(\mu)$，

$$
                  A\in I_0(D_b)
         \iff (\forall^\infty m)\ b[m]\in A
         \iff (\exists^\infty m)\ b[m]\in A.                       \tag{3}
$$

取 $r$ 和 $C\in M$ 使 $A=I_r(C)$，则 $C\subseteq\gamma_r$。在第 $r$ 步按 $J_r$ 从 $J^{\circ r}b$ 导出的序数测度就是 $J^{\circ r}(D_b)$。理由是 $J^{\circ r}$ 在有界序数集上对 $J$ 的限制取像给 $J_r$ 在相应段上的限制，这是 [主 26](../main/26-independent-roots.md) 的扩张移位公式。对 $m\ge r$ 将 (2) 从第 $r$ 步起重用，就得

$$
       b[m]\in I_r(C)\iff C\in J^{\circ r}(D_b)
                          \iff I_r(C)\in I_0(D_b).
$$

$G$ 与 $P$ 在 $\mu$ 的子集上一致，所以在 $G$ 上也是同一判据。

## 2. 两个不同原测度在构造模型上合并

记 $S_0=d^{-1}[S]$ 如 [129](129-cofinality-layers.md)。在 $N$ 中按 133 的谓词约定构造

$$
                       K=L[t_0,S_0,D_\eta].
$$

则

$$
 \begin{gathered}
          \widehat I_0(K)=H^+,\qquad
            D_\beta\cap K=D_\eta\cap K\in K,\\
      D_a\cap K,\quad D_\eta\cap K
        \quad\text{均为 $K$ 上的 $\gamma$ 正规测度且不同。}       \tag{4}
 \end{gathered}
$$

此处 $\widehat I_0(K)$ 是把类定义取像，测度正规只问 $K$ 中的回落函数。

事实上 $\widehat I_0(S_0)=S$，$I_0(D_\eta)$ 在 $G$ 中按 (3) 即 $\eta_m$ 的尾判据。由 133，目标层级就是 $H^+$。由 133 式 (2) 及 (3)，$I_0(D_\beta)$ 与 $I_0(D_\eta)$ 在 $H^+$ 上的限制相等，等于 $W_{\eta_*}^+\in H^+$。而 $I_0(D_a)$ 的限制是另一个正规测度 $W_\mu^+$。沿 $\widehat I_0$ 反映得 (4)。因此 $K$ 满足 ZFC，认为 $\gamma$ 可测。若用所写非空 $t_0$，它同时含 $V_\lambda$ 的所有成员及 $D$，但没有 (1) 的函数 $e|\kappa$，因为该函数在 $\gamma$ 共尾。$K$ 不一定包含在 $M$，但它的 $\gamma$ 子集都在 $M$，用 [主 22](../main/22-intersection.md)。

## 3. 三者在原模型中各不相同

$D_a$ 与另外两者的区别已由 (4) 给出。虽然 $D_\beta$ 和 $D_\eta$ 在 $K$ 的限制相同，由 (1) 只须检验 $\operatorname{ran}(e|\kappa)$ 即可在 $M$ 区别它们。$\beta\notin\operatorname{ran}J(e|\kappa)$，因为 $\beta$ 在 $M$ 奇异，而 $e$ 只枚举正则。

更强地，$D_\beta,D_a$ 都不集中于 $M$ 中任何大小至多 $\lambda$ 的集合。若 $b\in J(C)$ 且 $C$ 可由 $\lambda$ 枚举，取满射 $g:\lambda\to C$。此时 $b=J(g)(\xi)=E(U(g)(\xi))$，其中 $\xi<\lambda$，所以 $b\in\operatorname{ran}E$。但 $\beta,a\in[\beta,E\beta)$ 均不在该值域内。

在 $M$ 中还可统一向下投影这三个测度。定义 $r:\gamma\to\kappa$ 取 $r(\alpha)=\min\{i<\kappa:\alpha<e_i\}$。则 $J(r)(\beta)=J(r)(a)=\kappa$，所以前两者均投到 $D$。在 $\eta$ 处这个严格不等式会越过一项，故统一时改取 $r'(\alpha)=\min\{i<\kappa:\alpha\le e_i\}$，即有

$$
                      r'_*D_b=D\qquad(b=\beta,a,\eta).
$$

由 (2) 也得到从每一条高列向原有 $\kappa_m$ 列的逐坐标投影。
