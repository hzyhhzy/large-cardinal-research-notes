# 只固定首次极限的底集就足够排除稀疏提升

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [主 35](../main/35-no-sparse-lifts.md)、[极限模型 20](../limit-models/20-regularity-recovery.md)、[极限模型 24](../limit-models/24-finite-factorization.md)。设 $u\in N$ 是原始 $H=L_\Theta(X)$ 的真见证，临界列共尾于 $\lambda$。涉及 $M=L(X)$ 的作用取其 proper 延拓。以下只假设

$$
                          u(X_*)=X_*.
                          \tag{1}
$$

**结论。** 对每个充分大的 $i$ 有 $u\notin D_{\omega\setminus\{i\}}$。特别若 $u\in D_A$ 则 $A$ 余有限。无需另外假设 $u(k)=k$。

## 1. 三种不同的保持

式 (1) 是**集合的初等像**相同。它给出 $u(P)=P$，这里 $P=L(X_*)$ 是按其生成参数在 $M$ 中重新定义的类。也给出 $u(Y)=Y$，$Y=V_{\lambda_*}^P$，因为 $Y$ 可在 $P$ 中从 $X_*$ 指定。

取 $k$ 的参数为其在 $H_*=L_\Theta(X_*)^P$ 的图，记 $t=u(k)$。这是 $M$ 中同一底集上的真见证，低码为 $u(k|Y)\in X_*$。固定低码将足以推出 $t=k$，由 [主 26](../main/26-independent-roots.md) 的唯一性。本文不要求低码固定。

最后，(1) 没有说 $u$ 逐点固定 $X_*$，也没说 $u[X_*]=X_*$。例如 $\kappa_i$ 等小序数都在 $X_*$，凡充分大的 $\kappa_i$ 均被 $u$ 移动。一个被固定的见证图同样不需要图中的每一个有序对被固定。

设 $G'=u(G)=L(X_*,t)=P[t]$。这指在 $M$ 中用像参数解释的目标类。在混合映射 $\widehat u:N\to M[\widehat u(J)]$ 下，它是从 $\widehat u(J)=u\cdot J$ 作首次极限所得的扩张底。**另从 $u$ 自身作首次极限**得到的 [极限模型 25](../limit-models/25-iterated-comparison.md) 中的 $G_u$ 与这里的 $G'$ 是两种构造。

## 2. 同一个底集给出同一个扩张类

有

$$
                            G'=G .
                            \tag{2}
$$

最短证法用 ad 20 式 (2)。$G=L(X_*,\mathcal R)$，其中 $\mathcal R$ 是 $M$ 在 $\Theta$ 下的无限正则基数表。$u$ 保持 $\lambda,X,\Theta$，故保持该表作为集合。应用 (1) 即得 (2)。

也有独立的强迫证明。$t$ 有低码在 $X_*$，故由 [主 28](../main/28-finite-support.md) 在某个 $O_r$ 内。结合 [15](15-finite-lifts-and-forcing.md) 及 $M\cap O_r=G$，得 $t\in G$。后一个交等式用同一滤子在 $G,O_r$ 上泛型和原子强迫绝对性。也可以用 [06](06-definability-and-shifts.md) 及在 $M$ 中的低码唯一性直接得 $t\in G$。

于是 $P\subseteq G'\subseteq G$，三者的 $\mathcal P(X_*)$ 相同。把 $M=G[\vec x]$ 的表示经 $u$ 搬运，得到 $M=G'[u(\vec x)]$，相应强迫用 $t$ 的种子测度。此处整个 $M$ 作为目标宇宙，未把 $u[M]$ 当作 $M$。15 §2 的证明逐字适用于 $G'\subseteq G$ 和该强迫，因为两边共用 $P$、种子测度、偏序及 $\mathcal P(X_*)$，且 $G$ 中没有 $X_*\to\Theta$ 共尾映射。故同一滤子也在 $G$ 上泛型。若有 $a\in G\setminus G'$，取 $G'$ 名字和滤子中的一个条件，在 $G$ 内强迫该名字等于 $\check a$。可取 $a$ 为最低秩反例，故其元素在 $G'$ 中。该条件对每个有界秩的 $G'$ 元素强迫其是否属于所取名字的原子关系在两模型间绝对，足以在 $G'$ 中恢复 $a$。矛盾。

## 3. 固定序数及统一有限阶段

