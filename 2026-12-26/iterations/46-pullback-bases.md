# 稀疏相对底集与首次极限的精确拉回

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

均只用原始 I0，不预设 [39](39-sparse-hypothetical-lift.md) 的提升。为便于同时使用多个指标，下文 $D_m^A:X\to W_A$ 表示 [09](09-first-limit-enlargement.md) 在**全 $X$** 解释的映射，定义域缩到 $X_A$ 时才写 $D_m^A|X_A$。对无限 $A\subseteq B\subseteq\omega$，令 $Z_{A,B}$ 如 [45](45-complement-base.md)。

**定理。**

$$
 \begin{aligned}
  Z_{A,B}&=(D_0^A)^{-1}[W_B],\\
  W_B&=\bigcup_{m<\omega}D_m^A[Z_{A,B}],\\
  L(Z_{A,B})&=L(W_B,\vec x_A).
 \end{aligned}                                                   \tag{1}
$$

固定无限 $A$ 时，$B$ 在 $A$ 上的扩张按模有限的反包含序嵌入初等子结构，其中并对应于交。取 $B,C\supseteq A$，有

$$
 \begin{aligned}
     Z_{A,B}\cap Z_{A,C}&=Z_{A,B\cup C},&
     Z_{A,B}\subseteq Z_{A,C}&\iff C\subseteq^* B,\\
     W_B\cap W_C&=W_{B\cup C},&
     W_B\subseteq W_C&\iff C\subseteq^* B.
 \end{aligned}                                                   \tag{2}
$$

对 $W_B,W_C$ 的两式只为写法方便指定共同无限子集，末节去掉这一限制。若 $B\cap C=^*A$，则

$$
                         L(Z_{A,B},Z_{A,C})=M.
                         \tag{3}
$$

## 1. 统一所删位置的低图

令 $b\notin A$，$e_{b+1}=\Pi_{A\cup(b+1)}$。这里及下文用集合作下标表示按递增枚举的映射。置

$$
 t_b=e_{b+1}(J_b|V_\lambda),\qquad
 h_b=g_{A\cap b}(x_b)=D_0^A(t_b),
$$

最后一步是 09 §4。则

$$
       Z_{A,B}=\{z\in X:(\forall^\infty b\in B\setminus A)\
                                      z\in\operatorname{ran} t_b^+\}.
                                      \tag{4}
$$

为证此式，令 $B=\{b_j:j<\omega\}$ 严格递增，$E=\{j:b_j\in A\}$。在 $M_B$ 中按 $B$ 为全列、$E$ 为保留位置应用 [44 式 (4)](44-pointwise-limit.md)。其中 $j\notin E$ 对应的低图是

$$
         \Pi_B\bigl(\Pi_{E\cup(j+1)}(J_j|V_\lambda)\bigr)
                =\Pi_{A\cup(B\cap(b_j+1))}(J_j|V_\lambda)
                =t_{b_j}.
$$

第一步用 [05](05-sparse-iteration.md) 的复合律。第二步先在 $b_j$ 以下删掉所有不在 $B$ 的位置，将 $J_j|V_\lambda$ 送到 $J_{b_j}|V_\lambda$，再按 $A\cup(b_j+1)$ 取稀疏像。于是 45 所用的原谓词与 (4) 谓词在 $X_B$ 上一致，且定义两边所需的参数都在 $X_B$，特别 $\langle t_b:b\in B\setminus A\rangle$ 可在该处编码。由 $X_B\prec X$ 即得 (4)。

## 2. 在任何共同低部的底集上判值域

对任意两个无限集 $B,C$ 及 $w\in W_C$，

$$
                w\in W_B\iff
          (\forall^\infty b\in B)\ w\in\operatorname{ran}(x_b^+|W_C).
          \tag{5}
$$

对单个 $x_b$，在任意 $W_C$ 上都有初等性，以及如下反读原像的过程。对 $w\in W_C$ 定义

$$
                       w'=\{y\in Y:x_b(y)\in w\}.
$$

有 $w'\in W_C$，若有原像则只能是 $w'$。这两点先在 $X_*$ 上成立，再用 $X_*\prec W_C$。因此 $w$ 同时属于两底集时，有无原像在两侧一致，因为自然延拓在共同输入上的计算只用共同的有界截段。向右由 $W_B$ 的阶段值域给出。

向左在 $W_C$ 上用 [主 36](../main/36-absolute-tail-ranges.md) 的有限复合和有界截段。写 $B$ 的递增枚举为 $b_i$，设从 $m$ 起都满足 (5) 右边。因 $x_{b_i}$ 属于各个更晚的 $x_{b_j}^+$ 的值域，$w$ 在每个有限复合 $x_{b_m}\circ\cdots\circ x_{b_{n-1}}$ 的值域内。令 $z=\{c\in V_\lambda:D_m^B(c)\in w\}$。对充分大的 $n$，$D_n^B$ 固定任意给定的 $V_{\eta+1}$，$\eta<\lambda$，故上述有限复合对 $w$ 的原像与 $z$ 在 $V_\eta$ 上相同。送回即得 $D_m^B(z)=w$ 在 $D_m^B(\eta)$ 以下成立。遍历 $\eta$ 得 $w\in W_B$。

