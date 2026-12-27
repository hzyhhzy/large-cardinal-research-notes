# 交换、矩形与旧的大集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [14](14-prikry-commutation.md) 和 [16](16-unchanged-powersets.md)。对 $G$ 中 $Y$ 上的可数完备超滤子 $v$，把 $Z\times Y$ 上所有 $D\times A$（$D\in Q,\ A\in v$）生成的滤子记为 $Q\times v$。这和在 $Z\times Y$ 上施两个不同次序的 Fubini 量词是三个定义。本文的所有矩形判定都在 $G$ 中。

## 1　何时每个新大集都包含旧大集

**定理。** 以下条件等价，$Y\in G$ 没有秩限制。

1. $Q\times v$ 是超滤子。
2. 在 $M$ 中，对每个序列 $(C_n:n<\omega)\in{}^\omega v$，有 $A\in v$ 满足 $A\subseteq\bigcap_{n<\omega}C_n$。
3. $v$ 在 $M$ 中有可数完备延拓 $\bar v$，且 $\bar v$ 的每个成员都包含某个 $v$ 的成员。

在第 2 条中既要求交非空，又要求能在 $G$ 中找到一个大集包含于交。只要求前者等价于 Fubini 交换，见 [14](14-prikry-commutation.md)。

**证明。** 第 3 条推出第 2 条。第 2 条给出第 3 条的延拓由 [13 §1](13-trace-extensions.md) 得到。任取延拓大集 $B$，在 $M$ 取逐点最终等于 $B$ 的旧集列 $B_n$。删去有限项后所有 $B_n$ 都在 $v$ 中。它们的交包含一个 $v$ 成员且包含于 $B$，故第 3 条成立。

第 2 条推出第 1 条。每个 $F:Z\to v$ 属 $G$ 时取 $A\in v$ 包含于全部 $F(x_n)$。按准确尾判据有

$$
                   \{z\in Z:A\subseteq F(z)\}\in Q .
$$

因此凡按先 $Q$ 后 $v$ 的量词顺序为真的关系，都含大矩形。例外行改成 $Y$，最后把矩形第一边与有效行集相交即可。故矩形滤子等于这个 Fubini 积。

为证明第 1 条推出第 2 条，先在 $G$ 中对每个有限 $m$ 证明

$$
      F:Z^m\to v\quad\Longrightarrow\quad
               \exists A\in v\ (Q^m t)\quad A\subseteq F(t),        \tag{1}
$$

