# 50　只能返回一次的谓词搬运

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[第 48 篇](48-coherent-second-image.zh-CN.md)末尾证明，两次任意的高处挑战就会把临界点本身作为必须命中的值送回来。这里保留一次高处挑战，并在其前后分别允许一次低处挑战。两次低处挑战的条件有一个必要的不同之处。

## 50.1　量词次序

仍令 $a<L$ 封闭。写 $E_{\leftrightarrow}(a,L)$ 代表以下条件。

* 任给 $A\subseteq V_a$ 和 $x\in V_L$，先找 $B\subseteq V_L$。
* 现在任给 $D\subseteq V_L$，找 $Y\subseteq V_a$。
* 最后任给 $Z\subseteq V_a$，找 $W\subseteq V_L$。

对最后这组数据，要有平稳多个 $b<L$，每处有一张初等自图 $g:V_L\to V_L$，临界点 $c$ 封闭，满足

$$
\begin{gathered}
g(c)=a,\qquad g(a)=b,\qquad (x,A)\in g[V_a],\\
g(A)=B\cap V_b,\qquad
g(Y)=D\cap V_b,\qquad
g(Z)=W\cap V_b .
\end{gathered}
$$

每一步只有逐个存在量词，不要求同时选取。前三个谓词的共同记录使后一位不能改变之前已经定下的 $B,Y$。最后的 $g$ 可以随 $Z,W,b$ 而变。令 $D=Z=\varnothing$ 就得 $E_2(a,L)$。

**边界。** 不可再要求 $Z\in g[V_a]$。只要在第二步指定 $D=\{a\}$，就得 $Y=\{c\}$。这个 $c$ 在选 $Z$ 前已经确定。若此时取 $Z=\{c\}$ 并要求它也落在值域中，便会迫使 $c$ 在序数值域中。反之，定义只要求 $g(Z)=W\cap V_b$，此时 $W=\{a\}$ 就满足这项等式。这个例子只表明上述反证无法直接照搬，不说明全条件相容。

## 50.2　整个 $\Pi^1_3$ 片段

若 $E_{\leftrightarrow}(a,L)$，对任意只含集合量词的 $\psi$ 和 $V_a$ 中的有限多个集合参数 $\vec p$ 都有

$$
\boxed{\begin{aligned}
(V_L,\mathcal P(V_L))&\models
   \forall B\ \exists D\ \forall W\ \psi(B,D,W,\vec p)\\
&\Longrightarrow\\
(V_a,\mathcal P(V_a))&\models
   \forall A\ \exists Y\ \forall Z\ \psi(A,Y,Z,\vec p).
\end{aligned}}
$$

**证明。** 给定 $A$，设 $x=\vec p$，取得 $B$。用高处真句得到 $D$，再找 $Y$。任给 $Z$，找 $W$。此时高处真句保证 $\psi(B,D,W,\vec p)$。取合格的 $b$ 使得

$$
(V_b,\in,B\cap V_b,D\cap V_b,W\cap V_b)
\prec
(V_L,\in,B,D,W).
$$

这只需再交一个闭无界集。取对应的 $g$，各低参数被 $g$ 固定，因为它们既在 $V_a$ 又在 $g$ 的值域中。于是 $\psi$ 在 $V_b$ 上对 $g(A),g(Y),g(Z),\vec p$ 成立。把关于这份集合结构的真值判断沿 $g$ 拉回即可。关键在于 $Z$ 还未给出时 $Y$ 已经定下，故可得所写的量词次序。证毕。

## 50.3　还能多得末尾的一层存在量词

同一条件还把全部 $\Pi^1_4$ 句子下传。准确地说，若

$$
(V_L,\mathcal P(V_L))\models
\forall B\ \exists D\ \forall W\ \exists T\ \psi(B,D,W,T,\vec p),
$$

则

$$
(V_a,\mathcal P(V_a))\models
\forall A\ \exists Y\ \forall Z\ \exists U\ \psi(A,Y,Z,U,\vec p).
$$

按前节顺序取得 $A,B,D,Y,Z,W$。这时再在高处取 $T$，让 $b$ 同时对 $B,D,W,T$ 初等截断。于是 $V_L$ 知道

$$
\exists U\subseteq V_b\quad
(V_b,\in,g(A),g(Y),g(Z),U)\models\psi,
$$

实际见证就是 $T\cap V_b$。把**存在断言**拉回即可，无需点名它的原像。因此最后一次低处挑战后多一个存在量词没有困难。若再多一层全称量词，就不能直接这样做。

## 50.4　高处任意增加参数时只能分别非空

固定 $A,x$ 和上面找到的 $B$。任取 $y\in V_L$，让 $D$ 把 $y$ 作为单元素类。则有某个 $z\in V_a$，使对以后每个低处 $Z$，都有平稳多个 $b$ 能取到

$$
g(z)=y
$$

并满足全部原有条件。这里先取 $b>\operatorname{rank}(y)$ 的尾段即可知 $Y$ 必是单元素类。可以用一份 $y$ 表示任意有限多个新增集合参数。

另一方面不允许为所有 $y$ 同时选取这些 $z$，也没有假设对于同一个 $b$ 的两次请求可以共用图。尤其是用 $y=a$ 锁定 $c$ 后无法再补交 $y'=c$。若强行允许，矛盾只需两个单元素类。
