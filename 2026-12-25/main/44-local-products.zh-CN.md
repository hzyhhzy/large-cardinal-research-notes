# 44　将分散的局部移动合成一个极限作用

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

[第 43 篇](43-row-star-no.zh-CN.md)用了一个可同时移动大量点的作用。这里直接从**任意**吸收行构造类似作用，分析它为何在关键处还少一步。

取封闭高度 $L$，一条 $V_L$ 上的吸收行 $k_i$，临界点 $d$，$b_i=k_i(d)$。给一个端点 $\lambda=b_\lambda$，写 $S=\{i:b_i=i\}$。在大家都固定的 $V_{b_u}$ 上运算，其中 $u>\lambda$。对 $s<t\le\lambda$ 记

$$
H_{s,t}=k_s(k_t\restriction V_{b_u}).
$$

它们的临界点是 $b_s$，将 $b_s$ 送到 $b_t$，且满足

$$
H_{s,t}k_s=k_t,\qquad H_{s,v}=H_{t,v}H_{s,t}\quad(s<t<v).
$$

这里及以下把图限制到共同工作高度，证明见[三角等式](../obstructions/06-absorption-no.zh-CN.md)。

## 一　交换和每个序数只发生有限多次移动

若 $s<t<p<q\le\lambda$，则

$$
H_{s,t}k_p=H_{s,t}k_s k_p=k_t k_p=k_p.
$$

因此 $H_{s,t}$ 通过自然加号作用保持 $H_{p,q}$ 的图。可在更高一个共同固定的秩段直接计算

$$
H_{s,t}\big(k_p(k_q\restriction V_{b_u})\big)
=k_p(k_q\restriction V_{b_u}).
$$

特别地，两个过渡图交换。此处需 $t<p$，相邻区间共用端点时不能照用。

令 $I=S\cap\lambda$，$J_i=H_{i,i+1}$ 对 $i\in I$。每个 $i$ 是封闭高度，不会有两个相邻的下标，因此 $J_i$ 两两交换。它们固定 $\lambda$ 和每个 $k_\lambda(x)$，并满足 $J_i(i)=b_{i+1}>i$。

对每个序数 $a<b_u$ 定义

$$
\sigma(a)=\{i\in I:J_i(a)>a\}.
$$

**这是有限集。** 当 $s$ 递增趋于 $\lambda$ 时，$H_{s,\lambda}(a)$ 不增，因为

$$
H_{s,\lambda}(a)=H_{t,\lambda}(H_{s,t}(a))\ge H_{t,\lambda}(a).
$$

若 $s\in\sigma(a)$，取 $t=s+1$ 就有严格不等式。序数的不增列只能严格下降有限次。

## 二　对任意序数关系有效的极限

对有限 $F\subseteq I$，令 $J_F$ 为相应 $J_i$ 的复合，次序任意。设

$$
g(a)=J_{\sigma(a)}(a)\quad(a<\lambda).
$$

对每个 $a$，只要 $F$ 包含 $\sigma(a)$，就有 $g(a)=J_F(a)$，因为额外的项可以先作用。故 $g$ 严格递增。对 $i\in I$，其他 $J_s$ 固定 $i=b_i$，故 $g(i)=b_{i+1}>i$。

对任意有限元序数关系 $R\subseteq\lambda^n$，定义

$$
\vec a\in\Phi(R)\quad\Longleftrightarrow\quad
\vec a\in J_F(R)\quad\text{对所有足够大的有限 }F\subseteq I .
$$

“足够大”指包含某个有限集。此处只须包含 $\bigcup_{a\in\vec a}\sigma(a)$，此后增加的各项都固定这组参数，故判定稳定。

**定理。** 给定任意一族有限元序数关系 $R_a$，有

$$
g:(\lambda,<,(R_a)_a)\longrightarrow
(\lambda,<,(\Phi(R_a))_a)
$$

初等。对任何固定的一阶公式 $\varphi$，其在右侧结构中用任意原样参数 $\vec z$ 的真值，也等于用 $J_F(R_a)$ 和原样参数 $\vec z$ 的最终真值。

证明。先证第二项。公式只读有限个关系，原子和布尔情形已有。若 $F$ 已覆盖参数的全部移动下标，则对每个有限 $G\supseteq F$，从第 $F$ 个结构到第 $G$ 个结构有固定这些参数的初等图 $J_{G\setminus F}$。这是因为所有 $J_i$ 固定 $\lambda$，有限个关系及其像都在共同工作高度中。故每个公式的真值在此后稳定。

若存在量词最终为真，取第 $F$ 个结构的最小序数见证 $y$。将 $F$ 扩大为 $F'=F\cup\sigma(y)$。此后所有 $G\supseteq F'$ 都能用同一个见证 $J_{F'\setminus F}(y)$，因为复合可交换。由归纳假设它是极限结构中的见证。若极限结构中有见证，则对它用归纳假设即可反推。因此第二项成立。最后在参数 $\vec a$ 的移动下标全部进入 $F$ 后，$J_F(\vec a)=g(\vec a)$，直接用 $J_F$ 的初等性和第二项得第一项。$\square$

特别地 $\Phi$ 是 $\mathcal P(\lambda)$ 上的布尔代数单射。若 $\alpha<\lambda$ 且 $X\subseteq\lambda$，对截断关系的一阶表达还给出

$$
\Phi(X\cap\alpha)=\Phi(X)\cap g(\alpha).
$$

## 三　恰好缺失的性质

给定 $d$ 上正规测度 $U$，置 $W=k_\lambda(U)$。若 $I\in W$，则每个有限 $J_F$ 固定 $W$，但 $\Phi$ **不保持** $W$ 的判断。实际上

$$
\{X\subseteq\lambda:\Phi(X)\in W\}
=
\Sigma_W\langle W_i:i\in I\rangle,
\qquad W_i=\{Z\subseteq i:i\in J_i(Z)\}.
$$

对 $i\in I$，由 $\sigma(i)=\{i\}$ 得

$$
i\in\Phi(X)\iff i\in J_i(X)\iff X\cap i\in W_i.
$$

最后一步用 $J_i(i)>i$。所以等式成立，而[第 40 篇](40-measure-chain.zh-CN.md)的对角线说明等号右侧一定不同于 $W$。具体说取 $X$ 使 $i\in X\iff i\notin\Phi(X\cap i)$，则 $X$ 与 $\Phi(X)$ 在 $I$ 上判断正相反。

这也给出一个必要条件。若有一族 $\mathcal B\subseteq W$，每个 $B\in\mathcal B$ 的像 $J_F(B)$ **作为整体**随 $F$ 最终恒定，且每个 $W$ 大集都包含某个 $B\in\mathcal B$，则 $I\notin W$。否则每个 $\Phi(B)$ 仍属 $W$，由包含关系和补集就推出 $\Phi$ 保持 $W$，矛盾。

总之，序数及序数关系上的任意一阶检验都已通过。即使如此，也不能把极限自动提升到能在测度层保真的作用。用这一缺失步骤反证普通行自检会是循环论证。
