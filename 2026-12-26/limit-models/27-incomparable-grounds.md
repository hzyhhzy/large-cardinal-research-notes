# 相同序数表、初等底集包含与不可比较的首次极限基底

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

继续 [25](25-iterated-comparison.md)、[26](26-different-grounds.md)，取

$$
           z=J_1\cdot J,\qquad p=z\circ J .
$$

两次首次极限的底集分别记为 $X_*$ 和 $B_p=e(X)$，基底为 $G$ 和 $G_p$，相应扩张极限图为 $\widehat I_0$ 和 $\widehat e$。

**定理。**

$$
 \begin{gathered}
             W_p=W,\qquad B_p\subsetneq X_*,\qquad
             (B_p,\in)\prec(X_*,\in),\\
             G_p\cap X_*=B_p,\qquad B_p\notin G,\qquad
                          x_0\notin G_p .
 \end{gathered}                                                     \tag{1}
$$

因此基底作为两个类互不包含。特别要区分把 $B_p$ 的每个元素放入 $G$，与把这个集合本身放入 $G$。还存在保持全部 $\theta$ 以下序数的初等映射

$$
            F:G_p\longrightarrow P[\widehat I_0(p)]\subseteq G
$$

及其在 $P_p=L(B_p)$ 到 $P=L(X_*)$ 上的限制。这些映射在 $B_p$ 上逐点恒等。所有结论均在原始见证的同一 $N$ 中得出。

## 1　最小缺口

由 26，$\operatorname{Fix}p\cap\theta=\operatorname{Fix}J\cap\theta=I_0[\theta]$。按 [iterations 14 §3](../iterations/14-shifted-nonreflection.md)，有 $e|\theta=I_0|\theta$。所以 $\delta=e(\lambda)=\lambda_*$。

用 25 的比较 $F$。令 $U=\widehat p$，则 $U(F|\theta)=F|\theta$。和 25 §3 一样，由公式 (3) 构造 $F$ 的系统在 $U$ 作用下只是删去开头一项。这里在 $N$ 中使用 $U$，无需先把 $F|\theta$ 放进 $M$。

若 $F[\theta]$ 漏掉序数，最小的遗漏 $\alpha$ 由 $U$ 固定，因为 $U$ 的目标也是包含所有序数的传递模型，并且 $\theta$ 与整张图不变。但这样

$$
                   \alpha\in\operatorname{Fix}p\cap\theta
                          = I_0[\theta]\subseteq F[\theta]
$$

由 $F\circ e=I_0$ 可得，矛盾。故 $F|\theta$ 恒等。

取 $b:\lambda\to V_\lambda$ 双射。在 $W_p$ 和 $W$ 上的两个枚举满足 $F(e(b))=I_0(b)$，而其所有下标均被固定。因此 $F|W_p$ 满射 $W$。传递集之间的隶属同构只能是恒等，故 $W_p=W$。随即每个 $c\in B_p$ 都满足 $F(c)=c$，因为 $c\subseteq W$ 且 $F(W)=W$。由 $F(B_p)=X_*$ 得到底集的初等包含。25 式 (4) 在此读作

$$
             B_p=\bigcup_{n<\omega}K_n,\qquad
             K_n=\bigl(U^{\circ n}(\widehat I_0)\bigr)[X] .        \tag{2}
$$

这里 $K_n$ 递增，$K_0=I_0[X]$。又 $G_p$ 的 $V_{\lambda_*+1}$ 是 $B_p$，故 $G_p\cap X_*=B_p$。由 26 已得真包含。以下另证 $B_p\notin G$，同时重新得到真包含。

实际上以上最小缺口论证对任何满足 25 假设且 $\operatorname{Fix}u\cap\theta=\operatorname{Fix}J\cap\theta$ 的 $u$ 都成立。最后的真包含及以后各节使用具体的 $p$。

## 2　同时被删去的低码

记

$$
              d_i=(x_0\circ\cdots\circ x_{i-1})^+(x_i)
                        \qquad(i<\omega)
$$

为空复合时取 $d_0=x_0$。这些是 [主稿 35](../main/35-no-sparse-lifts.md) 的单项遗漏种子。对每个 $i$，

$$
                           d_i\in J_i(B_p).
                                                                    \tag{3}
$$

确实 $I_0[X]\subseteq B_p$ 且 $I_0[X]$ 作为一个集合在 $M$ 中。按 [主稿 33 §4](../main/33-prefix-reading.md)，它就是全部 $\operatorname{ran}(x_j^+)$ 的交。施 $J_i$ 后交中恰好去掉第 $i$ 个条件。$d_i$ 在余下的每个值域中，由有限值域交及 $x_a\in\operatorname{ran}(x_j^+)$ 对 $a<j$ 成立可见。

另一方面，记 $y_n=p^{\circ n}(x_0)$，则

$$
                     K_n\subseteq\operatorname{ran}(y_n^+).
                                                                    \tag{4}
$$

这是对 $I_0[X]\subseteq\operatorname{ran}(x_0^+)$ 施 $U^{\circ n}$。$y_n^+(y_n)=k|W$，所以 $y_n^+$ 与 $k$ 在 $\operatorname{ran}(y_n^+)$ 上相等。我们将证明

