# 交模型的一般选择公理阈值及可数依赖选择

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

依 [68](68-diagonal-support.md)，同时适用于 I2 全宇宙迭代、I1 有界种子迭代及 I0 稀疏系统的有界种子迭代。$B_n$ 为有限阶段，$B_\omega$ 为直极限，$W=\bigcap_n B_n$。$\mathfrak b$ 表示 $\omega^\omega$ 在最终支配关系下的最小无界族大小。这些实数集合及其良序均在共同 $V_\lambda$ 中，故 $\mathfrak b$ 绝对，$\omega_1\le\mathfrak b<\kappa_0$。

**定理。** $W$ 满足 ZF 和可数依赖选择。对每个序数 $\theta$，

$$
                        W\models\mathrm{AC}_\theta
                             \iff \theta<\mathfrak b .
                                                                    \tag{1}
$$

其中 $\mathrm{AC}_\theta$ 指对任意 $\theta$ 长非空集合列有选择函数。右侧失败时由 [65](65-choice-failure.md)、[67](67-i2-choice-degrees.md) 已知选择失败。以下证明另一个方向。

## 1. 在交内识别单个候选答案

取任意序数 $\beta>0$。按 [64 §1](64-intersection-cover.md)，在 $B_\omega$ 内的下一次相同直极限映射记为 $s$。三个系统均有

$$
      i_{n,\omega}(z)=s(z)\quad(\forall^\infty n)
                                             \qquad(z\in B_\omega),
$$

因为若 $z=i_{m,\omega}(w)$，则从任何 $n\ge m$ 都可如此表示，对该表示的求值再施一次 $i_{n,\omega}$ 即得。取 $\gamma=s(\beta)$。

对 $z\in V_\beta^W$，定义

$$
         \phi_\beta(z)=
           \{\vec y\in{}^\omega V_\gamma^{B_\omega}:
                   \vec y=^*\langle i_{n,\omega}(z):n<\omega\rangle\}.
$$

如 [66 §2](66-germ-recovery.md) 所示，整张 $\phi_\beta\in W$ 且它是单射。为兼顾 I2 的情形，注意 $V_\gamma^{B_\omega}$ 作为单个集合在 $W$，且 $W$ 在每个 $B_m$ 内可定义。$B_m$ 计算所有 $n\ge m$ 的求值，删去有限开头后各项均在规定域内，故实际的全部有限变体可在每层计算。不要求 $B_\omega$ 是 $W$ 的可定义类。

给定 68 的函数表 $\vec G$ 和一列 $\vec p\in{}^\omega Y'$，在 $W$ 内检查

$$
                \langle G_m(\vec p|m):m<\omega\rangle
                          =^* \vec y\quad\text{对某个 }\vec y\in\phi_\beta(z).
                                                                    \tag{2}
$$

对这些输入最多有一个 $z\in V_\beta^W$ 满足 (2)。若 $\vec G$ 是 68 为实际 $z$ 求得的表，$\vec p=r_d$，则 (2) 成立。这里的有限改动是指**输出列**的有限改动。改变 $\vec p$ 的有限项可能改动所有后续输出，下面将保留这些项作为不同的候选。

## 2. 少于 $\mathfrak b$ 个外部答案的统一可良序候选

取 $\theta<\mathfrak b$ 和 $B_0$ 中的一列 $z_\xi\in V_\beta^W$。则在 $W$ 中有同一张表

$$
                 a:\theta\times\lambda'\longrightarrow V_\beta^W
$$

使对每个 $\xi$，$z_\xi$ 出现在第 $\xi$ 行。并不要求实际的出现位置列在 $W$。

用 68 的同时表示得到 $\langle\vec G^\xi:\xi<\theta\rangle\in B_\omega$ 和 $\langle d_\xi:\xi<\theta\rangle\in V_\lambda$。取单个 $d\in\omega^\omega$ 最终支配所有 $d_\xi$。单列 $r_d\in W$。在 $W$ 内对每一行，用 $r_d(m)$ 限于 $V_{\lambda_{d_\xi(m)}}^{B_\omega}$ 生成一列 $p_\xi$，若 $d_\xi(m)>d(m)$ 就填空集。所用高度和秩段整列属于 $B_\omega$，故

$$
                   \langle p_\xi:\xi<\theta\rangle\in W,\qquad
                   p_\xi=^* r_{d_\xi}.
$$

$Y'$ 在 $B_\omega$ 有 $\lambda'$ 枚举。故在 $W$ 内可统一编号每一列 $p_\xi$ 的全部有限改动，允许改动任意有限位置为任意 $Y'$ 元素。对每个改动后的列作 (2)，有答案就填唯一答案，若没有就填 $\varnothing$。得到所求的 $a$，因为实际的 $r_{d_\xi}$ 必在枚举中。虽然 $\lambda'$ 在交中可被压小，这不妨碍用它作序数下标。

若 $\langle A_\xi:\xi<\theta\rangle\in W$ 是非空集合列，在 $B_0$ 用选择取 $z_\xi\in A_\xi$，并以 $\beta$ 界住这些集合的秩。用刚得到的表，在 $W$ 内取每行第一个属于 $A_\xi$ 的答案，即得 (1)。

## 3. 可数依赖选择

设 $A,R\in W$，$A$ 非空，$R\subseteq A^2$ 在 $A$ 上处处有后继，给定起点 $z_0\in A$。在 $B_0$ 中同样如此，因为这些是有界断言。先用该处的可数依赖选择取实际的一条 $R$ 链 $\langle z_n:n<\omega\rangle$。I2 的 $B_0$ 满足全选择，I1 和 I0 情形所需的可数依赖选择按下面的良序树论证。

对于 $B_0=L(V_{\lambda+1})$，先在 $B_0$ 中给定 $\alpha$ 及从 $\alpha\times V_{\lambda+1}$ 的子集到 $A$ 的满射。取外部链和每项的一个原像，把整列底集参数平坦编码到 $V_{\lambda+1}$。在 $B_0$ 固定这列参数，构造 $\alpha$ 上的有限序列树，要求配合相应底集参数解码成 $R$ 链，且起点正确。这棵树在外部有分支，因此在 $B_0$ 不良基，因为序数秩绝对。对于良序字母表，沿每步最小的仍有不良基子树的后继走即得一条内部链。故 $B_0$ 满足所需选择。稀疏情形沿稀疏映射搬运。

现在对 $B_0$ 的实际链应用 §2。$W$ 中有候选表 $a$。在 $W$ 中构造 $\lambda'$ 上的有限下标列树，要求从各行读出的点构成 $R$ 链且起点正确。这棵树在 $B_0$ 有分支，故在 $W$ 不良基。仍用同一良序树论证，得到 $W$ 的分支及所要的链。此处没有断言任意较长的树上外部分支也有同样的绝对性。
