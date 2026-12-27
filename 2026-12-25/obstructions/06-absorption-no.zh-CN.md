# 吸收行的三角等式与第二层末图的反证

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

在 ZF 中工作，沿用[统一回应 UR](../main/00-baseline.zh-CN.md)与[末图](../main/01-terminal.zh-CN.md)的定义。这里只用吸收行，不要求任意下标重排，也不用在 $V_h$ 以上点名额外参数。

**结论。** 若 $\mathrm{UR}(h)$ 由统一表 $T$ 和端点测度 $U$ 见证，则

$$
\{\alpha<h:\neg \mathrm{UR}(\alpha)\}\in U.
$$

特别地，$E_2(h)$ 已经矛盾，包含它的 $E_\omega(h)$ 等加强亦然。下文还指出为何这不直接反驳 $\mathrm{UR}(h)$。

## 一　只需三个下标

固定一行 $k_i$，记 $d=\operatorname{crit}(k_i)$，$b_i=k_i(d)$。对 $s<t<h$ 令

$$
H_{s,t}=k_s^+(k_t).
$$

右边把 $k_t$ 当成 $V_h$ 中有序对组成的图，$k_s^+$ 是[自动的第一层初等提升](../main/03-one-lift.zh-CN.md)。因而 $H_{s,t}$ 是 $V_h$ 上的初等自嵌入，且 $\operatorname{crit}(H_{s,t})=b_s$。实际只需用到它在有界秩段内的行为。为使运算的类型清楚，记 $H_{s,t}^+(X)=\bigcup_{\alpha<h}H_{s,t}(X\cap V_\alpha)$。对任意 $X\subseteq V_h$ 有

$$
H_{s,t}^+(X)\cap V_{H_{s,t}(\alpha)}
=H_{s,t}(X\cap V_\alpha).
$$

应用图的求值公式和同行吸收得到

$$
H_{s,t}\circ k_s=k_s\circ k_t=k_t,\qquad H_{s,t}(b_s)=b_t.
$$

这条复合等式还自动提升为 $H_{s,t}^+\circ k_s^+=k_t^+$，因为 $k_s[\mathrm{Ord}\cap h]$ 在 $h$ 中共尾，可以沿此子列取并。行所固定的输入 $p$ 也满足 $H_{s,t}^+(p)=p$。

若 $s<t<u$，对 $k_t\circ k_u=k_u$ 应用 $k_s^+$，便有

$$
H_{s,t}\circ H_{s,u}=H_{s,u}.
$$

另一方面，$H_{s,t}^+(H_{s,u})=H_{s,t}^+(k_s^+(k_u))=k_t^+(k_u)=H_{t,u}$。将这个等式应用于图的求值，有

$$
\boxed{H_{s,u}=H_{t,u}\circ H_{s,t}.}
$$

尤其对每个 $\alpha<h$，

$$
H_{s,t}(\alpha)>\alpha
\quad\Longrightarrow\quad
H_{s,u}(\alpha)>H_{t,u}(\alpha).
$$

这里没有把两张图的应用误当作复合。第一步的同首标吸收和第二步的求值恰好各用一次。

## 二　任意可数完备超滤都可以推迟到几乎不动

对 $h$ 上任意可数完备超滤 $W$，存在 $a<h$，使得对全部 $a\le s<t<h$ 同时成立

$$
\{\alpha<h:H_{s,t}(\alpha)=\alpha\}\in W.
$$

反设对任意晚的起点都有坏对。递归选取一串 $s_n<t_n\le s_{n+1}$，每次取符合要求的字典序最小坏对。由 $H_{s_n,t_n}\circ H_{s_n,s_{n+1}}=H_{s_n,s_{n+1}}$（严格不等时），$H_{s_n,t_n}$ 移动的点也被 $H_{s_n,s_{n+1}}$ 移动。取 $u>\sup_n s_n$，满足 $u<h$。在全部移动集的交中取一个 $\alpha$，它存在于可数完备性。于是

$$
H_{s_0,u}(\alpha)>H_{s_1,u}(\alpha)>H_{s_2,u}(\alpha)>\cdots ,
$$

矛盾。这里只用了一次可数交和规范递归，不使用相依选择。

若原行本就给在更高的秩段上，同一个证明也可以直接应用于更高的序数。对共同固定序数上的可数完备超滤，还可把三角等式与[具体下降链引理](../main/24-many-measures.zh-CN.md)结合，得所有充分晚的 $H_{s,t}$ 都固定该超滤本身。低处版本只主张几乎处处固定点，已足够下文使用。

## 三　统一表的图不可能局部捕获

