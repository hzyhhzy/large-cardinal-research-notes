# 从平稳多个图障碍得到任意类良序的反射层

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[固定范围](cuts.zh-CN.md)中的 $W(U)$ 与 $c(U)$。本文的加强作用在不同宇宙的**障碍高度**上。直接对各个宇宙的顶端高度要求平稳，已经由[禁止区间](worlds.zh-CN.md)排除。

## 1　怎样越过 club Berkeley

把 $W$ 换成 $W^+$。要求 $W(U)$，$\beta=c(U)$ 正则，并且任意有向图、任意闭无界 $C\subseteq\beta$，都有该图的一个保边单射，其最先移动的序数在 $C$ 中。序数是 $U$ 里的那些顶点。

这等价于 $\beta$ 正则，写 $U=V_\nu$，满足

$$
\forall A\subseteq V_\nu\ \forall C\subseteq\beta\text{ 闭无界}\
\exists j:(V_\nu,\in,A)\longrightarrow(V_\nu,\in,A)
\text{ 初等},\quad \operatorname{crit}(j)\in C.
$$

沿用[图编码](cuts.zh-CN.md)，编码主点时保持 $\beta$ 以下的所有序数本身，保边单射对这些点的固定和移动就原样传递。反过来直接把图编成谓词。第一个障碍高度确为 $\beta$，已由前篇的 $B^*$ 论证保证。因而

$$
W^+(U)\quad\Longrightarrow\quad U\models\mathrm{ZF}+\text{有 club Berkeley 基数}.
$$

可以取更简洁的单条规则 $\mathsf G^+$，即每个集合 $X$ 都能找到 $W^+(U)$ 满足 $X\longrightarrow U$。它给出一真类上述模型，同时否定外界存在任何 proto-Berkeley 序数。

注意 $B^*$ 及刚才的闭无界加强均不要求同一张图处理所有参数。得到一张初等图即可，不要求有任何选择函数。

## 2　平稳多个障碍

以下符号表达一个候选，尚未得到相容性上界。令 $\mathsf S$ 表示有一个 $W^+(U)$，使 $\Delta=c(U)$ 以下的集合

$$
S=\{\beta<\Delta:\exists Z\in V_\Delta\
 (W^+(Z)\land c(Z)=\beta)\}
$$

在 $\Delta$ 平稳。外层 $W^+$ 可以弱化为 $W$ 与 $\Delta$ 正则，不影响本篇主结论。

每个 $\beta\in S$ 和 $\Delta$ 都是高处临界点的正则极限，故按[前篇第 2 节](cuts.zh-CN.md)，$V_\beta,V_\Delta$ 均为宇宙。$V_\Delta$ 能绝对计算它内部的 $W^+$。对 $Z=V_\nu\in V_\Delta$，所有需要的图、保边单射和闭无界子集都属于 $V_\Delta$。

这里特别要辨清两种情况。

* 外面的 $V_\lambda$ 若有 $c(V_\lambda)=\Delta$，它看到的是一个 club Berkeley 基数 $\Delta$。对 $\beta\in S$，$\beta$ 只在相应的更小 $Z$ 中是 club Berkeley，通常不能外推到 $V_\lambda$。事实上由唯一性，在 $V_\lambda$ 中它必然不再是 Berkeley。
* 在 $V_\Delta$ 内，有无界多个 $W^+$ 宇宙的高度，足以见证 $\mathsf G^+$。但这些宇宙的高度不是平稳集。因为所有真实高临界点在 $\Delta$ 内无界，取该集合的极限点就是一个避开全部这些高度的闭无界集。$S$ 由较低的 $c(Z)$ 组成，并不受这个论证直接排除。

## 3　任意良基关系的统一下界

不把层数限制在某根预先选好的有限塔上。给任意二元关系 $R\subseteq V_\Delta^2$，对 $Z\in V_\Delta$ 和 $x\in V_\Delta$ 定义 $L_R(Z,x)$，规则如下。

* $W^+(Z)$，$b=c(Z)$，并且 $x\in V_b$。
* 任取 $y\in V_b$ 满足 $y\,R\,x$，任取 $a\in V_b$，都有 $Z'\in V_b$ 满足

$$
L_R(Z',y)\quad\text{且}\quad a\in V_{c(Z')}.
$$

这是按 $Z$ 的高度递归的普通定义。后续 $Z'$ 的高度严格小于 $b$，故定义本身不要求 $R$ 良基。

**定理。** 若 $R$ 良基，则有平稳多个 $\beta\in S$ 满足，对给出这个 $\beta$ 的每个 $Z$，有

$$
\forall x\in V_\beta\quad L_R(Z,x).
$$

特别地，$(V_\Delta,\mathcal P(V_\Delta))$ 满足上面这套规则的全类版本。对其中每个良基类关系、每个指定集合 $a$，都能取一个高度足够高且 $a\in V_{c(Z)}$ 的 $Z$，同时通过自己障碍以下的所有测试。

