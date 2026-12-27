# 05　延长局部图时，切点的第几次像仍可逐点固定

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇给出一个 ZF 下的不相容定理。它只限制下述额外条件，不排除 [Q](../cross-checks/incoming/02-club-cuts.zh-CN.md)、Reinhardt 或 rank Berkeley。用指定高度的回答限制失败秩这一思路，与研究 [固定方程](../stronger-ranks/07-stationary-equations.md) 的同事独立得到。

## 1　规则与结论

设 $\Lambda$ 是闭高度。此处只需 $\Lambda$ 为不可数极限，且从任一 $V_\alpha$ 的子集（$\alpha<\Lambda$）到 $\Lambda$ 的映射都有界。设 $D\subseteq\Lambda$ 是无界的极限序数集，任取 $\theta<\min D$。

每个 $\alpha\in D$ 处的一个节点是一张初等自图 $t:V_\alpha\to V_\alpha$，临界点 $d<\theta$。给 $X\subseteq\alpha$ 记

$$
 t^+(X)=\bigcup_{\xi<\alpha}t(X\cap\xi),\qquad
 D_{t,0}=D\cap\alpha,\qquad D_{t,n+1}=t^+(D_{t,n}).
$$

给 $m\le\omega$，令 $T_m(d)$ 只用满足以下条件的节点

$$
       (\forall n\le m,\ n<\omega)\quad
                       D_{t,n}\subseteq\operatorname{Fix}(t).
 \tag{1}
$$

比较两层只要求较高图限制成较低图。因为每个高图固定 $D$ 中早先的各层高度，限制总是合格的同类节点。具体地，对 $\alpha<\beta$ 都在 D，$v$ 位于 $\beta$，$t=v|V_\alpha$，则有

$$
              D_{t,n}=D_{v,n}\cap\alpha,\qquad
              v(D_{t,n})=D_{t,n+1}.
 \tag{2}
$$

用 $v(\alpha)=\alpha$ 以及 $v[\alpha]$ 在 $\alpha$ 共尾，逐次取截段即可。初等性由有界秩的满足关系给出，可以从一开始把 D 限为大于 $\omega$ 的极限序数。

记 $G_m(d)$ 为 $T_m(d)$ 有非空子集 $L$，使得对每个 $t\in L$ 和每个更高的 $\beta\in D$，都可在 $L$ 内找到一张高度恰为 $\beta$ 的延伸。无需选择任何一列延伸图。若有一张全高初等自图 $j:V_\Lambda\to V_\Lambda$ 满足 (1) 的全高版本，把它在 D 各点的限制放在一起即可。例如 $m=0$ 时 D 可以是 $j$ 的一组无界固定极限点。

**定理。**

* 若 $m<\omega$，$G_{m+1}(c)$ 推出有 $d<c$ 使 $G_m(d)$ 成立，仍为相同的 $\Lambda,D,\theta$。
* 不存在任何 $G_\omega(c)$。

于是只要相应最小临界点存在，每增加一级逐点固定条件，最小临界点都严格上移。后一条直接排除仅靠局部图的所有有限条件同时成立并允许按上述任意高度延伸的版本，甚至不必假定存在全高图。

## 2　失败秩确实低于 Λ

对固定 $m$ 与上界 $c<\theta$，考虑所有 $d<c$ 的节点，记总集为 T。假定没有一个 $G_m(d)$ 成立。按下式删点

$$
 T^0=T,\qquad
 T^{\xi+1}=\{u\in T^\xi:\text{每个更高的指定层均有延伸位于 }T^\xi\},
 \qquad T^\lambda=\bigcap_{\xi<\lambda}T^\xi.
$$

这是集合上的递降过程，必停在空集。否则停时在一条固定临界点上仍有非空的相应子集。每个 $T^\xi$ 向下封闭。继承步骤中，若要在一个较短节点与它的较长延伸之间取中间高度，直接限制长节点即可，这正是要求 (1) 包括 $n=0$ 的用途。

