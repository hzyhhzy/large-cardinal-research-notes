# 全塔对称的参数加强与一个矛盾边界

> [早期草稿](README.md) · 关于 ZF 中普通 Berkeley 的结论，以[后来的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)为准。

以下沿用[全塔对称基数](full-tower-symmetry.zh-CN.md)的无选择背景与记号。所有真类量词在给定的二阶宇宙中解释，允许带类参数的初等概括、分离与替代。对真类结构的初等性按公式理解，也可以用共尾的低复杂度初等嵌入刻画。对集合结构只用普通满足关系。以下是纸面推导。

## 1　一个固定的塔，任意附加谓词

固定一座全序数长度的吸收塔 $J$。它的共同终点类是

$$
A=\{\lambda>0:\forall\xi<\lambda\quad j^\xi_\lambda(\kappa_\xi)=\lambda\}.
$$

给定任意类 $P\subseteq V$，称由一个类关系编码的序列 $(K_i)_{i\in\mathrm{Ord}}$ 是对 $P$ 的一行回应，若

$$
\begin{aligned}
K_i&:(V,\in,J,P)\longrightarrow(V,\in,J,P)\quad\text{初等},\\
\operatorname{crit}(K_i)&=d\in A,\\
K_i\circ K_t&=K_t\qquad(i<t).
\end{aligned}
$$

记 $b_i=K_i(d)$，$S=\{i:b_i=i\}$。由吸收式 $K_i(b_t)=b_t$，故 $b_i<b_t$，特别地 $b_i\ge i$。由保持 $J$ 得 $b_i\in A$，从而 $S\subseteq A$。

**候选原则 $\mathsf{PS}$。** 存在同一座 $J$，使每个附加类 $P$ 都有一行回应，其 $S$ 平稳，即与每个闭无界序数类相交。

这里 $d$ 和整行嵌入都可随 $P$ 改变。如果先指定同一个 $d$ 供所有 $P$ 使用，取 $P=\{d\}$ 就会矛盾。多个类可以用有限标签打包成一个 $P$。允许把先前的一行当作下一次的参数，但不要求一行保持自己的代码。