记 $X_h=V_{h+1}$。若 $Z\subseteq X_h$，称 $Z$ 可局部捕获，若有可数完备超滤 $W$ 在 $h$ 上和一列 $w_\alpha\subseteq V_{\alpha+1}$，使

$$
X\in Z\quad\Longleftrightarrow\quad
\{\alpha<h:X\cap V_\alpha\in w_\alpha\}\in W.
$$

把 $T$ 的图写成 $Z=\{\langle p,T(p)\rangle_*:p\in X_h\}$，以有限标记将每对 $V_h$ 子集合并成一个 $V_h$ 子集。行 $T(p)$ 用三元组 $(i,x,y)$ 编码。也可以仅保留表在各输入所指定的列 $i\mapsto b_i$ 的图。

若 $Z$ 可局部捕获，把 $w$ 的整张函数图编码为一个输入 $p\subseteq V_h$。用该表自身的行 $T(p)$ 构造 $H_{s,t}$。对所有充分晚的 $s<t$，令 $H=H_{s,t}$。对 $W$ 几乎所有 $\alpha$，$H(\alpha)=\alpha$。这些 $\alpha$ 上有 $H(w_\alpha)=w_\alpha$，因为 $H^+(p)=p$，且 $w_\alpha\in V_h$。因此对每个 $X\in X_h$，

$$
X\cap V_\alpha\in w_\alpha
\quad\Longleftrightarrow\quad
H^+(X)\cap V_\alpha\in w_\alpha
$$

在 $W$ 几乎处处成立。即 $X\in Z\iff H^+(X)\in Z$。

现取充分晚的后继下标 $s$ 和 $t>s$。由于 $b_s$ 为封闭高度且 $b_s\ge s$，有 $s<b_s$。又 $d<b_s$，故 $H$ 固定 $s,d$。$H^+$ 与前述有限标记编码相容，固定 $p$，且保持 $Z$ 的成员关系。由函数图的唯一性，$H^+(T(p))=T(p)$。从 $(s,d,b_s)\in T(p)$ 得 $(s,d,H(b_s))\in T(p)$，从而 $H(b_s)=b_s$。这与 $H(b_s)=b_t>b_s$ 矛盾。

故一张 UR 统一表的图连这种弱的局部捕获都不可能具有。此处不需要 $W$ 与端点测度 $U$ 相同。

## 四　小位置几乎处处都能局部捕获

断言 $\mathrm{LCP}(\alpha)$ 表示每个 $Z\subseteq V_{\alpha+1}$ 均可局部捕获。若 $\mathrm{UR}(h)$，则

$$
\{\alpha<h:\mathrm{LCP}(\alpha)\}\in U.
$$

反设有 $U$ 大集在其中捕获失败。按[第一层提升的局部取值](../main/03-one-lift.zh-CN.md)，可一次在 $U$ 大集 $S$ 上选到各处的反例 $Z_\alpha$，其余位置填空。这里 $Z_\alpha$ 全是 $V_h$ 中的元素。用新输入同时编码 $S$ 和整列 $Z_\alpha$，取其回应行的临界点 $d$。端点集与 $S$ 相交且该行保持 $S$，故 $d\in S$。

取这行的任一图 $k$，置

$$
W=\{A\subseteq d:d\in k(A)\}.
$$

它是 $d$ 上的正规测度。取 $w=\langle Z_\alpha:\alpha<d\rangle$，由整列的谓词被保持可知 $k(w)(d)=Z_d$。对每个 $X\subseteq V_d$，有 $k(X)\cap V_d=X$。代入定义即得

$$
\{\alpha<d:X\cap V_\alpha\in Z_\alpha\}\in W
\quad\Longleftrightarrow\quad X\in Z_d.
$$

这直接捕获了反例 $Z_d$。故引理得证。

## 五　结论和边界

由第三节与第四节，端点测度 $U$ 几乎处处满足 $\neg\mathrm{UR}(\alpha)$。而[第二层末图的反射](../main/01-terminal.zh-CN.md)恰好要求在其端点测度下几乎处处满足 $\mathrm{UR}(\alpha)$。因此

$$
\boxed{\mathrm{ZF}\vdash \neg\exists h\ E_2(h).}
$$

事实上第二层末图只要给其中任意一行即可。以上不从 $\mathrm{UR}(h)$ 推出 $\mathrm{LCP}(h)$，只在几乎所有较小位置证明捕获。因此尚未直接反驳 $\mathrm{UR}(h)$。若只给出一个临界点 $d$ 而没有同行共尾端点，亦不能直接将该 $d$ 放进第四节的大集。
