# 85　不需选出一张表的同时固定引理

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

这是对[第 84 篇](84-variable-tails.zh-CN.md)的严格改进。以下只用 ZF。$\Lambda$ 可以是封闭高度，事实上证明只用到下方每个高度再加有限个 $\omega$ 仍小于 $\Lambda$。令 $\mathcal A$ 为任意一批 $V_\Lambda$ 的初等自嵌入。允许它们不能同时由一个序数列列出。写 $u\cdot t$ 为对 $t$ 的低截段沿 $u$ 取像再取并，$u$ 则是普通的有限复合。

**结论。** 对任意有限的 $B\subseteq\Lambda$，都有某个 $\mathcal A$ 中成员的有限复合 $u$（容许恒等图），使得

$$
\forall t\in\mathcal A\quad\forall \xi\in B\qquad (u\cdot t)(\xi)=\xi.
$$

没有给定选择函数，也没有给定一个对所有 $t$ 同时封闭的、盖住 $B$ 的小秩段。比存在性更强，若只准在每一步选择一张使上式在当前复合下有一处失败的图，递归的局面关系良基。

## 一　把所有可能的下一步压到小秩

先只给定一个 $\xi$。取 $\xi<\Gamma<\Lambda$，留出 $\Gamma+\omega\cdot 2<\Lambda$。对每一张 $t$，用一对集合编码

$$
S_t=\{\beta<\Gamma:t(\beta)>\beta\},\qquad
F_t:\mathcal P(\Gamma)\to\mathcal P(\Gamma),\quad
F_t(X)=t(X)\cap\Gamma .
$$

令 $A=\{(F_t,S_t):t\in\mathcal A\}$。即使原来的图在 $\Gamma$ 上的像没有统一界，全部新编码也在 $V_{\Gamma+\omega}$ 内。

对有限的有序词 $w=(a_0,\ldots,a_m)$，$a_i=(F_i,S_i)\in A$，令

$$
E(w)=F_0(F_1(\cdots F_{m-1}(S_m)\cdots)).
$$

当图分别是 $t_0,\ldots,t_m$，$u=t_0\circ\cdots\circ t_{m-1}$ 时，

$$
E(w)=\{\beta<\Gamma:(u\cdot t_m)(\beta)>\beta\}.
$$

因为 $t(\Gamma)\ge\Gamma$，任意序数集 $Y$ 满足 $t(Y\cap\Gamma)\cap\Gamma=t(Y)\cap\Gamma$，所以中途每次截短都没有影响。最后一次只要把 $t_m$ 在 $\Gamma$ 上的限制连同其移动点集取像即可。

## 二　良基性证明

对任意同型编码集 $A$，称 $\beta<\Gamma$ 坏，如果存在非空的有限词树 $T$，包含空词，对初段封闭，每个节点都有一个直接后继，而且每个非空词 $w\in T$ 都满足 $\beta\in E(w)$。记全体坏点为 $D(\Gamma,A)$。该定义只量化小秩集合，在 $V_\Lambda$ 中正确。

假定 $D(\Gamma,A)$ 非空，令 $\beta$ 为其中最小者。取一棵见证树，第一步取任意一个可用字母 $a=(F_t,S_t)$ 并取一张实现它的图 $t$。于是 $t(\beta)>\beta$。对 $a$ 之后的子树中各个词 $w$ **逐个** 取像 $t(w)$，得到字母属于 $t(A)$ 的一棵无末端树。对每个非空的这种 $w$，

$$
\beta\in E(a^\frown w)=t(E(w))\cap\Gamma,\qquad
t(E(w))=E(t(w)).
$$

后面一个 $E$ 按 $t(\Gamma),t(A)$ 计算。这给出 $\beta\in D(t(\Gamma),t(A))$。但初等性给出

$$
\min D(t(\Gamma),t(A))=t(\beta)>\beta,
$$

矛盾。注意没有宣称 $t[A]=t(A)$，新树只用前者中的字母就足够了。它由集合上的替代得到，也在 $V_\Lambda$ 中。

## 三　有限批标记

可先对一个标记完成，再处理另一个。具体地说，已有复合 $u$ 时在新字母族 $\{u\cdot t:t\in\mathcal A\}$ 中处理下一标记。新的有限复合 $v$ 固定旧标记，而 $v\cdot(u\cdot t)=(v\circ u)\cdot t$。由 $(u\cdot s)\circ u=u\circ s$，$v\circ u$ 仍是原族的有限复合。这里使用第 83 篇的应用初等性及应用与复合恒等式。

还有一个不依赖应用图初等性的直接证法，能给出全部标记合在一起的良基性。对剩余任意个标记归纳。若存在无末端的有限词树，每一步移动至少一个标记，固定其中一个 $\xi$。在每一节点下都有更长的节点使最后一步移动 $\xi$，否则违反其余标记的归纳假设。取每次刚好到达下一次移动 $\xi$ 为止的一段为新字母。新字母实现为这段原图的普通复合。对该段之前的复合 $u$，$u$ 作用在整段复合上，等于每个因子分别沿 $u$ 作用后的普通复合。若最后一步沿其前面全部图取像后移动 $\xi$，则把含最后一步的整段沿 $u$ 作用也移动 $\xi$，因为

$$
w\circ t=(w\cdot t)\circ w
$$

且各图在序数上不减。这样投影成以所有有限复合为字母、每个新词末步都移动 $\xi$ 的无末端树，违反第二节。该投影用所有合法有限分段构成，不需可数选择。

## 四　边界

即使对每个下标 $i$ 只有存在一张候选图的断言，也可对**所有**候选图同时作这次变换。结论不提供原来各下标的一张代表。尤其没有偷偷得到[第 104 篇](../extensions/104-no-listed-rows.zh-CN.md)中已被排除的整张选取表。任意可数多个标记则会遭遇[第 63 篇](63-countable-test.zh-CN.md)的反例。
