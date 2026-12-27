# 全参数平稳对称塔的反证检验

> [早期草稿](README.md) · 关于 ZF 中普通 Berkeley 的结论，以[后来的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)为准。

沿用[定义与第一次反证](parameter-symmetry.zh-CN.md)。固定 $\mathsf{PS}$ 的全塔 $J$，共同终点类记为 $A$。平稳性对给定二阶宇宙的所有闭无界类检验。对集合高度 $h$ 说“真平稳”时，指对每个闭无界子集 $C\subseteq h$ 检验，包括不在 $V_h$ 中的集合。全文不用选择公理。

以下证明了跨行反射、统一选择的障碍以及一个只差平稳性检验范围的局部原则。没有得出 $\mathsf{PS}$ 的矛盾或相对一致性。

## 1　吸收将全局平稳性准确搬到临界点

令 $(F_i)$ 是一行回应，共同临界点为 $e$，记

$$
c_i=F_i(e),\qquad T=\{i:c_i=i\},\qquad
B=\{\lambda>0:\lambda\text{ 为极限序数且 }\forall i<\lambda\ (c_i<\lambda)\}.
$$

$c_i$ 严格递增且 $c_i\ge i$。$B$ 是闭无界类。在每个 $\lambda\in B$，$c_i$（$i<\lambda$）在 $\lambda$ 内共尾。

**引理 1。** 若每个 $F_i$ 都保持序数类 $R$，则

$$
R\text{ 平稳}\quad\Longrightarrow\quad
R\cap e\text{ 真平稳，且每个 }R\cap c_t\text{ 真平稳}.
$$

反过来，若 $T$ 平稳，则 $R\cap e$ 真平稳也推出 $R$ 平稳。

**证明。** 假设 $D\subseteq e$ 闭无界且避开 $R$。令 $D_t=F_t(D)$，它在 $c_t$ 中闭无界且避开 $R$。因 $D\subseteq D_t$ 且 $e<c_t$，有 $e\in D_t$。当 $i<t$ 时，吸收给出 $F_i(D_t)=D_t$，所以

$$
\{c_i:i<t\}\subseteq D_t.
$$

任给 $\lambda\in B$，取 $t>\lambda$。$\lambda$ 是 $D_t$ 在 $c_t$ 内的极限点，故 $\lambda\notin R$。于是整个 $B$ 避开 $R$。这证明了第一步，且不需要 $T$ 平稳。再将集合平稳性判断沿 $F_t$ 搬运，即得每个 $c_t$ 处的结论。

反过来，给定闭无界类 $C$，取 $\lambda\in T$ 为 $C$ 的极限点。因 $R\cap\lambda$ 真平稳，必与 $C\cap\lambda$ 相交。证毕。

特别地，若第一行 $(K_i)$ 的终点类 $S$ 平稳，第二行 $(F_i)$ 保持第一行的代码，则

$$
\boxed{\quad \forall t\quad S\cap c_t\text{ 真平稳}.\quad}
$$

因此若 $S$ 在自身成员处均不反射，则所有 $c_t$ 都在 $S$ 之外。两行不交在这种情况下与强烈的单向反射同时发生。

## 2　不自反射点会被整段后继嵌入固定

**引理 2。** 若 $F_i$ 保持 $R$，$\lambda\in B\cap R$ 且 $R\cap\lambda$ 不平稳，则每个 $i<\lambda$ 都有 $F_i(\lambda)=\lambda$。

**证明。** 对 $i<t<\lambda$，$F_i(c_t)=c_t$，故 $F_i[\lambda]\subseteq\lambda$。若 $F_i(\lambda)>\lambda$，任取避开 $R$ 的闭无界集 $D\subseteq\lambda$。$F_i[D]$ 在 $\lambda$ 内共尾，于是 $\lambda\in F_i(D)$，但 $F_i(D)$ 应避开 $R$，矛盾。这里只在单个 $\lambda$ 处取一次 $D$。

