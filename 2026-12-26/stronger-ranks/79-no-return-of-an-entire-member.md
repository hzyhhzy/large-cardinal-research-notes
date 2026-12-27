# 79　回返整个成员的要求导致严格下降

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)
>
> A shorter argument is in [note 80](80-the-second-jump-must-drop.md).

[12](12-return-of-the-jump-set.md) 要求一次返回某个跳点。若要求返回给出该跳点的整张嵌入，单次就已矛盾。还可在第一次预测以后只比较一个有界段。

## 一　局部反证的陈述

在 ZF 中，设 $K$ 是封闭高度 $\Theta$ 上共同临界点为 $\lambda$ 的一族初等自图，满足 [07](07-stationary-equations.md) 的两条方程。无需假定跳点集 $S$ 平稳。取任意 $j<k$ 于 $K$，记

$$
   d=j(\lambda),\quad c=k(\lambda),\quad e=j\cdot k,\quad
   H=\{i\restriction V_d:i\in K,\ i<j\},\quad G=e(H).
$$

这里 $e$ 作用于 $V_\Theta$ 内的集合 $H$，临界点 $d$，$e(d)=c$。$d,c$ 都是封闭高度，$j(c)=c$。

**定理。**

$$
                           j\restriction V_c\notin G .
                                                               \tag{1}
$$

若 (1) 失败，因 $S_G=e(S\cap d)$，就有 $d\in e(S\cap d)$，这正是 12 的检验。以下反证利用的是整张成员返回，未证明仅跳点返回也会矛盾。

## 二　截断与编码

先记录两件在 $d\in S_G$ 下就成立的事实。条件使 $S\cap d$ 在 $d$ 中无界，因若有界，$e$ 逐点且整体固定这个有界子集。故 $S_G$ 在 $c$ 中也无界。两族 $H,G$ 都满足 07 两式，$H$ 由各早图固定 $d$ 后限制得出，$G$ 由初等性得出。

第一，

$$
             \{u\restriction V_d:u\in G,\ u(\lambda)<d\}=H .
                                                               \tag{2}
$$

从右向左用 $e(i\restriction V_d)$，在 $V_d$ 上仍延伸该图。反过来给 $u\in G$，$u(\lambda)<d$。由 $S_G\cap d=S\cap d$ 共尾，存在跳点 $\beta<d$ 严格大于 $u(\lambda)$。于是 $u\restriction V_\beta$ 属于 $V_d$。在 $G$ 中有一成员以此为截断，这个断言可沿 $e$ 拉回，在 $H$ 中也有这样的成员 $v$，因 $\beta,u\restriction V_\beta$ 都逐点被 $e$ 固定。$e(v)$ 与 $u$ 在 $V_\beta$ 相同，且共同跳点小于 $\beta$。由 [09 第一节](09-external-coding.md) 的唯一性，它们相同。故 $u\restriction V_d=v$。所用唯一性只需一个更高跳点的截断。对任意更高跳点，从 $\beta$ 出发的转移都保持较早两图，故相等性传到无界多截段。

第二，取 $H$ 的一张统一图码 $Q\subseteq V_d$，按 09 用首个严格更高跳点和该处截断作每张图的码 $v$，存

$$
         (0,v),\qquad (1,v,x,y)\quad\text{其中 }x,y\in V_d,\ v\text{ 的图把 }x\text{ 送到 }y .
$$

以固定有限标签配对。则 $e(Q)\subseteq V_c$ 是 $G$ 的同类图码。若一张初等图 $F$ 临界点为 $d$，$F(d)=b<c$，且

$$
                            F(Q)=e(Q)\cap V_b ,
                                                               \tag{3}
$$

则 $G$ 中任一有编码 $v\in V_b$ 且固定 $b$ 的图 $u$，均满足

$$
                            u\restriction V_b\in F(H).
                                                               \tag{4}
$$

这是因为有效码标记及每个参数、输出都在 $V_b$ 的求值元组全部保留，$F(Q)$ 又是 $F(H)$ 的码。这里的 $F$ 可只在 $V_c$ 上定义，$H,Q\in V_c$。

## 三　两个转移在整个第一幂集上相同

