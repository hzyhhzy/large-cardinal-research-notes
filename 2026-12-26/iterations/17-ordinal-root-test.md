# 活动在首次极限基底上的平方根与序数值域

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [15](15-finite-lifts-and-forcing.md) 及 [25](../main/25-mixed-ultrapowers.md) 至 [28](../main/28-finite-support.md)。$H_*=L_\Theta(X_*)^P$，$k:P\to P$ 为首次极限的后继映射。$F\subset\omega$ 有限时用 $O_F=G[\vec v_F]$，其中 $O_\emptyset=G=P[k]$。与 28 的 $O_r$ 对照，本文 $O_{[0,r)}$ 才是那里的 $O_r$。对任意 $A\subseteq\omega$ 用 $D_A=M[\vec v_A]$。

见证均指 $N$ 内 $H_*$ 上有低码在 $X_*$ 的真提升，临界列上确界为 $\lambda_*$。用作参数取在 $H_*$ 上的图，在 $P$ 上比较用其适当延拓。称 $w$ 为根若 $w\cdot w=k$，点号指应用。此时 $\operatorname{crit}(w)<\lambda$ 且 $w(\operatorname{crit}(w))=\lambda$。

## 1. 双重超幂的等化子

令 $u$ 为任意见证，$u_1=u\cdot u$，则

$$
        \{z\in P:u(z)=u_1(z)\}=\operatorname{ran}u .
        \tag{1}
$$

在 $P[u]$ 中令 $a=u|V_{\lambda_*}^P$、$\mu=\mu_u$。扩展的超幂 $\widehat u:P[u]\to P[u_1]$ 把 $\mu$ 送到 $\mu_{u_1}$，$u(a)$ 是 $u_1$ 所用的种子。任意 $z\in P$ 有 $z=u(f)(a)$，其中 $f:X_*\to P$ 属于 $P$。若两者在 $z$ 处相同，则

$$
     u_1(u(f))(u(a))=u(u(f))(u(a))=u(z)=u_1(z).
$$

所以 $u(f)^{-1}[\{z\}]\in\mu_{u_1}$。这表明 $u(f)$ 对 $\mu_{u_1}$ 几乎常值，沿 $\widehat u$ 反推，$f$ 对 $\mu$ 几乎常值。故 $z\in\operatorname{ran}u$。反向直接用 $u_1\circ u=u\circ u$。

