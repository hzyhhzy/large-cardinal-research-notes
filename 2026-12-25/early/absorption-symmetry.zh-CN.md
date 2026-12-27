# 吸收族的初等对称性

> [早期草稿](README.md) · 关于 ZF 中普通 Berkeley 的结论，以[后来的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)为准。

以下是一个新候选及其条件推论。尚未证明它一致，也没有证明它矛盾。背景取无选择的二阶集合论，集合部分满足 ZF，允许用类参数做分离和替代。初等性可以用相应语言的公式模式表述。这里说的“对称”是初等自嵌入，不要求满射。

## 1　只加一张图

沿用[真类长度的吸收族](stationary-class-absorption.zh-CN.md)。以一个三元类谓词 $J(i,x,y)$ 编码 $j_i(x)=y$，其中 $i$ 遍历全体序数。每个 $j_i:V\to V$ 对纯集合语言初等，且

$$
\operatorname{crit}(j_i)=\kappa,\qquad j_i\circ j_t=j_t\quad(i<t).
$$

令 $a_i=j_i(\kappa)$。因为 $j_i(a_t)=a_t$，所以 $a_i<a_t$。令 $S=\{i:a_i=i\}$。

新条件是存在一个初等嵌入

$$
k:(V,\in,J)\longrightarrow(V,\in,J),\qquad
\delta=\operatorname{crit}(k)\in S .
$$

称这个版本为 $T_1$。它不必另加任何平稳性假设就能给出下面的模型下界。若还想保留旧原则在整个 $V$ 中的结论，可把旧原则与 $T_1$ 合取。

从带谓词的初等性可得

$$
k(j_i(x))=j_{k(i)}(k(x)).
$$

当 $i<\delta$ 时 $k$ 与 $j_i$ 交换。在第 $\delta$ 行，$k$ 把这一行搬运到第 $k(\delta)$ 行。等价的整行搬运写法是

$$
\bigcup_\rho k(j_i\restriction V_\rho)=j_{k(i)}.
$$

这是通过对每个集合秩上的限制映射使用初等性得到的。定义采用完整的带谓词初等性，单独的逐点等式没有在此被假定为充分条件。

