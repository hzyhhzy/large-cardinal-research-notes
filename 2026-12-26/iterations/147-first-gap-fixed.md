# 小块判据的失败点在首次极限下不动

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [146](146-first-cover-gap.md) 的 $P(\xi)$。为消除歧义，给模型作标记，写 $P_M(\xi),P_P(\xi)$，底集分别为 $X,X_*$，小的大小界为 $\lambda,\lambda_*$。任一侧的 $P(\xi)$ 随 $\xi$ 向下闭。若 $\delta$ 是 $M$ 中首个失败点，则

$$
           I_m(\delta)=\delta\quad(m<\omega),\qquad
                        k(\delta)=\delta .                          \tag{1}
$$

更一般地，若 $\chi<\Theta$ 满足 $k(\chi)=\chi$，则

$$
                         P_P(\chi)\quad\Longrightarrow\quad
                                      P_M(\chi).                    \tag{2}
$$

## 1. 一次处理可数多张表

以下先在 $P$ 中陈述。设 $D$ 是非空、可良序且大小至多 $\lambda_*$ 的集合，$h_n:X_*\times D\to\chi_n$ 是一列函数，$P_P(\chi_n)$ 均成立。则存在 $C\subseteq X_*$ 使

$$
          |C|>\lambda_*,\qquad
        \forall n<\omega\quad |h_n[C\times D]|\le\lambda_* .         \tag{3}
$$

先在 $M$ 写同一命题，由 [142](142-small-base-classification.md) 及 146 第 2 节，对 $t\mapsto h_n[\{t\}\times D]$ 作融合。各层按 $n$ 取小块即可，每个固定 $n$ 的小块总并大小至多 $\lambda$。所得树及其分支集在 $M$，因整棵树连同各节点所用闭集的树码都可编码为单个 $X$ 成员。也可令 $C$ 为同时满足全部小块条件的点集。若 $\chi_n<\Theta$，整列小块如 146 可在 $M$ 内编码。这里只用各 $\chi_n<\Theta$ 的版本。再沿 $I_0$ 得 (3) 在 $P$ 中的全称形式。因此下文不需要假定外部在 $X_*$ 中某棵闭树上取到的分支自动属于 $P$。

## 2. 由同一前缀决定的值

设在 $M$ 中 $P_M(\xi)$ 失败，$\xi<\Theta$。由 [144 §1](144-wellordered-unions.md) 对一个反例映射的输出序型取大纤维，在该纤维中取 $X$ 的单射像。按每个输出的自然递增枚举，重写为 $X\to{}^\tau\xi$ 的函数，$\tau<\nu$ 固定非零，仍有反例性质。还可要求输出长度为某个 $\rho<\lambda$。事实上把 $\tau$ 分成可数个大小严格小于 $\lambda$ 的块，若对所有这类较短元组都成立，在每个块上作一次第 1 节的融合便能同时控制所有块，矛盾。这里用的是 $M$ 版融合证明，逐块把“这张表在大域上全像小”用于相应短元组的所有连续换元，而无需预设 $P_M(\xi)$。

因为 $Y$ 在 $M$ 中大小为 $\lambda$，可以将 $X_*$ 单射到 $X$，继而得 $M$ 中一张表

$$
                F:X_*\times\rho\to\xi,\qquad
       |A|>\lambda\Longrightarrow |F[A\times\rho]|>\lambda
                 \quad(A\subseteq X_*,\ A\in M).                 \tag{4}
$$

由 [03](03-prikry-presentation.md)，取 $G=P[k]$ 中一个 Prikry 名字 $\dot F$ 在真泛型的值为 $F$，种子测度记 $Q$。取 $m$ 充分大，使 $\rho<\kappa_m$，且 $\dot F,\xi,\rho$ 都在 $\operatorname{ran}\widehat I_m$。$s=\vec x|m$ 也在这个值域中。$Q$、强迫及其参数 $Z$ 都是从标准参数定义的，也在同一值域。以下对 $t\in X_*,i<\rho,n<\omega$，令

$$
                   f_{n,t,i}:Z^n\to\xi+1
$$

把 $u$ 送到由某个 stem 为 $s^\frown u$ 的条件强迫的 $\dot F(t,i)$ 的值，要求该值小于 $\xi$，没有这样的条件时取 $\xi$。同一 stem 的条件相容，故值唯一。用 $G$ 内的强迫关系即可，同时得到所有这些函数组成的整张表。

## 3. 在地面同时压缩所有决定表

用 [极限模型 71 §§1–2](../limit-models/71-shifted-measures.md) 的有限扩展超幂 $q_{0,n}:G\to G_n$ 及有限标准种子 $\vec t^{\,n}$。令

$$
   h_n(t,i)=q_{0,n}(f_{n,t,i})(\vec t^{\,n})
                                  < k^{\circ n}(\xi)+1.             \tag{5}
$$

$n=0$ 时按空元组求值。有限种子判据给

$$
      h_n(t,i)= h_n(t',i')
         \iff \{u:f_{n,t,i}(u)=f_{n,t',i'}(u)\}\in Q^{\otimes n}.
                                                                    \tag{6}
