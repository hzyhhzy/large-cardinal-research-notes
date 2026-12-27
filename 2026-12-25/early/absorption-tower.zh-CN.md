# 多层吸收与自下标吸收塔

> [早期草稿](README.md) · 关于 ZF 中普通 Berkeley 的结论，以[后来的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)为准。

这是一个候选公理。本文证明它的模型下界和一个会导致矛盾的变种，没有证明候选公理一致。背景取无选择的二阶集合论，允许用类参数做分离和替代。一个类关系 $J(\xi,i,x,y)$ 同时编码所有嵌入 $j^\xi_i(x)=y$。

## 1　层数与每层的嵌入数

层号为 $\xi$，层内序号为 $i$。每一层的 $i$ 都遍历全体序数。$J_{<\xi}$ 是把第一坐标限制到 $\xi$ 以下的一个谓词。对每层要求

$$
\begin{aligned}
j^\xi_i &: (V,\in,J_{<\xi})\longrightarrow(V,\in,J_{<\xi})
             \quad\text{初等},\\
\operatorname{crit}(j^\xi_i)&=\kappa_\xi,\\
j^\xi_i\circ j^\xi_t&=j^\xi_t\qquad(i<t).
\end{aligned}
$$

各层的临界点严格递增，$\xi<\kappa_\xi$。不同层之间只加一条等式

$$
\boxed{\quad j^\xi_{\kappa_\eta}(\kappa_\xi)=\kappa_\eta
       \qquad(\xi<\eta).\quad}
$$

它要求每个高层临界点都是所有低层跳跃函数的不动点。上层图 $k=j^\eta_t$ 固定较早的层号，故还有

$$
k(j^\xi_i(x))=j^\xi_{k(i)}(k(x))\quad(\xi<\eta).
$$

在有限层只需对相邻两层规定方框中的等式。若 $\kappa_\eta$ 已是第 $\xi$ 层的跳跃不动点，$\xi<\eta$，用第 $\eta$ 层把它送到 $\kappa_{\eta+1}$，由带谓词的初等性，后者仍是第 $\xi$ 层的不动点。极限层直接使用方框中的条件，不能规定临界点连续取上确界。例如 $\sup_{n<\omega}\kappa_n$ 有可数余终性，不可能是新的临界点。

记 $A_n$ 为共 $n$ 层的版本，$A_{\mathrm{Ord}}$ 允许层号遍历全体序数。[前一篇文稿](absorption-symmetry.zh-CN.md)的 $T_n$ 计数的是第二层内的图数，两种下标含义不同。

## 2　一个基数包住所有层

称不可数基数 $\Delta$ 为**自下标吸收塔基数**，若有上述 $\Delta$ 层结构，且

$$
\kappa_\xi<\Delta,\qquad
j^\xi_\Delta(\kappa_\xi)=\Delta\qquad(\xi<\Delta).
$$

也可以把 $\kappa_\Delta=\Delta$ 作为记号约定，将跨层等式的范围统一写成 $\xi<\eta\le\Delta$。只有 $\xi<\Delta$ 时才有第 $\xi$ 层。

## 3　模型下界

**截断引理。** 若 $\lambda$ 是某些初始层共同的跳跃不动点，且这些层号都小于 $\lambda$，则这些层中所有 $i<\lambda$ 的图都固定 $\lambda$。事实上

$$
j^\xi_i(\lambda)
=j^\xi_i(j^\xi_\lambda(\kappa_\xi))
=j^\xi_\lambda(\kappa_\xi)=\lambda .
$$

因此可将相应图限制到 $V_\lambda$。带谓词的初等性由相对化公式得到。这里 $J_{<\xi}$ 作为单个关系限制到 $V_\lambda$，连同所有较早层的下标一起保留。

上述 $\lambda$ 是某个临界点的初等像，因此是不可数正则基数。此外，没有从任何 $V_\rho$ 的子集到 $\lambda$ 的共尾映射，其中 $\rho<\lambda$。这一性质在临界点处成立，因为若有共尾映射，可先用正则性将值域重新编号成满射。施行相应嵌入时输入和值都逐点固定，满射的目标却变大，矛盾。该性质是集合语言的一阶性质，故传给 $\lambda$。这保证了以所有子集作类时的替代公理，因无界输出秩会给出上述共尾映射。

**定理 1。** $A_{n+1}$ 给出 $A_n$ 的传递模型，$n\ge1$。取 $\lambda=\kappa_n$，截断到前 $n$ 层即可。

**定理 2。** 若存在自下标吸收塔基数 $\Delta$，则

$$
\boxed{(V_\Delta,\mathcal P(V_\Delta))\models A_{\mathrm{Ord}}.}
$$

取 $\lambda=\Delta$ 用截断引理。在该模型内，层号和层内下标都遍历内部全体序数。同一个截断模型还可按任意内部序数截取初始层。

**额外结论。** 该模型里的每层还满足上一版的自下标反射平稳性。固定 $\xi<\Delta$。用第 $\xi+1$ 层的任意一张图作为保持第 $\xi$ 层的对称嵌入。由[前文第 2 节](absorption-symmetry.zh-CN.md)的正规测度论证，第 $\xi$ 层的对角反射类 $D_\xi$ 在 $\kappa_{\xi+1}$ 以下平稳。再用 $j^{\xi+1}_\Delta$ 将 $\kappa_{\xi+1}$ 送到 $\Delta$，得到 $D_\xi\cap\Delta$ 在 $\Delta$ 中平稳。这里相应的有界递归和集合平稳性均能用下层谓词一阶表达。

以上是条件性的模型存在结论。对相应的递归公理化版本，在通常能形式化语法的背景下给出一致性下界。没有由此得到候选自身的相对一致性上界。

## 4　不能加上同名顶层

若还要求存在第 $\Delta$ 层，它的临界点为 $\Delta$，且保存整个带层号的 $J_{<\Delta}$，便直接矛盾。因为 $\Delta$ 是该谓词中第一个没有出现的层号，在扩张结构中无参数可定义。这样的初等自嵌入必须固定 $\Delta$，临界点条件却要求移动它。

这也是区分“第 $\Delta$ 列”和“第 $\Delta$ 层”的原因。候选只使用各层的第 $\Delta$ 列。
