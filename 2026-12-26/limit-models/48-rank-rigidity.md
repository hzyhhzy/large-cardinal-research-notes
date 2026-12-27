# 稀疏基底上预良序的秩不可能发生偏移

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

只用 [迭代 05](../iterations/05-sparse-iteration.md) 及 $G$ 的遗传最终固定判据。以下不预设 [39](39-stable-representations.md) 的额外表示。这个结论独立于具体的树构造。

令 $R$ 是在 $M=L(X)$ 中按固定公式和有限个序数参数定义的预良序，定义域 $D\subseteq X$ 同样给出。也允许有限个 $V_\lambda$ 参数。写 $R_A,D_A^R$ 为 $M_A=L(X_A)$ 里同一定义的解释。假设对**每个**无限 $A$ 均有

$$
                 D_A^R=D\cap X_A,\qquad R_A=R|D_A^R.             \tag{1}
$$

有限元组用平坦码。$R$ 可等价地用其严格部分表述。

**定理。** 对每个无限 $A$，不仅 $R_A$ 和 $R$ 的长度相同，而且

$$
           \operatorname{rk}_{R_A}(x)=\operatorname{rk}_{R}(x)
                                    \qquad(x\in D_A^R).           \tag{2}
$$

相同的长度加上一致的子序关系本来不足以推出 (2)。这里的关键是可以同时对所有子列作比较。

## 1　秩之间的映射

记 $\delta$ 为 $R$ 的长度。对充分晚 $m$，$e_m=\Pi_{A\cup m}$ 固定定义参数和 $\delta$，而 $M_{A\cup m}=M_A$。故 $R_A$ 也是预良序，长度正是 $\delta$。由 (1) 定义严格递增映射

$$
       H_A:\delta\to\delta,\qquad
       H_A(\operatorname{rk}_{R_A}(x))=\operatorname{rk}_R(x).
$$

其图是 $M$ 中的集合，因为 $M_A=L(X_A)$ 可由参数相对化。定义不依赖下标集的有限改变。

取 $r$ 使 $b\ge r$ 时 $J_b$ 固定所有参数及 $\delta$。令 $\sigma_b$ 跳过位置 $b$。则

$$
              J_b(H_A)=H_{\sigma_b[A]}=H_{A+1}\qquad(b\ge r).
$$

第一等式中 $J_b$ 把 $M_A$ 送到 $M_{\sigma_b[A]}$，第二等式用有限改变。对于每个 $\xi,\eta<\delta$，再取 $b$ 足够大固定这两个序数，便有

$$
                H_A(\xi)=\eta\iff H_{A+1}(\xi)=\eta .
$$

所以 $H_{A+1}=H_A$，并且 $J_b(H_A)=H_A$ 对所有 $b\ge r$ 成立。图的成员为序数对，故图遗传最终固定，$H_A\in G$。对任何严格递增 $f:\omega\to\omega$ 且 $f|r=\mathrm{id}$，有限前缀计算遂给

$$
                         \Pi_f(H_A)=H_A.                         \tag{3}
$$

这里必须把整个图作为集合固定，不能只知道每个序数逐个最终固定。

## 2　复合律

写 $H(f)=H_{\operatorname{ran}f}$。若 $f|r=\mathrm{id}$，对任意严格递增 $g$ 有

$$
                             H(f\circ g)=H(f)\circ H(g).          \tag{4}
$$

设 $B=\operatorname{ran}g$。$\Pi_f$ 把 $M_B$ 作为内部类送到 $M_{f[B]}$。这用的只是两个构造参数的像，$M_{\operatorname{ran}f}$ 在该处计算的内部类仍是实际的 $M_{f[B]}$。因此 $\Pi_f(H_B)$ 是从 $M_{f[B]}$ 的秩到 $M_{\operatorname{ran}f}$ 的秩所给的相对映射。由 (3) 它就是 $H(g)$。再合成 $H(f)$ 给出 (4)。

## 3　可以无限向右除去同一稀疏函数

固定严格递增 $g$，可将其值域加上 $r$ 再重作递增枚举，从而 $g|r=\mathrm{id}$，不影响 $H(g)$。下面构造一列严格递增的 $f_n$，都在 $r$ 上恒等，满足

$$
                 f_n(i)=f_{n+1}(g(i))
                                   \quad\text{对充分大的 }i.       \tag{5}
$$

以 $g^q$ 表示普通复合 $q$ 次。取 $N_0=0$，对每个 $i$ 令

$$
      N_{i+1}\ge N_i+g^i(i+1)-g^i(i),\qquad
      N_{i+1}\ge g^{i+1}(i+1),
$$

例如取两下界的最大值。于是 $N_i\ge g^i(i)$。对每个 $i$ 取一个严格递增映射

$$
       u_i:[g^i(i),g^i(i+1)]\to [N_i,N_{i+1}]
$$

使端点对应。只用自然数有限区间。对固定 $n$，在每个 $i\ge n+r+1$ 的区间 $[g^n(i),g^n(i+1)]$ 上定义

$$
                       f_n(t)=u_i(g^{i-n}(t)).
$$

相邻端点相合，第一个区间左端点的值是 $N_{n+r+1}\ge g^n(n+r+1)$，故可在此前用恒等延长，所得 $f_n$ 在 $r$ 上恒等。对所有已同时进入两层拼接区间的 $t$ 有

$$
            f_{n+1}(g(t))=u_i(g^{i-(n+1)}(g(t)))=f_n(t).
$$

得到 (5)。

若 $H(g)$ 非恒等，取 $\xi<\delta$ 使 $H(g)(\xi)>\xi$。由 (4)–(5)，

$$
            H(f_n)(\xi)=H(f_{n+1})(H(g)(\xi))>H(f_{n+1})(\xi).
$$

这是严格递降的序数列，矛盾。因此所有 $H(g)$ 都是恒等映射，即 (2)。

这个抽象论证只要求模有限改变不变、式 (3) 和对相对映射的解释。它也适用于把额外的稳定参数作为一组随模型传递的定义数据，只要它们满足同样的相对化和移位条件。