$$
                  y_n^+(d_i)\ne k(d_i)\qquad(0\le i\le 2n).       \tag{5}
$$

由 (2)、(4) 即得没有 $d_i$ 属于 $B_p$。结合 (3)，每个 $J_i$ 都移动 $B_p$，故 $B_p\notin G$。

## 3　拉到原始底集

有 $p\circ J=J^{\circ3}$。因为

$$
    z\circ J\circ J=z\circ J_1\circ J=J_1\circ J\circ J=J^{\circ3}.
$$

因此 $p^{\circ n}\circ J=J^{\circ(2n+1)}$，对 $J$ 作应用得 $p^{\circ n}\cdot J_1=J_{2n+1}$。令

$$
   s=2n+1,\quad t_n=p^{\circ n}\cdot J,\quad
   E_h^s=(J_{s-1}\circ\cdots\circ J_{h+1})\cdot J_h\quad(h<s),
$$

$$
   C_i^s=(E_0^s\circ\cdots\circ E_{i-1}^s)\cdot E_i^s .
$$

于是 $t_n\cdot t_n=J_s$。在低图上有

$$
         y_n=I_s(t_n|V_\lambda),\quad x_h=I_s(E_h^s|V_\lambda),
           \quad d_i=I_s(C_i^s|V_\lambda),\quad k|W=I_s(J_s|V_\lambda).
$$

第一式由混合提升把 $I_1$ 的起始参数 $J_1$ 送到 $J_s$，其余由有限迭代直接得出。自然延拓对低码的作用正是应用。因此 (5) 只需

$$
                         t_n\cdot C_i^s\ne J_s\cdot C_i^s
                                       \quad\text{在 }V_\lambda.  \tag{6}
$$

## 4　分离两个纯应用项

沿用 26 §2 的线性模型。所有下列 $P$ 和 $L$ 均指 [主稿 32](../main/32-linear-support.md) 中的向量与线性算子。由 (5) 的逆算子公式，本稿这里引用的是 26 的编号，

$$
 B_p b_0=\tfrac14 b_0,\quad B_p b_1=\tfrac34 b_0,\quad
 B_p b_2=0,\quad B_p b_h=b_{h-2}\quad(h\ge3),\qquad
 n_{t_n}=n_J B_p^n .                                               \tag{7}
$$

例如 $B_{J_1}b_0=B_{J_1}b_1=b_0/2$，$B_{J_1}b_h=b_{h-1}$ 对 $h\ge2$ 成立，再取 $B_JB_z$ 就得 (7)。

记 $Q_i=P_{J_i}=b_i-\sum_{h<i}b_h$。则

$$
       B_p Q_1=b_0/2,\qquad B_p Q_2=-b_0,\qquad
                        B_p Q_i=Q_{i-2}\quad(i\ge3).
$$

所以对 $i<s=2n+1$ 有

$$
 \begin{aligned}
           n_{t_n}(Q_0)&=4^{-n},\\
           n_{t_n}(Q_{2h})&=-4^{h-n}\quad(1\le h\le n),\\
           n_{t_n}(Q_{2h+1})&=\tfrac12\,4^{h+1-n}
                                                \quad(0\le h<n).
 \end{aligned}                                                       \tag{8}
$$

特别它们均非零，另有 $n_{t_n}(b_s)=0$。

对 $h<s$，

$$
      P_{E_h^s}=2^{s-h}b_h-\sum_{a<s}b_a .
$$

从 $s=h+1$ 的 $Q_h$ 开始，用 $E_h^{s+1}=J_s\cdot E_h^s$ 和 $L_{J_s}$ 在前 $s$ 个基向量上等于两倍恒等归纳。由主稿 32 式 (8)、(9)，当 $a<h$ 时 $n_{E_a^s}$ 在 $P_{E_h^s}$ 上为零，因此 $L_{E_a^s}$ 在较大下标的这些向量所张子空间上等于 $L_{J_s}$，即两倍恒等。依次作应用得

$$
      P_{C_i^s}
       =2^i P_{E_i^s}-\sum_{a<i}2^aP_{E_a^s}
       =2^s Q_i-\sum_{a<s}b_a
       =Q_s+2^s Q_i-b_s .
$$

因 $t_n\cdot t_n=J_s$，主稿 32 式 (9) 给

$$
          n_{t_n}(Q_s)=-1,\qquad
          L_{t_n}-L_{J_s}=(Q_s-P_{t_n})n_{t_n}.
$$

于是

$$
 \begin{aligned}
 P_{t_n\cdot C_i^s}-P_{J_s\cdot C_i^s}
       &=(Q_s-P_{t_n})(1+n_{t_n}(P_{C_i^s}))\\
       &=(Q_s-P_{t_n})\,2^s n_{t_n}(Q_i)\ne0 .
 \end{aligned}
$$

最后用 $n_{t_n}(P_{t_n})=1$ 及 (8)。由 [Laver 自由性](https://arxiv.org/pdf/math/9204204#page=1)，两个纯应用项在这个左分配代数中不同，就不可能在原始 $V_\lambda$ 嵌入代数中相同。得到 (6)，证毕。