其中 $Q^m$ 是从左到右的量词积。$m=0$ 显然，$m=1$ 由第 1 条。归纳步中，对每个第一坐标 $z$ 可取一个 $A_z\in v$ 满足余下 $m$ 个坐标的断言。只需对 $Q$ 几乎所有 $z$ 同时取到这样的 $A_z$。这由一步超幂的 Łoś 性质得到，见 [Schlutzenberg，Theorem 4.4 的证明](https://arxiv.org/pdf/2006.01077#page=26)。具体地，在像模型对种子 $a$ 取一个见证，用 $q(h)(a)$ 表示，就得到 $Q$ 几乎处处成功的 $h$。例外位置填 $Y$。对 $h$ 用 $m=1$ 的断言，即得 (1)。这一步不能只由逐个 $z$ 的存在直接作选择。

再用 [14 §3](14-prikry-commutation.md) 的名字论证。对强迫一列成员属于 $v$ 的条件 $(r,B)$，令 $F(t)$ 为所有以 $t$ 为前缀、加强 $(r,B)$ 的条件决定的各坐标值之交。这里以 $t$ 为前缀指其 stem **恰等于** $t$。同 stem 相容且 $v$ 可数完备，所以 $F(t)\in v$。对任意加强 $(u,B')$，把 (1) 用于各个 $t\mapsto F(u^\frown t)$。在 $G$ 中用 DC 的可数选择取见证并相交，得同一个 $A\in v$，满足

$$
             \forall m<\omega\ \ (Q^m t)\quad A\subseteq F(u^\frown t).
$$

14 §3 的同质化给出 $D\in Q$，使所有由 $D$ 成员组成的合法有限序列都满足右边。于是 $(u,B'\cap D)$ 强迫每个坐标都包含 $A$。由稠密性得第 2 条。证毕。

## 2　有界底集上的具体判据

设 $q[Y]\in G_1$。例如 $G$ 内有 $p:X_*\twoheadrightarrow Y$ 时成立，因为

$$
                    q[Y]=q(p)[\operatorname{ran}(a^+)]
$$

并且 $\operatorname{ran}(a^+)=q[X_*]$ 可在 $G_1$ 由低秩种子计算。这包括 $0<\delta<\theta$ 的任何序数底集。

**命题。** 在这个条件下，任意超滤子 $v$（可不完备）满足

$$
 \begin{aligned}
      Q\text{ 与 }v\text{ 交换}
          &\iff q[Y]\in q(v),\\
      Q\times v\text{ 是超滤子}
          &\iff \exists A\in v\quad q(A)=q[A].
 \end{aligned}                                                     \tag{2}
$$

第一行由 14 §2 的种子检验，未用 $v$ 的完备性。第二行正向取 $H:Z\to\mathcal P^G(Y)$ 满足

$$
                            q(H)(a)=q[Y].
$$

关系 $R(z,y)\iff y\in H(z)$ 的每一竖列都属于 $Q$。若矩形滤子为超滤子，则 $R$ 包含大矩形 $D\times A$。代入种子得 $q(A)\subseteq q[Y]$，于是 $q(A)=q[A]$。反向若有这样的 $A$，按 $v$ 先判定哪些 $y$ 有 $Q$ 大竖列。对这些 $y$ 中在 $A$ 的部分，用 [16 定理 1](16-unchanged-powersets.md) 的指标完备性得共同 $Q$ 大集，即可得到大矩形。对补关系同理。

由 [16 定理 2](16-unchanged-powersets.md)，第二行也等价于 $v$ 集中于某个外部大小小于 $\lambda$ 的旧子集。在序数底集上，这就是集中于某个序型小于 $\lambda$ 的集合。

## 3　同时适用于所有可数完备延拓的见证

仍设 $q[Y]\in G_1$，固定上面的 $H$。在 $M$ 令

$$
            F_n=H(x_n),\qquad C_m=\bigcap_{n\ge m} F_n .
$$

则 $C_m$ 递增且并为 $Y$。对每个 $A\in\mathcal P^G(Y)$，

$$
        \exists m\ A\subseteq C_m
          \iff q(A)\subseteq q[Y]
          \iff q(A)=q[A]
          \iff |A|^V<\lambda.                                       \tag{3}
$$

第一个等价就是对 $\{z:A\subseteq H(z)\}$ 用准确尾判据，最后一步用 16 定理 2。单点给出并为 $Y$。若 $A$ 不合条件，则对充分大的每个 $n$，都有 $A\not\subseteq F_n$。

对每个 $v\in G$ 中在 $M$ 仍有可数完备延拓的超滤子，由 (2) 第一行得 $q(H)(a)\in q(v)$。于是最终 $F_n\in v$，故最终 $C_m\in\bar v$。这一列集合的构造不依赖 $v$。由 (3) 可见，对所有不集中在旧小集上的这类超滤子，最终 $C_m$ 都是**不含任何旧大集的新大集**。在 $\delta<\theta$ 的序数底集上，由 [13 §2](13-trace-extensions.md) 可对 $M$ 的每一个可数完备超滤子这样取迹检验。

## 4　一个可数完备的分离例子

在起点 $N=M[J]$ 里写 $q_0=\widehat J$，$c=\operatorname{crit}(J)<\lambda$，初始种子超滤子 $Q_0$ 以整个 $X$ 作底集。第 2 节的种子论证原样成立，序数支撑的界换为 $c$。

取 $\tau=(\lambda^+)^M<\theta$。对确定性底集，用 [08](08-successor-measure.md) 和 [11 §2](11-intermediate-ordinals.md) 取 $M$ 内的 $\tau$-完备正规非主超滤子 $v$，含全部 club 和 $E^\tau_\omega$。对原始底集也可用同一证明，令 $W=V_\lambda$，将 [08 §1](08-successor-measure.md) 所用小覆盖替换为外部短列的直接平编码。此时 $\tau$ 的外部正确性也直接由 $X$ 编码 $\lambda$ 上的良序得到。$N$ 与 $M$ 的 $\mathcal P(X)$ 相同，故 $v$ 在 $N$ 仍是这样的超滤子。有关 $\tau$ 的子集、短列、回落函数及可数共尾列都可借一个固定的 $X\twoheadrightarrow\tau$ 编码。

有 $q_0(\tau)=\tau$。$q_0|\tau$ 的图已在 $M$，由 $J|X\in M$ 和一个到 $\tau$ 的满射及其像计算。因而这个图也在 $N_1=M[J_1]$。在 $N_1$ 中，$q_0|\tau$ 的极限闭点组成 club，交 $E^\tau_\omega$ 后属于 $q_0(v)$。交中的每一点是 $q_0$ 的不动点，因为有可数共尾列且 $q_0$ 固定 $\omega$。这里可数共尾列也在 $N$ 中。于是

$$
                  q_0[\tau]\in q_0(v).
$$

故 $Q_0$ 和 $v$ 交换。可是 $v$ 不集中在任何序型小于 $c$ 的集合上，所以 $Q_0\times v$ 不是超滤子。两个因子都可数完备。对上述确定性底集，例子所在的 $N$ 还满足 $\mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}$。

这个分离发生在无选择模型中，其中一个因子的底集为 $X$。关于选择公理下两种条件的关系，可对照 [Goldberg，On products of ultrafilters，Theorem 1.7](https://arxiv.org/pdf/2102.04677#page=2) 在 GCH 下的等价定理。这里未给出两个底集都可良序的反例，也不涉及 ZFC 中等价问题的解答。