这里用到的闭包点反射论证也可参照 Goldberg 的 [Measurable cardinals and choiceless axioms，Lemma 4.9](https://arxiv.org/pdf/2106.05916#page=20)。本文的 $B$ 同时适用于全部 $i<\lambda$，由吸收等式直接得到。

## 3　不能在平稳多个点上统一选择避开的闭无界集

**定理 1。** 给定任意平稳序数类 $R$。假设在某类 $W\subseteq R$ 上，有一个类关系同时编码每个 $\lambda\in W$ 的闭无界集 $D_\lambda\subseteq\lambda$，满足 $D_\lambda\cap R=\varnothing$。那么 $W$ 不平稳。

**证明。** 把 $R,W$ 和整个序列打包，取保持这些参数的回应行 $F$。若 $W$ 平稳，取 $\lambda\in W\cap B$ 且 $\lambda>e$。引理 2 给出每个 $i<\lambda$ 都固定 $\lambda$，从而固定 $D_\lambda$。

给定 $\alpha<e$，令 $\beta$ 为 $D_\lambda$ 中超过 $\alpha$ 的最小序数。每个 $i<\lambda$ 固定 $\beta$。若 $\beta\ge e$，取 $i<\lambda$ 使 $c_i>\beta$，得到

$$
\beta=F_i(\beta)\ge F_i(e)=c_i>\beta.
$$

故 $D_\lambda\cap e$ 在 $e$ 内闭无界，与引理 1 的 $R\cap e$ 真平稳矛盾。

事实上，同一论证对任意统一给出的闭无界集序列都表明，在满足引理 2 条件的 $\lambda>e$ 处，$e\in D_\lambda$，进而每个 $c_i$（$i<\lambda$）都在 $D_\lambda$ 中。若给出的是非空的候选族，只要每个候选族的交仍含有统一指定的闭无界集，也会有同样的矛盾。例如每处同时给出长度小于 $\lambda$ 的非空序列，且 $\lambda$ 不可数正则时，取交即可。

这个障碍不需要先假设最小模型。任取由不可数正则基数组成的平稳类 $R$，令

$$
W=\{\lambda\in R:R\cap\lambda\text{ 不平稳}\}.
$$

$W$ 必平稳。否则取闭无界 $C$ 避开 $W$，取 $R$ 中属于 $C$ 的极限点的最小 $\lambda$。$R\cap\lambda$ 平稳，而 $C$ 的极限点在 $\lambda$ 内闭无界，因为 $\lambda$ 不可数正则。于是已有更小的这样的点，矛盾。这证明 $W$ 上处处都有避开的闭无界集，但定理 1 排除了在任何平稳子类上同时挑选它们。这个推论是选择失败，不能直接当作无选择背景自身的矛盾。

## 4　局部原则只差哪些闭无界集

对高度 $h$、塔代码 $J_h$、附加谓词 $X\subseteq V_h$ 和局部回应行 $E$，称其终点类可定义平稳，若它遇到每个在

$$
(V_h,\in,J_h,X,E)
$$

中由一阶公式和任意有限个 $V_h$ 中的参数定义的闭无界子集。允许用整行 $E$ 定义检验集。写 $\mathsf{PS}_{\rm def}$ 表示保留原来的所有谓词量词和回应条件，只把最终的平稳性检验限制到上述范围。集合结构的满足关系使这个局部要求可在外部一阶表述。

**定理 2。** 假设 $\mathsf{PS}$。给定任意一行 $K$，其共同临界点为 $d$，终点类 $S$ 平稳。则

$$
\boxed{\quad(V_d,\mathcal P(V_d))\models\mathsf{PS}_{\rm def}
\quad\text{且使用原塔 }J_d.\quad}
$$

**证明。** 若 $S$ 在其某个成员处真平稳反射，由[参数搬运引理](parameter-symmetry.zh-CN.md)已得到完整的 $\mathsf{PS}$。以下设 $S$ 在其任何成员处都不反射。

任取 $X\subseteq V_d$。取保持 $K$ 整行、$X$ 以及 $d$ 的第二行 $F$。可确保其临界点 $e>d$，因为固定 $d$ 且 $F_i(e)$ 无界排除了 $e\le d$。取 $\lambda\in S\cap B$ 大于 $e$。由引理 2 各 $F_i$（$i<\lambda$）均固定 $\lambda$。令

$$
Y=K_\lambda(X),\qquad E=K\restriction V_\lambda .
$$

这里 $E$ 同时限制列号、输入、输出。由吸收，$E$ 是对 $Y$ 的局部回应。又因 $F_i$ 保持 $K$ 并固定 $\lambda,X$，各 $F_i$ 都固定 $Y,E,J_\lambda$。

设 $D$ 是 $(V_\lambda,\in,J_\lambda,Y,E)$ 中用参数 $p\in V_\lambda$ 定义的闭无界子集。把有限元组打包进 $p$ 即可。取 $s<\lambda$ 使 $c_s>\operatorname{rank}(p)$。对任意 $s<t<\lambda$，使用过渡图在该秩上的集合版本

$$
H_{st}=F_s(F_t\restriction V_\lambda).
$$

两张图都固定结构代码，故 $H_{st}$ 是上述结构的初等自嵌入。它临界点为 $c_s$，并把 $c_s$ 送到 $c_t$。前者由临界点定义的搬运得到，后者由 $F_s(c_t)=c_t$ 得到。它固定参数 $p$，故保持 $D$ 的定义。

对每个 $\alpha<c_s$，$D$ 中超过 $\alpha$ 的首个点被所有这些 $H_{st}$ 固定，因而必小于 $c_s$，否则取 $c_t$ 超过该点即矛盾。故 $D\cap c_s$ 在 $c_s$ 中闭无界。由引理 1，$S\cap c_s$ 真平稳，所以 $D$ 遇到 $S\cap\lambda$。这证明局部行 $E$ 的可定义平稳性。

最后把“存在可定义平稳的回应”沿 $K_\lambda$ 拉回。因 $K_\lambda(d)=\lambda$、$K_\lambda(X)=Y$ 且 $K_\lambda(J_d)=J_\lambda$，得到高度 $d$ 上对原来 $X$ 的回应。这里没有要求 $E$ 本身是某个较低代码的像。证毕。

由于可将任意闭无界类打包为第一行的参数，按[前一文稿定理 2](parameter-symmetry.zh-CN.md)的论证，满足本定理的 $d$ 形成平稳类，确切说每个闭无界类内都能找到这样的 $d$。

## 5　还缺什么

在没有更小满类 $\mathsf{PS}$ 秩模型的情形下，每个这样的 $d$ 都有某个 $X\subseteq V_d$ 没有真平稳的回应。定理 2 对这个 $X$ 给出的行，终点必定不平稳，却无法用包含整行和 $X$ 的语言及任意内部集合参数定义一个避开它的闭无界集。外部的见证集属于 $\mathcal P(V_d)$，一般不属于 $V_d$；将它作为新谓词重新提问会更换回应行。

完整反证可由以下任一路线完成。其一，在无选择条件下对某个平稳 $R$ 的平稳多个不反射点构造定理 1 排除的统一选择。其二，使用吸收行的额外结构，将定理 2 中至少一个高度上的局部结论提升到对全部闭无界集的检验。一般的平稳集分解定理不直接给出这种选择或提升。