$$

整列 $h_n$ 在 $G$，因为有限扩展迭代在 $G$ 一致可定义。也在 $P$，由 [主 22](../main/22-intersection.md) 应用于新起点 $P,G$，$G$ 不添任何从 $X_*$ 到 $P$ 的函数，整张表只需平坦编码 $\omega\times X_*\times\rho$ 作域。并且整列在 $\mathscr R_m=\operatorname{ran}\widehat I_m$，因公式 (5) 用同一像中的参数定义。

若对每个 $n$ 都有 $P_P(k^{\circ n}(\xi)+1)$，则有 (3) 的 $C$。这个存在断言可在 $G$ 中相对于 $P$ 陈述。由 $\mathscr R_m\prec G$，取 $C\in\mathscr R_m$。因 $C\in P$，有 $C=I_m(C_0)$，$C_0\subseteq X$ 在 $M$ 中且大小超过 $\lambda$。这里 $P$ 是扩展中由 $X_*$ 定义的纯底模，在 $\widehat I_m$ 下正是 $M$ 的像。令

$$
                    A=I_m[C_0]\subseteq C\cap\mathscr R_m .
$$

$A$ 属 $M$，因为低图 $I_m|X$ 在 $M$，且 $A$ 大小超过 $\lambda$。

## 4. 沿真前缀回读

对 $t,t'\in A$ 及 $i,i'<\rho$，式 (6) 中的相等集合属于 $\mathscr R_m$，这里使用了 $\rho<\kappa_m$ 保证每个坐标都在像中。由 ad 71 式 (1)，置 $u_n=\vec x|[m,m+n)$，便有

$$
      h_n(t,i)=h_n(t',i')
                  \iff f_{n,t,i}(u_n)=f_{n,t',i'}(u_n).           \tag{7}
$$

所以对每个 $n$，右边取值的总数不超过 $\lambda_*$ 的外部大小，即 $\lambda$，这是由 (3) 得到的。另一方面每个实际的 $F(t,i)$ 都被某个真前缀及相应尾集决定。可加长至长度至少 $m$，因此 $F(t,i)=f_{n,t,i}(u_n)$ 对某个 $n$ 成立。

总计 $|F[A\times\rho]|^V\le\lambda$，由 $\xi<\Theta$ 及 146 的外层短列编码，在 $M$ 也成立，违背 (4)。综上有

$$
        \neg P_M(\xi)\quad\Longrightarrow\quad
                 (\exists n<\omega)\ \neg P_P(k^{\circ n}(\xi)+1).
                                                                    \tag{8}
$$

给无限序数加一不改变小块命题，有限序数情形平凡。故有 (2)。

## 5. 最小失败处

若有首个失败 $\delta$，则 $J_m(\delta)=\delta$ 对所有 $m$ 成立。故 $I_m(\delta)=I_0(\delta)$，并且 $k I_0(\delta)=I_0(\delta)$。由初等性，$I_0(\delta)$ 是 $P$ 中的首个失败点。如果 $\delta<I_0(\delta)$，则对每个 $n$ 都有 $k^{\circ n}(\delta)<I_0(\delta)$，加一仍严格小于这个极限基数。这与 (8) 矛盾，得 (1)。

由 $q_m l_m=I_m$，$E_m U_m=J_m$，$I_m=l_m d_m$ 在序数上成立，所有因子都不降，故 $\delta$ 同时被 $q_m,l_m,E_m,U_m,d_m$ 固定。对任意稀疏映射及其纯有界种子因子亦成立，由序数上的逐点最终值及不降性。

## 6. 自审后的短证

单为 (1) 有一个更短且与小块性质无关的证明。保留第 1 至 4 节是因为 (8) 也适用于非最小的失败点。

**引理。** 若 $\tau<\Theta$ 是 $M$ 中的基数，$\omega<\operatorname{cf}^M\tau<\kappa$，每个 $J_m$ 都固定 $\tau$，则每个 $I_m$ 也固定 $\tau$。

否则所有 $I_m(\tau)$ 同为某个大于 $\tau$ 的序数。由小共尾度，$I_m$ 在 $\tau$ 连续。所以

$$
      \tau=\bigcup_{m<\omega}\bigl(I_m[\tau]\cap\tau\bigr)
$$

右边的每个集合都具有严格小于 $\tau$ 的序型。等式由直极限穷尽及序数不降。这整列是在 $M$ 内的，由 [主 22](../main/22-intersection.md) 对各 $I_m$ 的有界初段及 $M$ 中的可数选择与编码，亦可直接把 $N$ 中相应的有界序数关系拉回。由于 $\operatorname{cf}^M\tau>\omega$，这些序型有小于 $\tau$ 的共同上界，序型乘 $\omega$ 的大小仍小于 $\tau$，矛盾。

把引理用于 146 的 $\delta$ 即得 (1)。$J_m$ 也可只要求从某处开始固定，结论相应只对该处之后的 $I_m$ 陈述。