这里使用 [Schlutzenberg 命题 3.5、定理 4.4](https://arxiv.org/pdf/2006.01077)。在 $P$ 上用 25 的混合计算也可直接由 28 的 $N\to O_{[0,r)}$ 搬运，取 $r$ 足够大容纳所比较的全部有限个见证。

## 2. 有限复合的目标

令 $F=\{a_0<\cdots<a_{t-1}\}$，取

$$
         g_F=v_{a_0}\circ\cdots\circ v_{a_{t-1}},\qquad
         g_\emptyset=\operatorname{id}_P.
$$

存在 $O_F$ 内可由参数定义的初等映射 $q_F:O_F\to G$，在 $P$ 上限制为 $g_F$。

事实上 $b=\max F$ 时，先以 $v_b$ 对 $O_F$ 作混合超幂。它把 $v_b$ 送到 $k$，把每个 $i<b$ 的 $v_i$ 送到 $k\cdot v_i$。后一式只需检查低图，因为 $x_i\in I_b[X]$，且

$$
 v_b(I_b(z))=I_b(J_b(z))=k(I_b(z)).
$$

第一步也可用 $I_b=I_{b+1}\circ J_b$ 及 $v_b\circ I_{b+1}=I_b$ 计算。由 $k$ 和 $k\cdot v_i$ 经 $(k\cdot v_i)\circ k=k\circ v_i$ 可重建 $v_i$。故目标正是 $O_{F\setminus\{b\}}$。迭代即得。此处 $O_F$ 本身可由一个有限复合生成，见 15 §1。

## 3. 一个完整的序数判据

对 $N$ 中任意根 $w$ 和任意有限 $F$，以下等价。

1. $w\in O_F$。
2. $g_F\,''\Theta\subseteq w\,''\Theta$。
3. 对所有 $\xi<\Theta$ 有 $w(\xi)\le g_F(\xi)$。
4. $O_F$ 中有一个 $\Theta\to\Theta$ 的函数逐点支配 $w|\Theta$。

证 1 推 2。令 $G_1=P[k\cdot k]$。在 $O_F$ 中比较两条参数可定义的初等映射，目标同为 $G_1$。

* 先作 $q_F$，再用 $k$ 对 $G$ 的扩展超幂。在 $P$ 上是 $k\circ g_F$。
* 先在 $O_F$ 作 $\widehat w$ 的混合超幂，随后在其目标内作 $q_F$ 的像。目标是 $P[w\cdot k]=G_1$，因为 $w\cdot k=w\cdot(w\cdot w)=(w\cdot w)\cdot(w\cdot w)$。该复合在 $P$ 上是 $w\circ g_F$，由初等性在 $w(z)$ 上计算即可。

依 [Woodin 的可定义嵌入唯一性，Goldberg 定理 3.4](https://math.berkeley.edu/~goldberg/Papers/UniquenessOfElementaryEmbeddings.pdf#page=6)，两者在序数上一致。这里使用的最小分歧证明只需 ZF。固定这类复合的公式，若有反例，找出存在两个参数给出同目标嵌入而在其上分歧的最小序数。合法性可用对相关集合图和内部超幂的统一检验，也可用共尾 $\Delta_0$ 初等映射。最小序数不需参数定义，故在共同目标的像只有一个。特别未用任意外在嵌入的唯一性。

由 $w(g_F(\xi))=k(g_F(\xi))$ 和 (1)，$g_F(\xi)$ 在 $w$ 的值域。序数原像仍为序数且小于 $\Theta$，得 2。

2 推 3 因两者严格递增。3 推 4 因 $g_F|\Theta\in O_F$。若有 4，在 $O_F$ 中取支配函数的可数共尾度极限闭点。这些点共尾于 $\Theta$，且在 $P$ 中也有可数共尾度，故被 $w$ 固定。用下一好层和 $w$ 的低图即在 $O_F$ 恢复 $w$，得 1。

因此 $G$ 中无根。单个 $O_{\{b\}}$ 中所有根的临界点均不小于 $\kappa_b$。对任意两根 $u,v$，由同一方法

$$
                u\in P[v]\quad\Longleftrightarrow\quad
                     v\,''\Theta\subseteq u\,''\Theta.
                     \tag{2}
$$

若两者生成同一个模型，则在序数上相同。这里未断言低图一定相同。

## 4. 精细化有限支撑

设任意见证 $w$（不必为根）的低码 $y\in I_r[X]$，且 $w\in D_A$。则

$$
                          w\in O_{A\cap r}.
                  \tag{3}
$$

这是 28 §2 在 $D_{(A\cap r)\cup[r,\omega)}$ 上的版本。为核对目标，取 28 的 $H_r:N\to O_{[0,r)}$，作用于生成 $M$、$J_r$ 和所有 $v_i$（$i\in A\cap r$）的模型。$M$ 的像为 $P$，$J_r$ 的像为 $k$。对 $i<r$，有

$$
                H_r(v_i)=\bigcup_{\gamma<\Theta}s(v_i|L_\gamma(X_*)^P).
$$

事实上 $v_i$ 沿从 $r$ 起的每一步 $h_b$ 都固定，每个有界限制在 $P$ 中且从某一步起固定，极限作用于这限制就是 $s$。这些层的像共尾于 $\Theta$，所以并集确是整图。因 $s|H_*\in G$，且相应限制图可在 $H_*$ 中编码，右侧在 $O_{\{i\}}$ 中。也可直接在 $G$ 用其内部迭代计算 $s$ 作用于这些 $P$ 参数的值。

故 $H_r(w)\in O_{A\cap r}$。用 28 §2 的 $s$ 逆读便有 (3)。反向由包含关系平凡。对任一固定根，哪怕 $A$ 为无限集，问题也因而降为第 3 节中的有限序数值域比较。