**证明。** 对每个 $x\in V_\Delta$，令 $T_x$ 为满足 $L_R(Z,x)$ 的所有此类障碍 $\beta=c(Z)\in S$。$Z$ 的选择无关，因为递归式只看 $c(Z)$。定义

$$
C_x=\{\beta<\Delta:\operatorname{rank}(x)<\beta,\
  \forall y\in V_\beta\ (y\,R\,x\Rightarrow \sup(T_y\cap\beta)=\beta)\}.
$$

对 $\beta\in S$，$\beta$ 为大于 $\omega$ 的极限序数，且 $Z'\in V_\beta$ 自动有 $c(Z')<\beta$。反过来，若 $c(Z')<\beta$ 且 $Z'$ 是上式所用的 $W^+$ 宇宙，那么也自动 $Z'\in V_\beta$。这一点要用到禁止区间。若 $Z'=V_{\nu'}$ 且 $\nu'\ge\beta$，取一个实际高临界点 $h$ 介于 $c(Z')$ 和 $\beta$ 之间。这样的点由 $B^*(\beta,\nu)$ 在该 $\beta$ 的见证 $Z=V_\nu$ 中共尾提供。它落进 $[c(Z'),\nu']$，违反[禁止区间](worlds.zh-CN.md)。所以

$$
T_x=S\cap C_x.
$$

现按 $R$ 归纳，证明每个 $C_x$ 闭无界。闭性直接取极限，任意固定 $y\in V_\beta$ 从某一项起就在被检查范围内。设每个前驱的 $C_y$ 都已是闭无界集，就有每个前驱的 $T_y$ 平稳，特别是无界。给任意 $\gamma<\Delta$，计算所有 $y\in V_\gamma$ 且 $y\,R\,x$ 的 $\min(T_y\setminus(\gamma+1))$。这是一族唯一确定的序数，不用选择。$V_\Delta$ 的宇宙闭包保证它们统统小于某个 $\gamma'<\Delta$。从任意大于 $\operatorname{rank}(x)$ 的起点开始，总取这样的最小严格上界且让它超过旧值。迭代 $\omega$ 次取上确界，即得 $C_x$ 的一个点。由 $\Delta$ 正则，这个点仍小于 $\Delta$。

最后用同样的唯一最小值构造，得到

$$
C=\{\beta<\Delta:\forall x\in V_\beta\quad\beta\in C_x\}
$$

为闭无界集。具体地，在每步对所有 $x\in V_\gamma$ 将 $\min(C_x\setminus(\gamma+1))$ 一起界住，迭代后由 $C_x$ 闭性取极限。于是在 $S\cap C$ 上，每一项 $x\in V_\beta$ 都通过，证毕。

整个证明只对有明确给出的一族集合做最小值计算。没有使用在 ZF 中可能失败的任意多个非平稳集选见证俱乐部的操作，也没有为所有支路取同一张选择表。

## 4　这比逐次加一强在哪里

良基关系 $R$ 可以是 $V_\Delta$ 上任何类关系，既不必只有集合多的直接前驱，也不必所有秩都小于 $\Delta$。例如任意 $\alpha<\Delta^+$，可将其良序搬到 $\Delta$ 的某个子集上，以其余点为孤立点。对这些长度以及所有树状测试，共用上面的同一条公理。

另一项直接结论是，对每个给定谓词 $A\subseteq V_\Delta$，有平稳多个 $\beta\in S$ 满足

$$
(V_\beta,\in,A\cap V_\beta)\prec(V_\Delta,\in,A).
$$

理由是对每个公式、每个有界层中的有限参数，取所有存在量词的最小见证秩。公式码和有限参数构成 $V_\Delta$ 中的集合，所有这些秩同时可界。和上一节一样得到闭无界多个对全部有限公式封闭的高度，最后用 Tarski–Vaught 检验。这里没有根据最小秩再选择一个见证。

上式是单个谓词下的一阶初等性。若要求 $\mathsf S$ 的完整平稳性也向下反射，需要另加论证，因为“所有闭无界子类都相交”涉及外部所有子类。

即使只用一阶初等性，也有任意多次的统一自下标提升。把 $(V_\Delta,\in)$ 的纯一阶真理论记作 $T$。对上述平稳多个 $\beta$，$V_\beta$ 都是 $T$ 的传递模型。而且相应 $Z$ 的障碍高度就是 $\beta$，故可以在 $V_\Delta$ 中取任意高的这类 $Z$。这里 $T$ 包含 $\mathsf G^+$。切勿进一步断言 $V_\beta$ 也能使用整个 $T$ 作为自己的真谓词。

### 额外的矛盾排查

外层 $W^+$ 保证 $\Delta$ 以下的高临界点集合 $H$ 平稳，$S$ 也平稳，且两者由禁止区间互不相交。所以任何额外要求使这两个集合之一包含一个闭无界集，或者使 $\Delta$ 的闭无界滤子本身成为超滤，都会排除此候选。不能把 $S$ 强行要求为外层某一批图的临界点。这里仍没有证明 $\mathsf S$ 一致。
