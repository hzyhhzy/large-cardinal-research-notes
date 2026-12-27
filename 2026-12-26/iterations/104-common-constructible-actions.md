# 同一个高序数映射在许多相对构造模型上的初等性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [103](103-high-ordinal-equalizer.md)，$B:M\to L(R_\omega)$，$I_0=q_0 B$，$d=B^{-1}I_0$ 先按序数理解，记

$$
                 \delta=\operatorname{crit}d,\qquad \nu<\delta<\Theta .
$$

在此篇中 $S$ 可为 $M$ 内任意 $X$ 的子集，$D_S$ 为相对构造模型 $L(V_\lambda,S)$，将 $V_\lambda,S$ 及各个成员都放进传递底集。$S$ 不必是之前的稀疏底集。若写 $\theta_S^M$，指 $M$ 中不是 $S^{<\omega}$ 的部分满射像的最小序数。

## 1. 只检查一个位置

以下条件等价。

$$
 \begin{array}{rl}
    \text{(a)}& J(S)=U_0(S),\\
    \text{(b)}& J(S)\subseteq B(i_0),\\
    \text{(c)}& I_0(S)\subseteq B(x_j) \text{ 对某个 }j,\\
    \text{(d)}& I_0(S)\subseteq B(x_j) \text{ 对所有 }j,\\
    \text{(e)}& I_0(S)\subseteq R_\omega,\\
    \text{(f)}& I_0(S)=B(S).
 \end{array}                                                       \tag{1}
$$

$B(i_0),B(x_j)$ 中的 $B$ 是给低图取有界种子底集，$B(S)$ 则表示整张高层映射的像。

事实上由 $E_0 U_0=J$ 和 $E_0$ 逐点固定 $B(i_0)$，

$$
                 U_0(S)=J(S)\cap B(i_0).
$$

同理由 $q_0$ 逐点固定 $R_\omega$ 得 $B(S)=I_0(S)\cap R_\omega$。故 (a) 与 (b) 等价，(e) 与 (f) 等价。对每个 $j$，

$$
 \begin{aligned}
        I_0(S)\subseteq B(x_j)
           &\iff J^{\circ(j+1)}(S)\subseteq B(i_j)\\
           &\iff J(S)\subseteq B(i_0).
 \end{aligned}
$$

先沿 $I_{j+1}$ 反映，用 $I_{j+1}(i_j)=x_j$，再沿 $J^{\circ j}$ 反映。最后用 [58](58-exact-bounded-intersection.md) 的 $R_\omega=\bigcap_j B(x_j)$ 即得 (1)。

另一个等价条件是对每个 $t\in J(S)$，由 $J$ 及 $t$ 导出的 $S$ 上的超滤子集中于 $M$ 中大小小于 $\lambda$ 的集合。由 (b) 写 $t=J(f)(c)$，$c\in V_\lambda$，将坏输入改为 $S$ 的任一元素。取 $\eta<\lambda$ 使 $c\in V_{J(\eta)}$，则超滤子集中于 $f[V_\eta]$。反向用小集合的枚举即可。空集情况自动成立。

## 2. 对 $S$ 的全部关系都有效的界

若 (1) 成立，则

$$
                           \theta_S^M\le\delta .                 \tag{2}
$$

事实上对每个 $A\subseteq S^{<\omega}\times S^{<\omega}$ 属 $M$，有 $B(A)=I_0(A)$，因为 $q_0$ 逐点固定 $B(S)=I_0(S)$ 的各个成员，以及这些成员的有限元组。令 $A$ 是任意部分预良序，序型为 $\alpha$。两个模型对它们共同的像计算同一个序型，于是 $B(\alpha)=I_0(\alpha)$，给出 $d(\alpha)=\alpha$。由于所有 $\alpha<\theta_S^M$ 都有这样的表示，首个移动点必不小于 $\theta_S^M$。

同一证明适用于将 $S$ 添上 $V_\lambda$ 及有限多个 $X$ 成员后所得的底集，因为 $B(V_\lambda)=I_0(V_\lambda)=Y$，而 $B$ 和 $I_0$ 在 $X$ 的各成员上一致。特别地，不可能在 $M$ 中有从这些参数的有限元组到整个 $X$ 的部分满射。