令 $r(u)$ 为最小使 $u\notin T^{\xi+1}$ 的 $\xi$。有一个最小的更高层 $\beta(u)\in D$，使该层没有位于 $T^{r(u)}$ 的延伸。于是

$$
       r(u)=\sup\{r(v)+1:v\text{ 在 }\beta(u)\text{ 上延伸 }u\}.
 \tag{3}
$$

右边不超过左边，若严格较小，按删点规则 $u$ 已更早消失。每个指定层的全体图都属于某一 $V_{\beta(u)+k}$，$k$ 可取固定有限常数。由 (3)、对失败秩的归纳和 $\Lambda$ 的闭性，逐点有 $r(u)<\Lambda$。同样，对任意一个层 $\alpha$，该层的全部 $r(u)$ 和 $\beta(u)$ 共同有界于 $\Lambda$。

在 $\beta(u)$ 以后任意更高层的延伸都严格降秩，因为它在 $\beta(u)$ 处的限制已经严格降秩，而 $T^\xi$ 向下封闭。因此每个 $\alpha$ 都有一个界，在此界以上的任意 $\gamma\in D$，对于任何 $u,v$ 分别位于 $\alpha,\gamma$ 且 $v$ 延伸 $u$，均有

$$
                             r(v)<r(u).
 \tag{4}
$$

记 $R_\alpha$ 为第 $\alpha$ 层的秩函数，定义域包括所有临界点小于 c 的合格图。上面的有界性给出 $R_\alpha\in V_\Lambda$。无需整棵树的秩函数属于 $V_\Lambda$。

## 3　切点像把低树送到正在使用的高图上

有限 m 时设 $m'=m+1$，另也允许 $m=m'=\omega$。在第 2 节的失败假设下，若 $G_{m'}(c)$，取其非空延伸族 L。对 $\alpha<\delta$ 都在 D 且 $R_\alpha\in V_\delta$，取 $\delta$ 处的 $t\in L$，写 $t_\alpha=t|V_\alpha$。则

$$
                           t_\alpha\in\operatorname{dom}t(R_\alpha).
 \tag{5}
$$

事实上原定义域是临界点 $<c$、固定至第 m 级的第 $\alpha$ 层节点。搬运后 $\alpha$ 不变，上界变成 $t(c)>c$，底参数 $D\cap\alpha$ 变成 $t(D\cap\alpha)=D_{t_\alpha,1}$。因此 $t_\alpha$ 的第 1 至第 $m+1$ 级条件正好足够。无限版只把每个有限级别往后移一位。所有这些计算都可在 $V_\delta$ 内核验。取 $\delta$ 充分大以容纳所需有限秩余量即可。

考虑所有如上 $(\alpha,\delta,t)$ 得到的序数 $t(R_\alpha)(t_\alpha)$，取其中最小者。这个集合非空，因为 L 可延伸到任意更高指定层。按 (4) 取 $\gamma>\delta$ 充分高，再把 $t$ 延伸到某个 $\varepsilon>\gamma$ 处的 $s\in L$，使 $R_\alpha,R_\gamma$ 都在 $V_\varepsilon$。由 (5)，$s_\alpha$、$s_\gamma$ 分别进入两张像函数的定义域。把 (4) 写成仅用两张秩表、两处高度和限制关系的断言，沿 $s$ 搬运，得到

$$
     s(R_\gamma)(s_\gamma)<s(R_\alpha)(s_\alpha)
                         =t(R_\alpha)(t_\alpha).
$$

这违反最小性。整个论证只取有限多次见证，不用依赖选择。两项结论同时得证。

## 4　边界

若仅有第 0 级固定，则 $t(D\cap\alpha)$ 可能在 $\alpha$ 以下新增点。把第 0 级条件移入像结构，会要求 $t_\alpha$ 也固定这些新点。没有这个保证，就不能使用 (5)。这指出一个具体的失效位置。

本篇只给出附加固定条件的限制。即使每个有限 m 有同一个 c 使 $G_m(c)$ 成立，各 m 所用的非空延伸族也可能不同。未从逐个有限版本得出同时版本。
