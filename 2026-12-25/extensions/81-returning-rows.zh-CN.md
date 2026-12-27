# 81　在上次的目标点上重新开始，得到完整的二阶初等性

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇给出[第 80 篇](80-predicate-window.zh-CN.md)之外的一项新机制。两图乘法仍然只约束最底下一层谓词。额外要求是，前一次得到的一批目标允许作为下一次向任意新谓词发起挑战的地方。由这项重启要求，可以证明取并后的图保持两个完整幂集结构之间的全部公式。公理里没有写入这些公式的真值条件。

## 81.1　公理

令 $\Lambda$ 为封闭高度，取非空家族 $\mathscr D$，成员是 $\Lambda$ 中的无界子集。

给定 $D\in\mathscr D$、$P\subseteq V_\Lambda$ 和闭无界 $C\subseteq\Lambda$，存在

$$
\kappa\in D\cap C,\qquad T\in\mathscr D,\qquad T\subseteq D\setminus(\kappa+1),
$$

以及对每个 $i\in T$ 的一张初等图

$$
j_i:(V_\Lambda,\in,P)\to(V_\Lambda,\in,P),
\qquad \operatorname{crit}(j_i)=\kappa,\qquad j_i(\kappa)=i.
$$

要求

$$
i<m\text{ 属于 }T,\quad X\subseteq V_\kappa
\quad\Longrightarrow\quad j_i(j_m(X))=j_m(X).
\tag{1}
$$

称此条件为 $W(\Lambda)$。可先要求整行图作为集合给出，后文还会指出哪部分不必同时选图。$\mathscr D$ 只需是这些挑战可以反复开始的某个族，并未要求它在每个平稳集中稠密。每个成员自动平稳，因为下次挑战可规定任意 $C$。

第 80 篇表明 $\kappa$ 和每个 $i\in T$ 均封闭。判定这些高度的封闭性在 $V_\Lambda$ 内绝对。即使只有一行中的两张图，也能在实际共同临界点 $\kappa$ 得到 $R(\kappa)$。

## 81.2　各个低谓词的像构成相容长列

因为 $j_i$ 固定 $j_m(X)$，将 $X=V_\kappa$ 代入 (1) 得 $j_i(m)=m$。对任意 $X\subseteq V_\kappa$，有

$$
j_m(X)\cap V_\kappa=X.
$$

对这个等式应用 $j_i$ 就有

$$
j_m(X)\cap V_i=j_i(X).
$$

因而可定义集合函数

$$
J:V_{\kappa+1}\to V_{\Lambda+1},\qquad J(X)=\bigcup_{i\in T}j_i(X).
$$

它满足 $J(X)\cap V_i=j_i(X)$，固定 $V_\kappa$ 的所有元素，并且 $J(\kappa)=\Lambda$。

若出发谓词 $P$ 编码了 $Y\subseteq V_\Lambda$，则

$$
J(Y\cap V_\kappa)=Y.
\tag{2}
$$

这是因为 $Y$ 各截段在原有谓词结构中由相应高度定义。即使 $Y$ 事前没有放入谓词，也可以在下一次挑战里放入它，这是下面证明的关键。

## 81.3　所有这些并图都保持全部公式

**定理。** 对同一 $\mathscr D$ 所准许的每一行，均有

$$
\boxed{J:(V_{\kappa+1},\in)\prec(V_{\Lambda+1},\in)}
$$

其中符号指初等嵌入，不要求是包含映射。

对公式复杂度归纳。归纳假设同时包括这份家族的每一行。原子等式和成员关系可在各个 $V_{i+1}$ 的截段上核验。这些截段分别由真正的初等嵌入 $j_i$ 产生。例如若 $J(X)\in J(Y)$，选取高于 $J(X)$ 之秩的 $i\in T$，就有 $j_i(X)=J(X)\in j_i(Y)$。正向若 $X\in Y$，则 $X\in V_\kappa$，图逐点固定这个元素，成员关系仍真。布尔联结词直接处理。