保持一个指定类谓词的思路可参照 Bagaria、Koellner 和 Woodin 的 [Large Cardinals Beyond Choice](https://par.nsf.gov/servlets/purl/10149501)。这里特定的吸收族、临界点条件以及下述层级是本文研究的组合。

## 2　一次对称性推出整段反射

旧原则 $T_0$ 要求存在一个吸收族，其下列对角类 $D$ 平稳。记

$$
S_0=S,\qquad S_{\xi+1}=\{\lambda\in S_\xi:S_\xi\cap\lambda\text{ 在 }\lambda\text{ 中平稳}\}.
$$

非零极限处取交。令 $D$ 为满足 $\lambda\in S$ 且对每个 $\xi<\lambda$ 均有 $\lambda\in S_\xi$ 的序数类。对给定 $\lambda$，只需在 $\lambda+1$ 上做集合递归，故这些判断都可用 $J$ 一阶定义。集合上的平稳性指与每个闭无界子集相交。

**定理 1。** 在 $T_1$ 下，$\delta\in D$，且 $D\cap\delta$ 属于 $\delta$ 上的一个正规测度。

取 $U=\{X\subseteq\delta:\delta\in k(X)\}$。这是非主、$\delta$ 完备的正规超滤。完备性来自 $k$ 固定长度小于 $\delta$ 的下标。对测度一集上的退行函数 $g$，$k(g)(\delta)<\delta$ 被 $k$ 固定，对应的纤维为测度一集，故正规。每个闭无界 $C\subseteq\delta$ 都属于 $U$，因为 $C\subseteq k(C)$ 且 $k(C)$ 闭。

对 $\xi<\delta$ 归纳证明 $\delta\in S_\xi$。起点来自定义。若 $\delta\in S_\xi$，则由 $k(\xi)=\xi$ 及带谓词初等性，

$$
k(S_\xi\cap\delta)=S_\xi\cap k(\delta)\ni\delta .
$$

于是 $S_\xi\cap\delta\in U$，特别地它平稳。这就完成后继步。极限步直接取交。故 $\delta\in D$。最后再用一次

$$
k(D\cap\delta)=D\cap k(\delta)\ni\delta .
$$

这里没有把 $\delta$ 完备性误用到 $\delta$ 个集合的普通交上。

**定理 2。** $T_1$ 推出 $(V_\delta,\mathcal P(V_\delta))$ 是 $T_0$ 的模型。

$\delta$ 是不可数正则基数。若 $\rho<\delta$，从 $V_\rho$ 的任何子集都不能共尾映到 $\delta$。否则先用正则性将值域递增重编号成 $\delta$，再施行 $k$。所得满射的定义域逐点固定，值也逐点固定，却应满射到 $k(\delta)>\delta$，矛盾。因此对任意外部类参数也有秩界所需的替代公理。其余基本公理由极限秩封闭性及使用全部子集作类得到。

因为 $a_\delta=\delta$，每个 $i<\delta$ 都有 $j_i(\delta)=\delta$。限制到 $V_\delta$ 就得到内部全体序数下标的吸收族。对 $\lambda<\delta$，计算 $D$ 所用的子集和有界递归均与外部一致。内部任意闭无界序数类就是外部的一个闭无界子集 $C\subseteq\delta$，故与 $D\cap\delta$ 相交。

因此 $T_1$ 证明 $T_0$ 有模型，并证明 $\operatorname{Con}(T_0)$。这不等于说 $D\cap\delta$ 在整个宇宙中无界，也没有要求 $U$ 是 $V_\delta$ 的元素。

## 3　同一种构造可继续上推

对 $n\ge1$，把辅助图换成 $n$ 张对 $(V,\in,J)$ 初等的图 $k_0,\ldots,k_{n-1}$，共同临界点 $\delta\in S$，且 $k_r\circ k_s=k_s$ 对所有 $r<s<n$ 成立。这给出 $T_n$。

**定理 3。** $T_{n+1}$ 推出 $T_n$ 有模型。取 $\lambda=k_n(\delta)$。由 $\delta\in S$ 及 $k_n$ 的初等性得 $\lambda\in S$，故下层 $j_i$（$i<\lambda$）均固定 $\lambda$。上层前 $n$ 张图也固定 $\lambda$，因为它们吸收第 $n$ 张图。限制到 $V_\lambda$ 后，上层图对带有下层关系的结构初等，这可由相对化公式逐一验证。用 $\lambda=k_n(\delta)$ 传递第 2 节的正则性及无共尾映射性质，便得到全二阶模型。

用同样的方式也能让上层图由全部序数下标。若上层的 $R=\{t:k_t(\delta)=t\}$ 平稳，则外部已有 $R\subseteq D$，因为 $\delta\in D$ 且每个 $k_t$ 保持 $D$ 的定义。此时整个宇宙中的旧平稳类结论也被保留。

以上均为单向模型下界。在递归公理化、足以使用第二不完备定理的共同背景下，若较弱理论一致，它不能证明这里给出的相应较强存在原则。尚无这些新原则的相对一致性上界。

## 4　直接套用旧过渡图会矛盾

旧过渡图 $H_{\delta t}$（$t>\delta$）有临界点 $\delta$，并满足 $H_{\delta t}\circ j_\delta=j_t$、$H_{\delta t}(\delta)=a_t$。若它还能充当新图 $k$，则

$$
j_t=j_{a_t}\circ k .
$$

若 $a_t=t$，单射性立即给出 $k=\mathrm{id}$。若 $a_t>t$，则 $j_t\circ j_{a_t}=j_{a_t}$。代入上式并左消去 $j_{a_t}$ 得 $k\circ j_{a_t}=\mathrm{id}$，但在 $\kappa$ 处左边的值至少为 $a_{a_t}>\kappa$。两种情况均矛盾。

这个反证只排除了旧图的直接复用。一般的新图没有 $k\circ j_\delta=j_t$ 这个要求。