仍只假设 $d\in S_G$。给 $h\in G$，写 $b=h(\lambda)>d$。对任意 $X\subseteq V_\lambda$，$H$ 的所有成员都保持 $j(X)$ 作谓词，且

$$
                   e(j(X))=j(k(X))=k(X).
$$

故 $G$ 的所有成员都保持 $k(X)$ 作谓词。利用 $k(X)\cap V_\lambda=X$，有

$$
                         h(X)=k(X)\cap V_b .
                                                               \tag{5}
$$

若另外 $j(b)=b$，置

$$
                           F=(j\restriction V_c)\cdot h .
$$

则 $F$ 是 $V_c$ 的初等自图，临界点为 $d$，首跳为 $b$，并有

$$
                   F(Y)=e(Y)\cap V_b\qquad(Y\subseteq V_d).
                                                               \tag{6}
$$

具体 (5) 是两张有界函数图的逐项等式。对它施用 $j$，并用 $j(b)=b$，得到

$$
 j(h\restriction V_{\lambda+1})(Y)
               =j(k\restriction V_{\lambda+1})(Y)\cap V_b
                                         \quad(Y\in V_{d+1}).
$$

左边用到的 $h\restriction V_{\lambda+1}$ 在 $V_c$ 中，因为其值域在 $V_{b+1}$ 中。故左边是 $F(Y)$，右边是 $e(Y)\cap V_b$。这就得到整段相等，未将 $Y$ 限在 $j$ 的像内。

## 四　下降

设存在 (1) 的反例，取所有反例中 $d$ 最小的一例。置 $u=j\restriction V_c\in G$，则 $u(\lambda)=d$。取 $h\in G$ 首跳 $b>d$，且 $b$ 高于 $u$ 在 $e(Q)$ 中的码的秩。因 $u<h$，由第一式 $u(b)=b$，亦即 $j(b)=b$。由 (6) 得 (3)，故

$$
                  u\restriction V_b\in (u\cdot h)(H).
$$

而 (2) 说明 $H$ 正是 $G$ 中早于 $u$ 的所有成员在 $V_d$ 上的截断族。因此 **$G$ 自身在高度 $c$ 上有一对成员使 (1) 失败**。

这个存在命题只涉及集合 $G,c$ 及有界秩内的满足关系，在 $V_\Theta$ 内也成立。沿 $e$ 拉回，便知 $H$ 自身在高度 $d$ 上也有这样的一对成员。它们的首个跳点严格小于 $d$，所有检验在外部仍正确，与 $d$ 的最小性矛盾。

## 五　只比较一个有界段就足够

设 $d\in S_G$。取 $u\in G$ 使 $u(\lambda)=d$。对任意首跳 $b>d$ 的 $h\in G$，只要 $b$ 高过 $u$ 的码的秩，就有

$$
                          (u\cdot h)(Q)\ne e(Q)\cap V_b.
                                                               \tag{7}
$$

否则由 (4)、(2) 已经在 $G$ 上直接违反 (1)。因此若还知道 $j(b)=b$，有

$$
              u(h\restriction V_{\lambda+1})
                           \ne j(h\restriction V_{\lambda+1}) .
$$

否则 (6) 与 (7) 冲突。特别 $u\restriction V_{b+1}\ne j\restriction V_{b+1}$，因为 $h\restriction V_{\lambda+1}$ 的图能以 $V_b$ 的子集编码，图的解读在更大的 $V_c$ 里由 $b,\lambda$ 和编码唯一确定。

甚至可去掉事先已知 $j(b)=b$ 的要求。若 $u,j$ 在 $V_{b+1}$ 上相同，则已由 $u(b)=b$ 得 $j(b)=b$。取 $b$ 为 $S_G$ 中 $d$ 之后第二个严格更大的跳点即可，因为第一个更大跳点已足以制作 $u$ 的码，而这些跳点都是封闭高度。

结论只排除实际成员及相应有界段的回返。若 $d\in S_G$，$G$ 中跳到 $d$ 的图在 $V_{\lambda+1}$ 上确实和 $j$ 相同，由 (5) 在 $b=d$ 的同一证明。这一段一致还不能把 $u\cdot h$ 作用在 $Q$ 上的取值确定下来。