对于存在量词，由小到大用已有见证及归纳假设。反向，设

$$
V_{\Lambda+1}\models\varphi(Y,J(X_1),\ldots,J(X_n)).
$$

把 $Y$ 及全部 $J(X_m)$ 放入一份新谓词。以原行的 $T$ 为下一次的挑战集，得到一个新的临界点 $i\in T$ 及其并图

$$
K:V_{i+1}\to V_{\Lambda+1}.
$$

根据 (2)，$K$ 把这一列高参数的相应 $V_i$ 截段送回原参数。对较短的公式 $\varphi$ 使用**新行**的归纳假设，就有

$$
V_{i+1}\models\varphi(Y\cap V_i,\ j_i(X_1),\ldots,j_i(X_n)).
$$

但旧行的 $j_i$ 限制在 $V_{\kappa+1}$ 上是到 $V_{i+1}$ 的完整初等嵌入。把存在性沿它拉回即得

$$
V_{\kappa+1}\models\exists Z\,\varphi(Z,X_1,\ldots,X_n).
$$

至此归纳完成。由于所有结构都是集合，可在 ZF 中对集合公式编码归纳，不需要全宇宙真值谓词。

上述结论还允许把 (1) 换成最初级的相容截段要求。只需存在一个函数 $J$ 给出这些截段，每个位置分别有一张真正自图实现相关截段即可，无需为所有 $i$ 同时选好图。此时 (1) 不再需要用来证明截段相容，但保留它可继续得到第 80 篇完整的下界。

## 81.4　同一个新谓词能保留所有二阶判断

把 $V_\alpha$ 的类解释为它的所有子集，所有有限元关系均按有序组编码。整个结构的二阶量词就是 $V_{\alpha+1}$ 中对这些对象的普通集合量词。因而对每个给定的 $P\subseteq V_\Lambda$，上式与 (2) 给出平稳多个 $\kappa<\Lambda$，使

$$
(V_\kappa,\in,P\cap V_\kappa)
\quad\hbox{和}\quad
(V_\Lambda,\in,P)
$$

关于所有来自 $V_\kappa$ 的相同集合参数，满足完全相同的二阶公式。对额外的低处类参数，右侧则用 $J$ 指定的扩展。

例如，令 $S_{\rm stat}(\Lambda)$ 为只要求一行、$T$ 平稳，不要求可以重新开始。断言“对所有 $P,C$ 都有这样一行”是 $V_{\Lambda+1}$ 的一阶句子。整行图可编码为 $V_\Lambda$ 的三元关系，真值检验可另附一个类，逐个公式验证。更直接地，$V_\Lambda$ 本身是 $V_{\Lambda+1}$ 的一个元素，对它及其子结构的有限公式真值关系均可编码为 $V_\Lambda$ 的子集。故得到

$$
V_\Lambda\models\mathrm{ZF}
 +\text{“有无界多个 }\kappa\text{ 满足 }S_{\rm stat}(\kappa)\text{”。}
$$

这些 $\kappa$ 的集合在外部又是平稳的。其内部每个位置都再次给出许多 totally Reinhardt 基数和相应的集合模型。这些都是实际的满幂集检验，没有用可枚举的类子族代替全部类。

## 81.5　自降危险在哪里

每一行都能编码成一个类。但是一整个允许重新开始的家族 $\mathscr D$ 是若干个类组成的集合，通常不属于 $V_{\Lambda+1}$。所以还不能直接把 $W(\Lambda)$ 自己作为该结构的一阶断言沿 $J$ 拉回。若能在 $V_{\Lambda+1}$ 内用没有越界参数的公式描述一个见证家族，并保证该描述的全部条件可以在同一层核验，则取最小 $W$ 高度会有矛盾。需要进一步检验是否有这样的隐含描述。

另一个限制见第 80 篇。不能将 (1) 中的 $X$ 从 $V_{\kappa+1}$ 放宽到 $V_{\kappa+2}$。后一项已有直接反证。现有推导还没有证明 $W$ 相容。
