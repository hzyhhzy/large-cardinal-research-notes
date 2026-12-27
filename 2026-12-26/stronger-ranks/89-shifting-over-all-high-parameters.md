# 89　让转移图在全部高参数面前仍是部分初等图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[88](88-coherent-cover.md) 的表只记录低处自图的提升。把表的输入换成任意一阶谓词，可得到更强的相容性。除了原有的自图作用，转移还会在整个上端模型中保持真值，同时**逐点固定**该阶段送到上端的全部参数。

## 一　谓词表

继续用 $P(L,U)$、$\theta=\omega\cdot2$ 和 [86](86-cover-by-maps-with-the-same-image-measure.md) 的入射图。对 $t\in\mathcal T$，写 $a=\operatorname{crit}(t)$，定义

$$
            E^t_n(X)=t(X)\cap V_{a+\omega+n}
                         \qquad(X\subseteq V_a,\ n<\omega).
                                                               \tag{1}
$$

令 $\mathsf{PredCover}(L,U)$ 表示 $P(L,U)$ 成立，且存在 $E=(E_n:n<\omega)$ 使满足

$$
                 t(E^t_n)=E_n \qquad(n<\omega)
                                                               \tag{2}
$$

的入射图仍给出 86 式 (2) 的全部覆盖。记这个子族为 $\mathcal T_E$。

若 $10^+(d)$ 由 $p^+$ 见证，记 $p=p^+\restriction V_{d+\theta}$，$D=U_p,\ L=p(d)$。在源侧取 $E_n=E^p_n$，则每项属于 $V_{d+\theta}$，整列属于 $V_{d+\theta+1}$。在目标侧，$p$ 对上端参数 $p^+(E)$ 通过 (2)，因为

$$
                         p(E^p_n)=p^+(E)(n).
$$

故按 88 第二节的同一好点集证明，$\mathsf{PredCover}(d,D)$ 和 $\mathsf{PredCover}(L,p(D))$ 都成立。

这个原则给出 $\mathsf{CohCover}$。事实上图 $i:V_a\prec V_a$ 可看成 $V_a$ 的子集，对 $F_i\in U_t$ 时，$R^t_n(i)$ 就是从 $E^t_{n+6}(i)$ 里只留输入和输出均在 $V_{a+\omega+n}$ 的有序对得到的图。由 $t(U_t)=U$ 和 (2) 可从 $E_{n+6},U$ 同样恢复共同的 $R_n$。以上并不要求 $E^t_n(X)$ 对任意谓词都给出初等的秩段扩张。

## 二　整个上端的真值

设 $t<s$ 都在 $\mathcal T_E$ 中，令 $b=\operatorname{crit}(s)$、$r=r_{ts}$。则

$$
       r\ \cup\ \operatorname{id}_{\operatorname{ran}t}
                \quad\text{是}\quad (V_{L+\theta},\in)
                         \quad\text{的一张部分初等图。}
                                                               \tag{3}
$$

这里 $r$ 作用于整个 $V_{a+\theta}$，与 $\operatorname{ran}t$ 的交是 $V_a$，在交上两张图确实相同。

证明。若 $Q\in\operatorname{ran}t$ 且 $Q\subseteq V_L$，写 $Q=t(X)$。则 $X\subseteq V_a$，从 $r(E^t_n)=E^s_n$ 得

$$
            r(Q\cap V_{a+\omega+n})
                        =Q\cap V_{b+\omega+n}.
                                                               \tag{4}
$$

因为 $s(r(X))=Q$。给定公式 $\varphi(\vec x,\vec y)$ 和 $\vec y\in(\operatorname{ran}t)^{<\omega}$，取

$$
         Q=\{\vec x\in V_L^{\,k}:
                      V_{L+\theta}\models\varphi(\vec x,\vec y)\}.
$$

用有限元组编码。这个 $Q\subseteq V_L$ 在 $V_{L+\theta}$ 中由给定参数和 $L=t(a)$ 唯一定义，因而属于 $\operatorname{ran}t$。对任意 $\vec x\in V_{a+\theta}^{\,k}$ 取足够大的 $n$，由 (4) 得

$$
       V_{L+\theta}\models
             \varphi(\vec x,\vec y)
                \ \longleftrightarrow\
             \varphi(r(\vec x),\vec y).
$$

这就证明 (3)。式中 $r(\vec x)$ 按坐标作用。

## 三　把不同的高处见证同时压回同一个测度

给定 $Q\subseteq V_L$。取一张 $t\in\mathcal T_E$ 使 $Q\in\operatorname{ran}t$，写 $a=\operatorname{crit}(t)$。对任意 $s>t$ 和 $\eta<a$ 都有

$$
       (\eta,a,U_t)\in Q
                   \iff(\eta,b,U_s)\in Q ,
                              \qquad b=\operatorname{crit}(s).
                                                               \tag{5}
$$

这由 (3) 和 $r(a)=b,\ r(U_t)=U_s$ 直接得到。同样可用任意 $x\in V_a$ 代替 $\eta$。

因此，若对每个 $n<\omega$ 都有一个仍给出全部覆盖的 $\mathcal T_n\subseteq\mathcal T_E$，且对本层的每张 $s\in\mathcal T_n$ 有

$$
                    (n,\operatorname{crit}(s),U_s)\in Q ,
$$

则对上述同一张 $t$ 有

$$
                      \forall n<\omega\quad(n,a,U_t)\in Q .
                                                               \tag{6}
$$

事实上每个给定的 $n$ 都能从 $\mathcal T_n$ 中取 $s>t$，因为 $t$ 的整个像由 $V_{a+\theta}\in V_L$ 编号。应用 (5) 即可，无需选取一列 $s$。能使 (6) 成立的 $a$ 组成 $U$ 大集。表 $Q$ 可以由外界统一给出，只要是 $V_L$ 的子集。

## 四　适用范围

(3) 还可直接用于平行处理模型。若 $M\in\operatorname{ran}t$ 是传递集合，$h\in\operatorname{ran}t$ 是模型之间的函数，则对 $\vec x\in(M\cap V_{a+\theta})^{<\omega}$，$M$ 中任一公式在 $\vec x$ 与 $r(\vec x)$ 处真值相同，且

$$
                    r(h(x))=h(r(x))
$$

只要 $x,h(x)$ 均在 $V_{a+\theta}$ 且 $x$ 在 $h$ 的定义域中。对任一 $V_L$ 内的集合所编号的既有模型及函数族，可以先用覆盖把它们全放进同一个 $\operatorname{ran}t$，随后对所有 $s>t$ 都有这些结论。相同证明允许模型带有限元关系，只要关系也在 $\operatorname{ran}t$。

(3) 的低处参数限于 $V_{a+\theta}$。例如 $E^t$ 的整列、值秩共尾于 $a+\theta$ 的输入函数，通常是 $V_{a+\theta}$ 的子集，未必是其元素。不能直接在 (5) 中把它们当作低处参数，也不能由 (3) 宣称 $r$ 已经在多一后继层上初等。
