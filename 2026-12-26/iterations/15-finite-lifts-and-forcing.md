# 有限个提升与同一条 Prikry 泛型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [03](03-prikry-presentation.md)、[04](04-intermediate-models.md)、[06](06-definability-and-shifts.md) 和 [26](../main/26-independent-roots.md)。$P=M_\omega$，$G=P[k]$，$M=G[\vec x]$，$x_j$ 在 $P$ 上的提升为 $v_j$。写 $H_*=L_\Theta(X_*)^P$，嵌入作为参数时用其在 $H_*$ 上的图。对有限 $F\subset\omega$ 令

$$
       O_F=G[\langle v_i:i\in F\rangle],\qquad
       D_F=M[\langle v_i:i\in F\rangle].
$$

此处加入提升表示把这些集合加入构造基底。非空 $F$ 时也可把 $O_F$ 的 $G$ 换成 $P$，因为 $v_i\cdot v_i=k$。以下 $O_F[\vec x]$ 用的则是 03 的强迫。

## 1. 有限复合

$O_F$ 和 $P$ 对 $X_*$ 的子集一致，且 $O_F$ 中没有 $X_*\to\Theta$ 的共尾映射。事实上取所有 $v_i$ 的一次有限普通复合 $w$，空集情形取 $k$。每个 $v_i$ 有对 $P$ 的真提升，因而可复合后依 [Schlutzenberg 命题 3.5 和推论 4.3](https://arxiv.org/pdf/2006.01077) 适当化。只用 $H_*$ 上的图时适当化不改变参数。复合的低图在 $X_*$ 内。$P[w]$ 因而满足所需结论。

说明 $O_F=P[w]$。序数在 $w$ 下固定等价于在每个因子下固定。$P[w]$ 中 $\Theta$ 正则，该模型与 $P$ 对 $\Theta$ 下的有界序数序列一致，故 $w$ 的固定点无界。在每个共同固定点以上取下一个 $P$ 的好层下标，仍为共同固定点。在这个层上用已知各低图及同一目标好层的满足关系，分别恢复各因子的限制。取并即得每个 $v_i\in P[w]$。反向由复合的定义。

更一般地，同一个 $P$ 上任意有限族有低图属于 $X_*$ 的真相关提升都可如此处理，不需要各因子成一列连续移位。这里用的是推论 4.3 第一部分，对相关三元组不要求 $X_*$ 为外界的整个秩段。

## 2. 每个开稠密集都有旧的稠密细化

设 $\mathbb R$ 是 03 的强迫。若 $G\subseteq O$ 且 $O$ 与 $P$ 对 $X_*$ 子集一致、在 $O$ 中没有从 $X_*$ 到 $\Theta$ 的共尾映射，则每个 $G$ 上的 $\mathbb R$ 泛型也是 $O$ 上的泛型。

取 $D\in O$ 开稠密。对每个有 $A$ 使 $(t,A)\in D$ 的 stem $t$，记录最小的 $\rho(t)<\Theta$ 使这类 $A$ 中有一个属于 $L_{\rho(t)}(X_*)^P$。这用到 $\mathcal P^P(X_*)\subseteq H_*$。所有 stem 都可由 $X_*$ 编码，故有共同上界 $\rho<\Theta$。于是

$$
           D'=\{(t,A)\in D:A\in L_\rho(X_*)^P\}
$$

属于 $P$。因为 $\rho$ 层由 $X_*$ 在 $P$ 中满射，关系也可拉回成 $X_*$ 的子集。这里取 $\rho$ 严格超过所有 $\rho(t)$。

$D'$ 自身未必稠密，但其向下闭包在 $G$ 中稠密且包含于 $D$。给定 $p=(s,B)$，先在 $D$ 中找到延长，其 stem 为 $t$。取 $(t,A)\in D'$，则 $(t,A\cap B)$ 同时延长 $p$ 及 $(t,A)$。这全是原偏序上的存在性断言，无须在任一模型中同时选取各个 $A$。故每个 $G$ 泛型都遇到 $D$。

## 3. 还原与排除

由前两节，$\vec x$ 及从它改动合法有限前缀再接足够晚尾部所得的序列都给出 $O_F$ 上的泛型，而且后者与原序列生成同一扩张。因此

$$
             D_F=O_F[\vec x],\qquad
             \operatorname{HOD}^{D_F}_{O_F}=O_F.
             \tag{1}
$$

第一式用 $M=G[\vec x]$ 及名字递归。第二式重复 06 §1 的有限参数情形。若 $y\subseteq O_F$ 在 $D_F$ 中由 $O_F$ 参数及序数唯一定义，先固定真实滤子中强迫唯一性的条件。对任意给定的旧元素，不可能在其下有两个条件对该元素是否属于输出给出相反决定。否则在两条 stem 后面接同一条足够晚的 $\vec x$ 尾部，两边都泛型且给出相同宇宙，定义参数也相同。故用强迫关系即可在 $O_F$ 中恢复 $y$，遗传版本再按秩归纳。

若 $v_j\in D_F$，由 26 §1 的唯一性，它在 $D_F$ 内从 $X_*,x_j,\Theta$ 唯一定义。图的每一项都在 $P$，故由 (1) 的论证 $v_j\in O_F$。结合 26，

$$
             v_j\in O_F\iff v_j\in D_F\iff j\in F .
             \tag{2}
$$

特别对 $F\ne\varnothing$ 有 $O_F[\vec x]\subsetneq N_{\min F}$。即使提供整条低秩泛型，也不能恢复任何遗漏的真提升。

## 4. 用强迫名字读交

还可得到一个便于判别交的式子。设 $O_1,O_2$ 各满足第 2 节的条件，且都含 $G$，$B\in O_1\cap O_2$。若

$$
     y\subseteq B,\qquad y\in O_1[\vec x]\cap O_2[\vec x],
$$

且同一 $\vec x$ 对同时包含两者的某个这样的 $O_3$ 泛型，则有一张关系 $T\in O_1\cap O_2$，$T\subseteq\mathbb R\times B$，满足

$$
           y=\{b\in B:\exists p\in H_{\vec x}\ (p,b)\in T\}.
$$

取两边的名字 $\sigma_1,\sigma_2$。在 $O_3$ 中，有 $p_0\in H_{\vec x}$ 强迫它们相等。在第 $i$ 边取 $T_i=\{(p,b):p\le p_0,\ p\Vdash\check b\in\sigma_i\}$。原子强迫关系对共同偏序和给定名字绝对，故 $T_1=T_2$。适用于任意两个有限 $F_1,F_2$，取 $O_3=O_{F_1\cup F_2}$。

这里一般不能用 $F$ 为无限集。此时仅低图组成的序列就给出一条在 $\lambda$ 共尾的 $\omega$ 序列，已不属于 $P$。因此第 1 节的不新增低集合结论在该情形失效。