允许任意类参数的思路与 [Bagaria 的讲义，第 10 页](https://events.math.unipd.it/aila2017/sites/default/files/BAGARIA.pdf#page=10)中 totally Reinhardt 的定义有关。这里额外固定了塔，要求整行的吸收等式、临界点与塔的联系以及终点的平稳性。没有证明 $\mathsf{PS}$ 一致。

## 2　参数搬运引理

设有一行回应，$\lambda\in S$。对任意 $X\subseteq V_d$，令 $Y=K_\lambda(X)\subseteq V_\lambda$。对每个 $i<\lambda$，

$$
K_i(\lambda)=\lambda,\qquad K_i(Y)=Y .
$$

第一式用 $\lambda=K_\lambda(d)$，第二式直接用吸收。于是同一行的前 $\lambda$ 张图限制到 $V_\lambda$ 后，对带 $J\restriction V_\lambda$ 和 $Y$ 的结构初等。这里用 $Y$ 作集合参数在大结构中相对化。塔本身在 $\lambda$ 截断合法，因为 $\lambda\in A$。局部共同终点类正是 $A\cap\lambda$，回应行的局部终点类正是 $S\cap\lambda$。

记 $\Phi(h,X)$ 为关于高度 $h$、原塔在此处的限制和附加谓词 $X\subseteq V_h$ 的一项集合语言性质。只要前述截断证明了 $\Phi(\lambda,K_\lambda(X))$，就由 $K_\lambda$ 保持 $J$ 以及 $K_\lambda(d)=\lambda$ 得到 $\Phi(d,X)$。只需搬运有界的塔代码，$K_\lambda(J\restriction V_d)=J\restriction V_\lambda$。若 $\Phi$ 有小于 $d$ 的附加序数参数，搬运时它们不动。

这一步把一个给定回应转化为对 $V_d$ 上每个谓词的存在结论。没有同时给任意多个 $X$ 挑选回应。

## 3　强度下界

定义较弱原则 $\mathsf{PB}$，保持同一座塔的要求，对每个 $P$ 和每个序数 $\beta$，允许单独选一行回应，只要求它的终点类序型至少为 $\beta$。这里的意思是能取出严格递增的 $\beta$ 项。

**定理 1。** 只要有一行回应的 $S$ 无界，就有

$$
(V_d,\mathcal P(V_d))\models\mathsf{PB}.
$$

给定 $X\subseteq V_d$ 和 $\beta<d$。取 $\lambda\in S$ 使 $S\cap\lambda$ 的序型至少为 $\beta$，再用第 2 节。较高处的截断行是对 $K_\lambda(X)$ 的回应，且有足够多的终点。因此较低处有对 $X$ 的所需回应。$d$ 是真类初等嵌入的临界点，满足[保证满类替代的秩界性质](absorption-tower.zh-CN.md)，所以这里确为全二阶秩模型。

**定理 2。** $\mathsf{PS}$ 给出平稳多个满足 $\mathsf{PB}$ 的上述秩模型，每个都满足原全塔对称原则。

给定闭无界类 $D$，选 $P=D$。这行回应的 $d$ 必在 $D$ 中。否则令 $\gamma$ 是 $D$ 中第一个不小于 $d$ 的点。若 $\gamma>d$，则 $D\cap d$ 有界，因 $D$ 闭。故可从某个小于 $d$ 的参数与 $D$ 唯一定义 $\gamma$ 为超过该参数的首个成员。于是每个 $K_i$ 都固定 $\gamma$，与 $b_i$ 无界矛盾。若 $D\cap d$ 为空，直接用 $D$ 的最小值即可。再用定理 1。原全塔对称只需从局部任意一行取一张图。

## 4　一条会推出矛盾的加强

**反射障碍。** 若一行回应的终点类 $S$ 在它自己的某个成员 $\lambda$ 处平稳反射，即

$$
\lambda\in S,\qquad S\cap\lambda\text{ 在 }\lambda\text{ 中平稳},
$$

则 $(V_d,\mathcal P(V_d))$ 满足 $\mathsf{PS}$。这是第 2 节对“存在一行回应，其终点平稳”的直接应用。局部平稳性对所有闭无界子集检验。

考虑更强原则 $\mathsf{PC}$，要求对任意 $P$ 都有一行回应，并有某个闭无界类 $C$ 使

$$
A\cap C\subseteq S.
$$

**定理 3。** $\mathsf{PC}$ 矛盾。

首先，定理 2 中用 $P=D$ 证明 $d\in D$ 的部分只用了跳跃无界，故 $\mathsf{PC}$ 下 $A$ 平稳。现在固定一行及其 $C$。取 $\lambda\in A\cap C$ 使 $C\cap\lambda$ 在 $\lambda$ 内闭无界，例如取 $A$ 与 $C$ 的极限点类的交点。于是 $\lambda\in S$。截断后有

$$
(A\cap\lambda)\cap(C\cap\lambda)\subseteq S\cap\lambda.
$$

对任意 $X\subseteq V_d$，这个截断行连同局部闭无界集 $C\cap\lambda$ 见证了对 $K_\lambda(X)$ 的 $\mathsf{PC}$ 回应条件。沿 $K_\lambda$ 拉回存在判断即得 $V_d$ 内对 $X$ 的该条件。于是 $V_d$ 满足同一条 $\mathsf{PC}$。

为避免任何类选择或非标准模型方面的歧义，可在集合语言中取最小的高度 $h\le d$，使 $V_h$ 以全部子集作类并用指定的 $J\restriction V_h$ 满足该原则和背景公理。这个高度存在。上述证明在该秩模型内再给出一个严格较低的同类秩模型。其全部子集和集合结构满足关系在外部计算相同，矛盾。

这里用到了同一个 $J$ 及回应对这个 $J$ 的保持。若允许随参数换塔，不能直接引用这个下降。

## 5　当前留下的边界

同理，若加强 $\mathsf{PS}$，要求每一行的 $S$ 在自身某点平稳反射，得到的是原 $\mathsf{PS}$ 的模型。单次反射并不能保证截断后的 $S\cap\lambda$ 又具有自身反射点，所以这一论证没有排除这种加强。

若 $\mathsf{PS}$ 有最小满类秩模型，在这个模型中，**任何**回应行的 $S$ 都不能在自己的成员处平稳反射。另一方面，每个参数仍必须有一行，其 $S$ 平稳。对任一个 $\lambda\in S$，$A\cap\lambda$ 却必定平稳。事实上 $A\cap d$ 在 $d$ 上属于由任一 $K_i$ 导出的正规测度，再由 $K_\lambda$ 搬运到 $\lambda$ 即可。

**不同轮的排斥。** 在同一个最小秩模型内，先取一行，其终点类为 $S$。再把这整行的代码作为参数，得到另一行 $(F_i)$，记其临界点为 $e$，终点类为 $T$。则

$$
e\notin S,\qquad S\cap T=\varnothing.
$$

否则若 $e\in S$，因为 $F_i$ 保持定义 $S$ 所用的完整参数，$S\cap e$ 就属于 $F_i$ 导出的正规测度。于是 $S$ 在自身成员 $e$ 处平稳反射，违反最小性。故 $e\notin S$。再用初等性，每个 $F_i(e)$ 也都不属于 $S$，而 $T$ 的每个元素都是这样的像。这证明了第二式。

特别地，可任意指定一个正整数，逐次将之前所有行打包成新参数，得相应数目的两两不交的平稳子类，全都包含于同一个 $A$。这只需要有限次存在实例化。没有由此假定可作真类长度的递归选择。

因此这里需要区分原塔的 $A$ 和回应行的 $S$。证明后者在自身某个成员处必须平稳反射，或证明某两轮必须有公共终点，就可以排除 $\mathsf{PS}$。目前尚未证明这两点。
