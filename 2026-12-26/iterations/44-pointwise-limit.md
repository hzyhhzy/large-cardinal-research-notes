# 不可比较基底的逐点极限

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [09](09-first-limit-enlargement.md)、[40](40-incomparable-low-bases.md)，只用原始 I0。令 $A$ 无限且余无限，$U=(F|V_\lambda)^+$ 为稀疏生成元的低秩作用。令 $h_b=g_{A\cap b}(x_b)$，$b\notin A$。定义

$$
        C=\{z\in W_A:(\forall^\infty b\notin A)\
                                z\in\operatorname{ran} h_b^+\},
$$

其中自然延拓的定义域总取 $W_A$。则

$$
 C\in L(W_A),\qquad C\prec W_A,\qquad
 (\forall z\in W_A)(\forall^\infty n)\quad z\in B_n\iff z\in C .
 \tag{1}
$$

因而 $C$ 与每个 $B_n$ 互不包含。$C$ 中有 $T^+(x_{a_j})$ 对所有 $j$ 成立，但没有任何 $x_{a_j}$。若 [39](39-sparse-hypothetical-lift.md) 的全域提升 $u$ 存在，则 $I^u_0(X_A)=C$。

## 1. 一般的尾部值域判据

在 $W_A$ 内，对任意 $z$ 都有

$$
           z\in X_*\iff
                 (\forall^\infty b)\ z\in\operatorname{ran} x_b^+.
           \tag{2}
$$

向右用 03 的阶段值域。反向按 [主 36](../main/36-absolute-tail-ranges.md) 用有界截段。每个 $x_b^+$ 在 $W_A$ 初等，由 $X_*\prec W_A$。有限尾段的值域交就是该段升序普通复合的值域，因为较早的 $x_b$ 都在较晚值域中。若 $z$ 处在下标 $m$ 起的所有值域内，取 $w=\{y\in V_\lambda:I_m(y)\in z\}$，即可由任意晚的有限复合送回有界截段得到 $z=I_m(w)$。

在 $X$ 中通过 40 §1 的解释应用 $U^{\circ n}$，因 $U(W_A)=W_A$，(2) 给

$$
           z\in B_n\iff
                 (\forall^\infty b)\ z\in\operatorname{ran}
                                    (U^{\circ n}(x_b))^+ .
           \tag{3}
$$

对保留位 $b=a_j$，右侧根为 $x_{a_{j+n}}$，故该部分最终自动满足，因为 $z$ 属于某个 $D_m[X]$。

对 $b\notin A$ 令 $l=|A\cap b|$，$p=x_{a_n}\circ\cdots\circ x_{a_{n+l-1}}$。有 $p\cdot U^{\circ n}(x_b)=h_b$，故

$$
  z\in\operatorname{ran}(U^{\circ n}(x_b))^+
       \iff p^+(z)\in\operatorname{ran} h_b^+.
$$

这里直接用 $p^+$ 在 $W_A$ 上的初等性。若 $z\in D_m[X]$，固定任何 $n\ge m$。则 $z$ 在 $p$ 每个因子的值域，故 $p^+(z)=k^{\circ l}(z)$。具体每个这样的 $x$ 有 $x^+(z)=k(z)$ 及 $x\cdot k=k\cdot k$，后者给 $x^+(k^{\circ j}(z))=k^{\circ(j+1)}(z)$，各处指低图的自然延拓。又按 23 §1，$h_b\cdot k=k_l\cdot k$，$h_b\cdot h_b=k_l$。由等化子 $\operatorname{ran}h_b^+=\operatorname{Eq}(h_b^+,k_l)$ 和单射性，

$$
      k^{\circ l}(z)\in\operatorname{ran} h_b^+
           \iff z\in\operatorname{ran} h_b^+.
$$

这些低图的等式及等化子都从 $X_*$ 的陈述逐公式送到 $W_A$。代入 (3) 即得 (1) 最后一式，对每个 $n\ge m$ 成立。

## 2. 极限在内部可定义且初等

由 09 §4，$\langle h_b:b\notin A\rangle\in W_A$，所以 $C\in L(W_A)$。不直接用初等子结构的逐点收敛来断言初等性。

记 $e_m=\Pi_{A\cup m}$，这里用集合下标表示按升序枚举的稀疏映射。令 $t_b=e_{b+1}(J_b|V_\lambda)$，则

$$
     X_A=\bigcup_m e_m[X]
           =\{z\in X:(\forall^\infty b\notin A)\
                                      z\in\operatorname{ran}t_b^+\}.
           \tag{4}
$$

第一式是 [05](05-sparse-iteration.md) 的稀疏直极限。第二式向右用 $e_b=t_b^+\circ e_{b+1}$ 对 $b\notin A$，向左重复 §1 的有界截段。事实上若 $b<c$ 都遗漏，则 $t_b\in e_{b+1}[X]\subseteq e_c[X]\subseteq\operatorname{ran}t_c^+$，故仍有有限交公式。$e_m$ 逐点固定 $V_{\kappa_m}$，保证有界截段都能检验。若用公式恢复 $e_m|V_\lambda$，只需依次普通复合 $b\ge m$ 的 $t_b$，对给定低秩点逐点最终固定。

由 09，有 $D_0(t_b)=h_b$。故 (4) 右侧作为 $X$ 上带单个序列参数的一阶定义，在 $D_0:X\to W_A$ 下的解释恰为 $C$。把 $X_A\prec X$ 逐公式送过去，得到 $C\prec W_A$。若 $u$ 为 39 的全域提升，则 $I_0^u|X=D_0$，对 (4) 在 $M$ 内的定义直接取像，得到 $I_0^u(X_A)=C$。

按 40，取 $j=n$ 即有 $x_{a_n}\in B_n\setminus C$ 和 $T^+(x_{a_n})\in C\setminus B_n$。
