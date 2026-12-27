# 24　换测度需要多大余地

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

以下针对[可变测度版](22-variable-measure.zh-CN.md)，其中每次挑战允许一切严格递增的下标改写。写高度为 $d$。固定一个挑战 $(\theta_0,Z_0)$，令 $\mathcal M$ 为能够支持这次挑战的全部测度。不同测度可以使用不同的整张表。

**定理。** 若 $A_{\rm var}(d)$，那么对于任意函数

$$
c:\mathcal M\longrightarrow\mathcal P(V_d),
$$

至少一个纤维包含一份 $d$ 的单射像。特别地，不能给这些测度各编一个互不相同的低处谓词。仅对一次预定挑战统计可用测度也已如此。

## 1　给定的下降链不能无穷延续

若 $U_n$ 是同一 $d$ 上的可数完备超滤，$j_n$ 是足够高的初等自嵌入，固定 $d$ 且 $j_n(U_{n+1})=U_n$，则不可能对每个 $n$ 都有 $U_{n+1}\ne U_n$。

否则令 $M_n=\{\alpha<d:j_n(\alpha)>\alpha\}$。有 $M_n\in U_n$，因为若不动点集在 $U_n$ 中，则对每个 $X\subseteq d$，$X\in U_{n+1}$ 等价于 $j_n(X)\in U_n$，又等价于 $X\in U_n$。定义

$$
B_n=\bigcap_{k\ge n}(j_n\circ\cdots\circ j_{k-1})(M_k).
$$

其中 $k=n$ 时为恒等。则 $B_n\in U_n$。因为每个 $j_n$ 固定自然数并保留这类可数交，$B_n=M_n\cap j_n(B_{n+1})$。取 $b_n=\min B_n$，有

$$
b_n\ge j_n(b_{n+1})\ge b_{n+1}.
$$

若 $b_n=b_{n+1}$，则 $b_n$ 被 $j_n$ 固定，违反 $b_n\in M_n$。故得到无穷严格递减的序数列。

本引理只排除**已经给定了图和超滤的序列**。在 ZF 中不从它推出一般的可数完备滤子序良基，也不需为逐项存在的图作可数选择。

## 2　不动点越往后，所得超滤最终稳定

取足够高的新挑战，把 $\theta_0,Z_0,\mathcal M,c$ 全部点名。得到一个测度 $U$ 与对应的表。限制到原高度可知 $U\in\mathcal M$。取任一条作用 $J$，其高度列 $r$ 满足 $D=\{\alpha:r_\alpha=\alpha\}\in U$。

令 $C$ 为 $d$ 中不可数初始序数组成的闭无界集。它无界，因为封闭高度列在 $d$ 内无界。按相邻点把 $[\min C,d)$ 分块。对 $\gamma<d$、$\beta\in C$ 且 $\beta>\gamma$，定义 $f^\gamma_\beta$ 在 $\beta$ 以下恒等，在其后每个块 $[\alpha,\alpha^+)$ 上作平移

$$
\alpha+\eta\quad\longmapsto\quad\alpha+\omega^\gamma+\eta.
$$

这里 $\alpha^+$ 为下一初始序数。因 $\gamma<\alpha$，$\omega^\gamma<\alpha$，每一块均被映入自己。下标映射严格递增。令 $U^\gamma_\beta=J_{f^\gamma_\beta}(U)$。它仍属于 $\mathcal M$，并且不等于 $U$，因为作用在 $D\cap C$ 的尾段上处处移动，由[第 23 篇第 1 节](23-shift-no.zh-CN.md)不可能固定 $U$。

若 $\beta<\beta'$ 都是这些起点，令 $q$ 只在 $[\beta,\beta')$ 进行同样的分块平移。则

$$
f^\gamma_\beta=q\circ f^\gamma_{\beta'},\qquad
U^\gamma_\beta=J_q(U^\gamma_{\beta'}).
$$

所以 $\beta\mapsto U^\gamma_\beta$ 最终恒定。否则从最早可用的 $\beta$ 起，递归取下一个使值不同的最小起点，就会得到第 1 节排除的具体序列，连各张 $J_q$ 都是指定的。记最终值为 $W_\gamma$。

## 3　不同速度给出不同的测度

若 $\gamma<\delta<d$，取同一个充分大的 $\beta$，两边都已稳定。由 $\omega^\gamma+\omega^\delta=\omega^\delta$ 得

$$
J_{f^\gamma_\beta}(W_\delta)=W_\delta,\qquad
J_{f^\gamma_\beta}(U)=W_\gamma .
$$

若 $W_\gamma=W_\delta$，图的单射性给出 $W_\delta=U$，矛盾。因此 $d$ 个最终值两两不同。

## 4　所有编码都相同

对每个固定的 $\gamma$ 以及所有充分大的 $\beta$，

$$
c(W_\gamma)=J_{f^\gamma_\beta}(c(U)).
$$

右边的图临界点为 $r_\beta\ge\beta$，固定 $V_\beta$ 的每个元素。因此两边在 $V_\beta$ 中的截断都等于 $c(U)\cap V_\beta$。让 $\beta$ 共尾增加得到 $c(W_\gamma)=c(U)$。证毕。

第 1 节的证明只处理具体链，可与 Goldberg 的 [Measurable cardinals and choiceless axioms](https://arxiv.org/pdf/2106.05916) 第 4 节关于良基滤子的更一般结论对照。这里的稳定化没有引用额外选择原则。
