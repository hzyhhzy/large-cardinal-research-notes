# 与种子测度交换的超滤子属于纯模型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [13](13-trace-extensions.md)、[14](14-prikry-commutation.md) 的两模型判据以及 [71](71-shifted-measures.md) 的两段首次极限。写

$$
       H=L_\Theta(X)^M,\qquad H_*=L_\Theta(X_*)^P,\qquad
                      q=\widehat k:G\to G_1 .
$$

本稿讨论的底集 $T\in P$ 要求在 $P$ 中有一个从 $X_*$ 到它的满射。$P,G$ 对 $T$ 的全部子集一致，理由是可以沿满射拉回。

**定理。** 若 $U\in G$ 是 $T$ 上可数完备超滤子且与 $Q$ 交换，则

$$
                                U\in P .                          \tag{1}
$$

这里 $U$ 作为一个集合下降一层。单凭 $P,G$ 对 $T$ 的子集一致，不能推出每个在 $G$ 取到的子集族都属于 $P$。比如 $Q$ 自身是 $G$ 中定义的种子测度，不能用 (1)，因它不与自己交换。

## 1　全部根的值域交，允许高参数

对任意 $r$ 有

$$
                   \bigcap_{i\ge r}v_i[H_*]=I_r[H].              \tag{2}
$$

这用 [主 30 §1](../main/30-ordinal-support.md) 的有限交和 [59 式 (1)](59-commuting-quotients.md)，不涉及 59 中尚未解决的单个位置检验。有限交公式

$$
             \bigcap_{i\in F}v_i[H_*]=g_F[H_*]
$$

照主 30 使用 $v_j\cdot v_i=k\cdot v_i$ 对 $i<j$ 成立及 [迭代 17 式 (1)](../iterations/17-ordinal-root-test.md) 的等化子，那里逐项计算只需参数属于 $H_*$。若某点有 $P$ 中的原像，则该原像也在 $H_*$，因为各图保持 $X_*,\Theta$。

对左边一点 $u$ 取 $n>r$，使 $u\in I_n[H]$。于是 $J_n(u)=u$。写 $u=g_{[r,n)}(v)$，对等式施 [主 26](../main/26-independent-roots.md) 的 $h_n$。各个根的下标都小于 $n$，故被它固定。因 $h_n|M=J_n$，单射性给 $J_n(v)=v$。由 59 式 (1)，$v=I_n(w)$ 对某个 $w\in H$ 成立。故 $u=I_r(w)$。反向由逐步复合立得。这就证明 (2)。

## 2　一次外部延拓集中了哪一部分

先设 $T=L_\beta(X_*)$，$\beta<\Theta$，并固定 $H_*$ 中的满射 $\pi:X_*\to T$。若 $T,\pi$ 均属于 $I_r[H]$，且 $U\in\mathscr R_r=\widehat I_r[N_r]$，则由 14 得到的 $M$ 中唯一可数完备延拓 $\bar U$ 满足

$$
                        T\cap I_r[H]\in\bar U .                    \tag{3}
$$

这里可选取充分大的 $r$，在第 3 节的特定应用中则须使用 $r=0$。

在 $G$ 中对 $z\in Z$ 取

$$
               D(z)=T\cap\{k(\pi)(z^+(x)):x\in X_*\}.
$$

对于每个 $i\ge r$，有 $v_i(\pi)=k(\pi)$，因为 $\pi$ 在 $I_i$ 值域中。又 $T\subseteq v_i(T)=k(T)$，故 $D(x_i)=T\cap v_i[H_*]$。在种子 $a=k|W$ 处，

$$
         q(D)(a)=q(T)\cap q(k(\pi))[k[X_*]]
                            =q(T)\cap q[k(T)]=q[T].
$$

最后一步用 $T\subseteq k(T)$。由 14 §2 的判据，$q[T]\in q(U)$。所以 $\{z:D(z)\in U\}\in Q$，此集合在 $\mathscr R_r$ 中，因 $T,\pi,U,k|H_*$ 都在其中。于是每个 $i\ge r$ 均有 $D(x_i)\in U$，用 71 式 (1)。这些集合在 $M$ 内组成可数列，用 $\bar U$ 的可数完备性和 (2) 即得 (3)。

一般 $T\in I_r[H]$ 可先包含在 $I_r$ 值域内的某个这种层中，并在该值域内取所需满射。具体地在 $I_r$ 下方取覆盖原像的有界层，再取从 $X$ 到此层的满射，存在性见 [59 §2](59-commuting-quotients.md) 的同一编码。把 $U$ 沿包含映射推前，仍在 $\mathscr R_r$ 内并与 $Q$ 交换。用可数完备延拓的唯一性，(3) 对原 $T$ 仍成立。

## 3　再走一段极限

先假定 $T\in H_*$。写 $s=q_{0,\omega}:G\to G_\omega$。按 71 的下一段表示，

$$
                      P=G_\omega[\vec t].
$$

在该段，原稿的 $M,P,G$ 分别换成 $P,P_\omega,G_\omega$，相应测度为 $Q_\omega=s(Q)$。因此 $s(U)$ 与 $Q_\omega$ 交换，在 $P$ 中有唯一可数完备延拓 $U'$。对这一段的 $s(T),s(U)$ 用第 2 节，因它们来自初始的完整极限图，取 $r=0$。得到

$$
                   s[T]=s(T)\cap s[H_*]\in U'.                  \tag{4}
$$

所用的下一段有限和极限图公式以及 13、14 的延拓结论，可以把原始内部陈述沿 $\widehat I_0$ 搬运。这里 $s(U)$ 是 $G_\omega$ 的集合，未预设 $U$ 本身在 $P$。

另一方面 $s|T\in P$。取给定的满射 $\pi:X_*\to T$，由 $s(\pi),s|X_*\in P$ 以及

$$
                      s(\pi(x))=s(\pi)(s(x))
$$

即可读出。前一参数在 $G_\omega$ 中，后一参数由 [主 22 §2](../main/22-intersection.md) 在下一段的计算得到。对 $A\subseteq T,\ A\in P$，现在有

$$
                A\in U\iff s(A)\in s(U)
                       \iff s(A)\in U'\iff s[A]\in U'.
$$

末式用 (4)。最后一个测试只需要 $P$ 中的 $U',s|T$，足以重建 $U$ 的全部成员，证明 (1)。

对任意所给的 $T$，用满射 $\pi:X_*\to T$ 的纤维作为新底集 $T_0$。等价关系可以编码为 $X_*$ 的子集，属于 $H_*$，故全体等价类的集合 $T_0$ 也在 $H_*$ 中，参见 59 §3。将 $U$ 沿 $P$ 中的双射搬到 $T_0$，与 $Q$ 的交换性保持，由已证部分得新滤子在 $P$，再沿双射搬回即得一般结论。

因此 [94](94-one-factor-equivalence.md) 中若有非主的交换推前，按等价类正规化后其目标、投影函数和所得超滤子三个参数都能放在 $P$ 中。原始 $Q$ 仍在扩张内使用。这里没有从 $U\in P$ 推出 $U$ 为主。