由 (2)，[主 30](../main/30-ordinal-support.md) 式 (4) 的证明可用。对任意余有限 $E\supseteq A$，若 $u\in D_A$，比较

$$
              q_E:D_E\longrightarrow G,\qquad
              (u|G)\circ q_E:D_E\longrightarrow G .
$$

两个映射都可在 $D_E$ 中由参数定义，因而同作用于序数。故 $u$ 逐点固定 $Y_A=\bigcap_{a\in A}v_a[\Theta]$。特别取 $E=\omega$ 有

$$
                     u(I_0(\alpha))=I_0(\alpha)
                            \quad(\alpha\in\mathrm{Ord}).
                     \tag{3}
$$

这里取 $q_\omega=\widehat I_0$ 在整个类上的定义。同一最小分歧论证适用于每个序数。故所有切点 $\lambda_n=I_0(\kappa_n)$ 均被固定。

再令 $T=M[\widehat u(J)]$，$\bar I=\widehat u(\widehat I_0):T\to G$。有一个统一的 $r$ 使

$$
             \bar I[T]\subseteq\widehat I_r[N_r],\qquad
             \bar I[H]\subseteq I_r[H].
             \tag{4}
$$

这里按 ad 24 §1 计算。取 $b:\lambda\to V_\lambda$ 的双射，$b_0=I_0(b)$。$b_0,u(b_0)$ 的平坦码在 $X_*$，种子 $s_0=\bar I(u|V_\lambda)$ 也在 $X_*$。在某一固定有限阶段的 $\widehat I_r[N_r]$ 内放进这些参数，并且**再放入 $t$**。可行性由 $G$ 是这些值域的递增并。对每个 $c\in X$，

$$
        u(I_0(c))
           =\bigcup_{n<\omega}u(b_0)\!
             \left(b_0^{-1}(I_0(c)\cap V_{\lambda_n}^P)\right),
$$

由 (3) 及切点不变。故所有 $u(I_0(c))$ 同时属于该值域。整个 $\widehat I_0[N]$ 中的值可由 $k$、底集、相应序数及 $I_0[X]$ 参数解码，应用 $u$ 以后只把第一项换成 $t$，从而 $u[\widehat I_0[N]]\subseteq\widehat I_r[N_r]$。最后 $T$ 中任意 $z=\widehat u(F)(u|V_\lambda)$ 满足

$$
                          \bar I(z)=u(\widehat I_0(F))(s_0).
$$

得 (4) 第一式。第二式由 $H$ 及 $H_*$ 的定义和相应 $\Theta$ 计算，$\widehat I_r$ 在 $H$ 上就是 $I_r$。这不要求 ad 24 后面把两个类映射在所有元素上等同的加强。

## 4. 代回主 35

主 35 §1 的值域生成只涉及原始迭代，保持原样。其 §2 由 (3)、(4) 和 $u(Y)=Y$ 计算各 $d_i$ 的切片，同样得到

$$
                E_A=u(E_A)\cap E_{A\cap r},
             \qquad E_A=Y_A\cap\lambda_* .
$$

其 §3 的 $L_i=\widehat u(J_i)$ 是从 $\widehat u(J)$ 开始的逐次移位，故对每个固定的 $G'$ 元素最终固定。式 (2) 使这成为所需的 $G$ 稳定性。对各个 $A_i=\omega\setminus\{i\}$，$i\ge r$，所用有限修正同为 $E_{[0,r)}$。于是充分大的 $i$ 若满足 $u\in D_{A_i}$，必有 $L_i(E_{A_i})=L_{i+1}(E_{A_i})$。看按升序从零开始编号第 $\kappa_i$ 项 $z_i=g_{[0,i)}(\kappa_i)$。它被 $u$ 固定，且 $L_i,L_{i+1}$ 都固定下标 $\kappa_i$，故两者对 $z_i$ 应给相同的值。实际却是 $u(g_{[0,i)}(\kappa_{i+1}))$ 和 $u(g_{[0,i)}(\kappa_i))$，矛盾。

与 [极限模型 26](../limit-models/26-different-grounds.md) 的例 $p=(J_1\cdot J)\circ J$ 相容。该例连 $p(k)=k$ 都有，所以 $p(G)=G$，但 $p$ 不固定 $x_0$，且由它自己出发的 $G_p$ 不含 $x_0$。本文没有把 $p(G)$ 认作 $G_p$。
