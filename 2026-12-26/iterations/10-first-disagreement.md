# 新嵌入也可以有旧临界列

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [09](09-first-limit-enlargement.md)。本篇固定 $A$ 为偶数集。$\lambda_i=k^i(\lambda)$，$x_n$ 为 03 的根，$Y=V_{\lambda_*}^P$，$W_A$ 为 09 的扩张，$T\in W_A$ 给出其初等自嵌入。考虑

$$
        r=T^+(x_0)\in W_A .
$$

则 $r^+$ 也是 $W_A$ 的初等自嵌入，临界列为

$$
        \kappa_0,\ \lambda,\ \lambda_2,\ \lambda_4,\ldots,
$$

但 $r\notin X_*$。特别，尽管 $T^+(D_0\,''X)=I_0\,''X\subseteq X_*$，$T^+$ 并不把整个 $W_A$ 送入 $X_*$。

## 1. 两个尾部复合

对 $h\ge 0$ 令

$$
   y^h_i=(x_{2h}\circ x_{2h+2}\circ\cdots\circ x_{2h+2i})^+(x_{2h+2i+1}),\qquad
   T_h=\lim_{m\to\omega} y^h_0\circ\cdots\circ y^h_{m-1}.
$$

这些映射在 $M$ 中计算，$T_0=T$。每个 $y^h_i$ 的临界点在 $(\lambda_i,\lambda_{i+1})$，故限式逐点最终不变。$T_h$ 是 $Y$ 的初等自嵌入。由应用律 $p^+(q)\circ p=p\circ q$，有

$$
     T_h\circ x_{2h}=x_{2h}\circ x_{2h+1}\circ T_{h+1}.
     \tag{1}
$$

这里只需把 $x_{2h}$ 从右侧逐个向左移过 $i>0$ 的因子，最后用 $y^h_0\circ x_{2h}=x_{2h}\circ x_{2h+1}$。因此

$$
      r\circ T=x_0\circ x_1\circ T_1.
      \tag{2}
$$

$x_0^+$ 是 $X_*$ 上的初等自嵌入，其每个固定公式的保持性可在 $X_*$ 中用 $x_0$ 写出，故由 09 的 $X_*\prec W_A$ 搬运到 $W_A$，再施以 $T^+$，得 $r^+$ 的初等性。临界列由 $T(\kappa_0)=\kappa_0$ 及 $T(\lambda_n)=\lambda_{2n}$ 得到，整列在 $X_*$。而 $T$ 和 $T_1$ 都固定 $V_\lambda$ 的每个元素，故 (2) 还给出 $r\restriction V_\lambda=(x_0\circ x_1)\restriction V_\lambda$。

## 2. 相邻移位的不同作用

令 $b=2i+1$，$i\ge1$，比较 $j_b$ 和 $j_{b+1}$。由 05，两者在根序列上的作用仅在第 $b$ 位不同，该位分别给出 $x_{b+1}$ 与 $x_b$。在 $T$ 的两个像里，这会改变第 $i$ 个因子的临界点，但第 $i$ 个及所有更晚因子的临界点均大于 $\lambda_i$。这是因为原来的临界点满足相应界，且各 $\lambda_n$ 被两个移位固定。故

$$
     j_b(T)\restriction V_{\lambda_i}^{P}
        = j_{b+1}(T)\restriction V_{\lambda_i}^{P}.
$$

在 $T_1$ 的两个像中，却已经有第 $i-1$ 个因子不同。它们的临界点分别为

$$
    (x_2\circ x_4\circ\cdots\circ x_{2i})(\kappa_{b+1}),\qquad
    (x_2\circ x_4\circ\cdots\circ x_{2i})(\kappa_b).
$$

这两个点都严格小于 $\lambda_i$。在较小的那个点上，两个映射的值不同，因为晚项固定它，当项一边移动而另一边不动，随后作用的早项相同且单射。故

$$
    j_b(T_1)\restriction\lambda_i\ne j_{b+1}(T_1)\restriction\lambda_i .
$$

把两个移位施于 (2)，在该分歧点处比较。$x_0,x_1$ 均不动，右侧不等，左侧的 $T$ 像给同一个输入。因此 $j_b(r)\ne j_{b+1}(r)$。所有 $i\ge1$ 都如此，而 $G$ 的每个元素最终固定，故 $r\notin G$，特别 $r\notin X_*$。

两个不同的像是 $Y$ 上有相同临界列、相同 $V_\lambda$ 限制的初等嵌入。没有声称这两个像都在同一个 $W_A$ 中。