特别，$A\subseteq B$ 时有 $W_B\subseteq W_A$。取 $w=D_0^A(z)$，则对每个 $a\in A$ 都有 $w\in\operatorname{ran}x_a^+$，以下值域在 $W_A$ 上计算。对 $b\notin A$，令 $p=g_{A\cap b}|Y$。由有限值域交，$w\in\operatorname{ran} p^+$，故

$$
 \begin{aligned}
    z\in\operatorname{ran}t_b^+
        &\iff w\in\operatorname{ran}h_b^+\\
        &\iff w\in\operatorname{ran}(p\circ x_b)^+
         \iff w\in\operatorname{ran}x_b^+.
 \end{aligned}                                                    \tag{6}
$$

中间等价用 $h_b=p^+(x_b)$，在 $p^+$ 下搬运原像公式，再用 $p\circ x_b=h_b\circ p$。最后一步仍用有限值域交。合并 (4)–(6)，得到 (1) 第一式。

任意 $m$ 和 $z\in X$ 有 $D_0^A(z)=p_m^+(D_m^A(z))$，其中 $p_m$ 是前 $m$ 个保留根的升序普通复合。因 $p_m\in X_*$，$p_m^+$ 保持 $W_B$。反读原像的过程表明 $D_0^A(z)\in W_B$ 与 $D_m^A(z)\in W_B$ 等价。由 $W_B\subseteq W_A$ 和 09 定义即得 (1) 第二式。

## 3. 恢复模型及逐项见证

$X_A\subseteq Z_{A,B}$。在 $X_A$ 中可分别取 $Y$ 和 $\vec x_A$ 的单个关系码，见 09 §1。因此 $L(Z_{A,B})$ 中有 $Y,\vec x_A$，再由 (1) 第二式的计算恢复整个 $W_B$，因为 $D_m^A$ 的低图和自然延拓可直接由 $\vec x_A$ 计算。反过来 $L(W_B,\vec x_A)$ 中有

$$
              Z_{A,B}=\{\{c\in V_\lambda:D_0^A(c)\in w\}:
                           w\in W_B,\ w\text{ 满足下述检验}\}.
$$

检验是对花括号中的候选原像再施一次 $D_0^A$ 得到 $w$。所用运算均由集合参数给出，由此得到 (1) 的模型等式。

对 $b\notin A$，置 $d_b=g_{[0,b)}(x_b)$ 如 [34](34-fixed-seeds.md)。有

$$
              d_b\in\operatorname{ran}x_c^+\iff c\ne b.
              \tag{7}
$$

向右因为 $d_b$ 的临界点 $g_{[0,b)}(\kappa_b)$ 不在 $x_b$ 的值域内，见 [23 式 (1)](23-iterated-root-support.md)。向左由前缀值域及 $x_b$ 在每个更晚根的值域内得出。此判据先在 $X_*$ 中成立，因而在每个 $W_C$ 中都成立。

于是 $d_b$ 属于 $D_0^A[X_A]$，用 [主 33 §4](../main/33-prefix-reading.md) 对保留列的版本。写 $\tilde d_b$ 为唯一原像。对任意 $E\subseteq\omega\setminus A$，有

$$
       \vec{\tilde d}_E\in Z_{A,B}
          \ \iff\ \vec d_E\in W_B
          \ \iff\ |E\cap B|<\omega .
          \tag{8}
$$

两列均用平坦码，第一列在全 $X$ 中，第二列是它的 $D_0^A$ 像，故在 $W_A$ 中。由 (7)，在 $W_A$ 中 $\vec d_E$ 属于 $x_c^+$ 的值域当且仅当 $c\notin E$。这里自然数逐项固定，原像可逐项唯一反读后组成一列，这个闭合断言在 $X_*$ 中成立，故在 $W_A$ 中成立。(5) 给出最后的等价。

交公式由 (4)、(5) 直接给出。对 $W_B\cap W_C$ 的方向，只需令 $w\in W_B\cap W_C$，把 $W_C$ 中的全部检验搬到 $W_B$ 上，并用 (5) 取 $B\cup C$。包含关系的一向同理，$Z_{A,B}$ 的另一向取 $E=C\setminus B$ 用 (8)。若 $C\setminus B$ 无限且不要求共同无限子集，取

$$
                    \langle g_{B\cap c}(x_c):c\in C\setminus B\rangle .
$$

这列由 09 §4 属于 $W_B$，但对每个这样的 $c$ 其对应项的临界点不在 $x_c$ 的值域，仍用 23 式 (1)。故由 (5) 该列不在 $W_C$。这证明 (2) 的全部断言。

最后设 $B\cap C=^*A$。在 $L(Z_{A,B},Z_{A,C})$ 中，由 (8) 可分别取得 $\vec d_{\omega\setminus B}$、$\vec d_{\omega\setminus C}$，以及个别有限缺项，因为每个 $d_b$ 都在 $X_*$ 中。于是得到整个 $\vec d$，由 $\vec x_A$ 可补齐 $A$ 中的根，或者直接按 $b$ 归纳对 $d_b$ 用此前全部 $x_i$ 取唯一原像。所需的 $x_i$ 在 $X_*$ 中，故也在两模型中。这样得到 $\vec x$。现在每个 $z\in X$ 都可由 $I_0(z)\in X_*$ 和从 $\vec x$ 计算的 $I_0|V_\lambda$ 反读，因此整个 $X$ 都在所生成模型中，得到 (3)。

本文尚未从 (1) 无条件推出 $V_{\lambda+1}^{L(Z_{A,B})}=Z_{A,B}$。
