# 第二个种子也正规，并可单独内化

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [130](130-high-common-shifts.md)、[131](131-high-seed-separation.md)、[132](132-high-hull-gap.md)，使用同样的

$$
       \gamma_m<\beta_m<\zeta_m=l_m\gamma_m<\eta_m<\gamma_{m+1},
             \qquad q_m\zeta_m=\mu,\quad q_m\eta_m=\eta_* .
$$

## 1. 两个正规超滤子

在 $H$ 的 $\mu$ 子集上，$W_\mu$ 和 $W_{\eta_*}$ 都正规，且两方向均无属于 $H$ 的 Rudin–Keisler 约化。另有

$$
        C_{\eta_*}\cap\eta_*=\mu,\qquad
          \sup C_\mu\le\eta_* ,                                  \tag{1}
$$

其中求值集合按 132 定义。

$W_\mu$ 的正规性见 131。第二个测度的关键在 $\eta_m$ 的**前一项**。取 $f:\mu\to\mu$ 属 $H$，选 $m$ 足够大使 $E_m(f)=f$。若 $f(\eta_m)<\eta_m$，把这个不等式沿 $E_m$ 反读，得到

$$
        f(\beta_m)<\beta_m,\qquad
               f(\eta_{m+i})=f(\beta_m)\quad(i<\omega).
$$

这里 $\beta_m=\operatorname{crit}E_m$，$E_m(\beta_m)=\eta_m$，而且 $E_m$ 在该列上继续向后移位。由 131 式 (2) 得正规性，且若 $j_\infty(f)(\eta_*)<\eta_*$，则该值小于 $\mu$，证明 (1)。同一反读说明，对每个 $A\in\mathcal P^H(\mu)$，

$$
       A\in W_{\eta_*}\iff(\forall^\infty m)\ \beta_m\in A
                   \iff(\exists^\infty m)\ \beta_m\in A .         \tag{2}
$$

两个超滤子在 $S\cap\mu$ 上取值相反。若属于 $H$ 的 $f$ 将一个推到另一个，源测度不能集中于 $f(\xi)<\xi$，否则目标测度主。也不能集中于 $f(\xi)>\xi$，否则目标测度几乎处处有回落函数 $y\mapsto\min f^{-1}[\{y\}]$，它单射，不可能几乎处处为常值。因此 $f$ 模源测度为恒等，矛盾。这一步只用对 $H$ 函数的正规性，没用两个测度都属 $H$。

## 2. 加入一个尾判据作为谓词

在 $M$ 中定义

$$
     \mathcal T=\{A\subseteq\mu:(\forall^\infty m)\ \eta_m\in A\},
                  \qquad H^+=L[t,S,\mathcal T],
$$

其中 $t$ 是用 130 的 $z$ 和 $\lambda_*$ 对 $(Y,z)$ 所取的序数关系码。可直接把双射拉回的隶属关系连同常数用序数编码。所有 $E_j,q_j$ 都固定它，所有充分晚的 $J_j,U_j$ 也固定它，见 [96](96-sparse-bounded-maps.md)。方括号表示按相对可构造层级作谓词构造。尤其 $\mathcal T$ 在每一层只用于判定已有对象是否属于它，并未将其成员全放入底集。

令 $H'^+$ 在 $P$ 中用 $t,S^P$ 和 $\mu'$ 上的同一判据构造，这次取列 $(I_0(\eta_i):i<\omega)$。则

$$
  \begin{gathered}
      H\subseteq H^+\subseteq\mathcal L_0\cap G,\qquad
             H'\subseteq H'^+\subseteq P,\\
      E_m:H^+\to H^+,\qquad q_m:H^+\to H'^+,\qquad
                j_\infty^+=\lim_m q_m:H^+\to H'^+ .              \tag{3}
  \end{gathered}
$$

两个模型满足 ZFC，$\operatorname{crit}j_\infty^+=\mu$。130–132 的结论对这两个模型全部适用，超滤子依新域记为 $W_\mu^+,W_{\eta_*}^+$，第 1 节的正规性和不可约化性也成立。现在更有

$$
                  W_{\eta_*}^+\in H^+ .                           \tag{4}
$$

验证如下。谓词为集合的相对可构造层级有规范良序，且是满足 ZFC 的传递内模型。这里每个谓词对给定层的限制也都在下一层，所用谓词只涉及有界秩。尤其取一层包含模型的整个 $\mu$ 幂集，限制 $\mathcal T$ 就取得 $\mathcal T\cap H^+$。由于 $(\eta_m)$ 在 $\mathcal L_0$，按层归纳构造与 $M$ 一致，故 $H^+\subseteq\mathcal L_0$，同理于每个 $\mathcal A_j$ 和 $\mathcal L_j$。

$E_m$ 将 $\eta$ 列送到整个列删去第 $m$ 项所得的列，故尾判据未变。这给第一个初等映射。$q_m$ 将该列第 $n$ 项（$n\ge m$）送到 $I_0(\eta_{n-m})$，因 $q_m l_m=I_m$ 且 $l_m$ 逐点固定各项。故第二个初等映射的目标为 $H'^+$。两边的规范良序都按同一层级递归自然给出。每个对象由该良序中的位置决定，$q_m$ 在序数上的逐点最终值及直极限性质遂给出 (3) 的最后一个初等映射和 $\bigcup_m q_m[H^+]=H'^+$。

足够晚的 $J_m$ 固定 $t,S$，把 $\eta$ 列送到删去第 $m$ 项所得的列，也固定这个构造。由于每个序数最终被所有 $J_m$ 固定，每个 $H^+$ 对象都有同样的稳定性。$H^+$ 传递，用 [Schlutzenberg 引理 6.4](https://arxiv.org/pdf/2006.01077#page=32) 得 $H^+\subseteq G$。至此 130–132 所用的相容性、最终值、两个环境中的包含都已验证。特别由 131 式 (2)，$W_{\eta_*}^+=\mathcal T\cap H^+$，给出 (4)。

所以 $H^+$ 内部认为 $\mu$ 可测。这个论证没有给出 $W_\mu^+\in H^+$。由 131 只知道两个测度作为集合都在 $P$。
