# 101　第二类变量的绝对性与首个高度必须满足的限制

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

**更新。** 本篇含实际共尾选取的假设已被[第 104 篇](104-no-listed-rows.zh-CN.md)反证，以下只保留当时推导。

令 $M(\kappa)$ 由[第 99 篇](99-stationary-composition.zh-CN.md)的 $I,U$ 见证，记 $F$ 为共同的截段并。用 $\mathscr C$ 表示背景类。注意这里并不假定每一条外部可描述的类都在 $\mathscr C$ 中，只对背景本身允许的类量化。

## 101.1　一个类量词完全正确

若 $\varphi$ 是一阶公式，$P\subseteq V_\kappa$，$a\in V_\kappa$，则

$$
\begin{aligned}
(V_\kappa,\mathcal P(V_\kappa))&\models \forall Y\ \varphi(P,Y,a)\\
&\Longleftrightarrow
(V,\mathscr C)\models\forall Y\ \varphi(F(P),Y,a).
\end{aligned}
$$

一块同向的多个类量词可合并，存在量词由取否定也得同样等价。

由内到外，给任意类 $Y$。取一个反射公式 $\varphi$ 及其子公式、带 $F(P)$ 和 $Y$ 这两个谓词的闭无界序数类。用平稳性取其中一个 $i\in I$。低处的全称断言是关于集合的公式，沿 $U_i$ 搬运到 $V_i$ 及其全体子集。取 $Y\cap V_i$ 作为输入，得到

$$
(V_i,\in,U_i(P),Y\cap V_i)\models\varphi(P,Y,a)
$$

其中右边的谓词符号按左边所列解释。由 $U_i(P)=F(P)\cap V_i$ 和反射，有外部结论。

由外到内，若有一个低处反例 $Y$，就用 $F(P),F(Y)$ 的联合初等性把这份反例搬到外部。此方向不需要平稳，只用共同截段和上方图的无界性。

由此还得到

$$
\text{低处的 }\exists X\ \forall Y\ \varphi(X,Y)
\quad\Longrightarrow\quad
\text{外部的同一断言。}
$$

反向不能依此推出，因为外部存在的 $X$ 未必来自 $F$。

## 101.2　较低的整张表能真正带到全宇宙

特别地，若 $\mu<\kappa$，则

$$
(V_\kappa,\mathcal P(V_\kappa))\models M(\mu)
\quad\Longrightarrow\quad M(\mu).
$$

实际取内部表并沿 $F$ 延伸。各个初等性要求用类表的逐公式保持式即可传出。若要把行的初等性写作单条断言，也可用有界公式的保持加秩共尾再逐公式提升。平稳性恰好只要一块全称类量词，所以由 101.1 也传出。

因而在外部最小的 $M$ 高度 $\kappa$ 处，

$$
(V_\kappa,\mathcal P(V_\kappa))\models\neg\exists\mu\ M(\mu).
\tag{1}
$$

对最小高度作条件讨论，不假定背景已能对含任意类量词的性质作全局取最小。若在一个封闭顶层下用全体子类，最小性就是关于集合的通常最小性。

## 101.3　实际不允许原下标类在自己的点处平稳反射

设 $\kappa$ 如上最小，且 $i\in I$ 位于 [99.4](99-stationary-composition.zh-CN.md) 的闭无界类中，保证对每个 $j\in I\cap i$ 都有 $U_j[i]\subseteq i$。仅凭 $I\cap i$ 的平稳性，下面的论证还不能断言这些自图都在 $i$ 以下闭合。

此时若 $I\cap i$ 平稳，原表限制到 $V_i$ 就给

$$
(V_i,\mathcal P(V_i))\models M(\kappa).
$$

两步复合的截段等式可以直接限制，因为自变量都低，且各行把 $V_i$ 映入自身。初等性用 $V_i\prec V$。于是 $V_i$ 连同全部子类满足“存在某个 $M$ 高度”。把这个关于集合的存在断言沿 $U_i$ 拉回，与 (1) 冲突。

所以对某个闭无界类 $E$，

$$
\boxed{\quad i\in I\cap E\quad\Longrightarrow\quad
 I\cap i\text{ 在 }i\text{ 中不平稳。}\quad}
$$

## 101.4　改一列图也不行

更强地，假设在某个 $i\in I$，$(V_i,\mathcal P(V_i))$ 里有**任何**满足 $M$ 的高度，不必沿用原表，仍与 (1) 冲突。因此没有全称的第二块逆向反射。若额外要求本篇的 $F$ 在最小高度处也把外部 $\exists X\forall Y$ 的断言全都拉回，就会直接在“有一张满足第 99 篇的表”这一句上失败。