## 3. 跨越全部序数的初等自映射

把 $d$ 延长到所有序数。事实上 [Schlutzenberg 定理 4.2 证明中的 Claim 8](https://arxiv.org/pdf/2006.01077#page=22) 对每个 $z\in I_0[M]$ 都给出 $J(z)=z$。因此 $I_0[\mathrm{Ord}]$ 上的序数都被 $U_0$ 固定。103 §1 的等式

$$
                       B[\mathrm{Ord}]=\operatorname{Fix}(U_0)
                                         \cap\mathrm{Ord}
$$

同样有效。可将那里取像的 $B|\Theta$ 换成足够长的 $B|\beta$，其中 $\beta>\xi$。$B(B|\beta)$ 是 $\mathcal L_0$ 内部同一定义的类映射限制到 $B(\beta)$，由 64 式 (3) 在给定序数 $\xi$ 上的值正是 $l_m(\xi)$ 的最终值。故若 $U_0(\xi)=\xi$，由 $B(B|\beta)(\xi)=B(\xi)$ 反读得 $\xi\in B[\mathrm{Ord}]$。由此 $d$ 在所有序数上定义。

若 (1) 成立，则 $I_0$ 和 $B$ 将 $D_S$ 送到同一个类

$$
                         L(Y,I_0(S)).
$$

它在两个目标中的构造完全一致，因为底集相同，并且都是含全部序数的传递模型。每个 $z\in D_S$ 都能由底集、有限多个成员及有限序数参数给出定义。$I_0$ 送来的每个参数都在 $B$ 对应参数的值域内，序数使用 $d$，底集和成员直接用原参数。故

$$
           d_S=B^{-1} I_0:D_S\to D_S                             \tag{3}
$$

是初等自映射，在序数上为同一张 $d$，逐点固定 $V_\lambda$ 和 $S$，也固定这两个集合本身。这里 $B^{-1}$ 只用在已核对的逐点像上。对不同的 $S$，这些图在共域的输入上一致，因为全都用相同的 $I_0$ 和相同的 $B$ 反读。

因此，若 $Z$ 是 $D_S$ 的上述传递底集，则

$$
                      \Theta_{Z^{<\omega}}^{D_S}<\delta .         \tag{4}
$$

确实由 (2) 和 §2 末段先得非严格界，而此满射界本身在 $D_S$ 中由 $Z$ 定义，必由 $d_S$ 固定。若取任意一个 $z\in X$，$S=\{z\}$，条件自动满足。所以所有 $L(V_\lambda,z)$ 上都有序数作用相同的初等自映射，具有同一个临界点 $\delta$。没有得到整个 $M$ 上逐点固定 $X$ 的初等自映射，因为 $B(X)=R_\omega\ne X_*=I_0(X)$。

## 4. 低图的阻碍

设 $S$ 在 $J$ 下作为集合固定，且有 $z\in S$，可由 $z$ 和 $B(i_0)$ 中的参数在 $X$ 上一阶单值反读 $i_0$。则 (1) 必失败，否则 $z\in J(S)\subseteq B(i_0)$，于是 $i_0\in B(i_0)$，违反 [57 式 (2)](57-i1-bounded-ultrapower.md)。

例如取 [主 10](../main/10-canonical-transfer.md) 的原稿假设和其中的上层底集 $S$，它由 $\lambda$ 和固定定义产生，$J(S)=S$。其成员中有编码 $J|W$ 的低图，由此可读出 $i_0|\lambda$，因为 $W$ 传递且含 $\lambda$ 以下全部序数。在 $B(i_0)\prec X$ 内取一张双射 $p:\lambda\to V_\lambda$ 的平坦码。另一张码 $i_0^+(p)$ 属于 $B(i_0)$，因为它就在低图的普通值域里。于是

$$
                 i_0=i_0^+(p)\circ(i_0|\lambda)\circ p^{-1}
$$

给出所需反读，编码的有界运算在两个结构中一致。故对这个 $S$，(1) 失败。本稿的 (4) 并未判定该底集在 [主 14](../main/14-base-gap.md) 中的严格界。
