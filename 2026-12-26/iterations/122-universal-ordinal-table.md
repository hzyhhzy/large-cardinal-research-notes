# 一张序数可定义表同时恢复所有有界种子外层

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用 [121](121-fixed-regular-table.md)。置

$$
                  T=e|\lambda,\qquad
                          \sup\operatorname{ran}T=\beta_\infty .
$$

这是在 $M$ 中单由 $\lambda$ 定义的序数表，因此 $T\in\operatorname{HOD}^M$。它在 $P$ 中亦由 $e^P|\lambda$ 给出。对于有界种子目标，有

$$
   M=L(B(v),T)\quad(v\text{ 为任意 I1 低图}),\qquad
       M=L(K[F],T)\quad(F\subseteq\omega\text{ 有限}).           \tag{1}
$$

此处 $B(v)=[v^+[X]]_{V_\lambda}$，$K[F]$ 见 [97](97-finite-coordinate-maps.md)。特别

$$
                        M=L(R_\omega,T).
$$

同一张表在上述任一真内模型中都不存在，虽然每个严格较短的初段都在其中。

## 1. 序数作用

令 $b:M\to W$ 为 $b_v$ 或 $\ell_F$，写 $Z=b(V_\lambda)$，$C=b(X)$。目标 $W=L(C)$。在 $L(C,T)$ 中用内模型 $L(C)$ 计算 $e^W$，参数是 $b(\lambda)$，即 $C$ 的底层高度。由 121 式 (3)，在两种情形下都得到

$$
                       b|\lambda=(e^W)^{-1}\circ T.              \tag{2}
$$

这里序数表本身的像一般不是原序数表，恰是比较两张枚举读出低图。无须预先知道 $v$，也无须预先知道 $F$。

对于每个 $\alpha<\lambda$，$b|\alpha$ 已经在 $W$。当 $b=b_v$ 时这是 $V_\lambda$ 的元素。当 $b=\ell_F$ 时，$b|\alpha=\tau_F|\alpha$ 属于 $Y=V_{\lambda_*}^P$。具体地 $\tau_F(\alpha)<\lambda_*$，而该图属于 $P$ 可如下看。在 $M$ 中它由到 $P$ 的低图在有界段上的限制给出。对 $\tau_F=I_r\Pi_a$，$\Pi_a|\alpha$ 属于 $V_\lambda$，$I_r$ 在 $\Pi_a(\alpha)$ 以下的限制为 $P$ 中的有限复合加上足够晚的恒等尾部，见 [03](03-prikry-presentation.md)。故 $b|\alpha\in Y\subset W$。因此 $T|\alpha$ 由 (2) 的反向计算属于 $W$。

## 2. 恢复整个原模型

在 $W$ 中取一个 $\lambda\to V_\lambda$ 的双射 $c$。第一种情形下这由 $W$ 自身的低层枚举给出，第二种情形直接在 $Y$ 中取，因 $\lambda$ 在 $P$ 中不可达。也可以在第二种情形把 $V_\lambda$ 和这里的 $c$ 理解成 $Y$ 中对应的秩段及其枚举，和原模型相同。

像 $b(c)$ 是 $W$ 的一个成员。因而 $L(C,T)$ 含有

$$
                  u=b|V_\lambda=b(c)\circ(b|\lambda)\circ c^{-1}.
$$

这里只要求存在合适的参数 $b(c)$。如果要从 $C,T$ 直接定义 $X$，可遍历 $W$ 中所有合适类型的双射对 $c,c'$，取同一式子的结果。对某一个正确的 $u$，有

$$
                          X=\{u^{-1}[z]:z\in C\}.
$$

一边因为 $b(x)\in C$ 且 $u^{-1}[b(x)]=x$。另一边因为全部运算都在 $M$ 内，结果是 $V_\lambda$ 的子集。故遍历所有双射对也不会多收。这证明 (1)，并且证明 $T$ 不能属于这些目标中的任何真内模型。

## 3. 和任意稀疏基底合并

每个无限 $A\subseteq\omega$ 都有

$$
                           e^{M_A}|\lambda=T .
$$

在稀疏系统中重做 121 式 (6) 即可，首次极限仍是 $P$。因此

$$
          L(B(v),X_A)=M,\qquad L(K[F],X_A)=M                 \tag{3}
$$

对任意 $v$ 和有限 $F$ 成立。更一般地，式 (1) 中的 $T$ 可以换成任意含有它的共同内模型提供的参数。若 $M_A\ne M$，任何上述底集 $C$ 都不能作为一个集合属于 $M_A$。

这里“属于”必须与逐点包含区分。例如取 [89](89-sparse-bounded-bases.md) 的 $v=t_A$，有 $B(v)=S_A\subseteq X_A$，但 $A$ 余无限时 $S_A\notin M_A$。
