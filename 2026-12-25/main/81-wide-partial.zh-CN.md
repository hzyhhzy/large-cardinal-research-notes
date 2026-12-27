# 81　保留整层真实映射的部分延拓

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

下面把跨越所有高度的要求改成一步可以加一整块自变量的部分初等图。低处的整张图在论域中真实存在。可以证明两件方向相反的事。

* 如果封闭高度 $\lambda$ 满足 $Q$，则 $\operatorname{HOD}(V_{\lambda+1})$ 在同一 $\lambda$ 满足这个条件。特别是前面的若干外移公理给出它的内模型。
* 这个条件保证 $\lambda$ 是 totally Reinhardt，却排除在同一个宇宙里从 $\lambda$ 向外移动一层的初等嵌入。于是不能将两边的强化直接相加。

与通常的虚 Berkeley 原理有关。可参阅 [Dimopoulos、Gitman 和 Nielsen，The Virtual Large Cardinal Hierarchy，第 5 节](https://victoriagitman.github.io/files/VirtualHierarchy.pdf#page=18)。下面的推导不借用强制扩张，特别不需要在无选择背景中直接套用带相依选择的可数绝对性定理。

## 1. 条件

记 $X=V_{\lambda+1}$。称集合 $B$ 可由 $X$ 覆盖，若它是 $X$ 的某个子集的函数像。空集也可以。

$G(\lambda)$ 要求 $\lambda$ 封闭，并且对任何 $\theta>\lambda+\omega$、$a\in V_\theta$ 和闭无界集 $C\subseteq\lambda$，都有一张真正的初等自图

$$
u:X\to X,\qquad \operatorname{crit}(u)\in C,\qquad u(\lambda)=\lambda
$$

及一族非空的 $V_\theta$ 到自身的部分初等图，满足

1. 各 $q$ 延长 $u$，将 $a$ 送到 $a$，定义域可由 $X$ 覆盖。
2. 给定族中的 $q$ 和任一可由 $X$ 覆盖的 $B\subseteq V_\theta$，有同族的 $q'$ 延长 $q$，定义域包含 $B$。

部分初等指对每个有限参数列在其定义域中时保持和反映所有一阶公式，真值在整个 $V_\theta$ 中计算。允许 $B$ 本身不在 $V_\theta$ 中。两次覆盖合起来仍能用 $X$ 覆盖，因为可给 $V_\lambda$ 的子集添有限个标签。

## 2. 从 $Q$ 到内模型

假设[第 79 篇](79-predicate-lifts.zh-CN.md)的 $Q(\lambda)$，取

$$
M=\operatorname{HOD}(X).
$$

它与外部宇宙共享 $X$、所有低处的谓词和全部序数。$\lambda$ 的封闭性向下保持。给定 $M$ 内的输入 $\theta,a,C$，记 $Y=V_\theta^M$。作为两个外部集合，$Y,a$ 可以在充分高的秩段中由有限个序数与 $X$ 的若干成员定义。先把定义反射到这样的集合秩段，再把其高度列为额外序数。$Q$ 中额外的有限序数可以用第 27 篇的秩段高度编码固定，低处参数可以合成一个谓词。故在宇宙中存在真正的初等自图

$$
t:Y\to Y
$$

固定 $a,\lambda$，临界点属于 $C$。它是更高自图的限制。这里没有断言 $t\in M$。

具体取图时还要把 $\theta$ 和集合 $V_{\theta+\omega}^M$ 的定义一同保留，这样得到 $t$ 在后一个集合上的初等延长 $t^*$。

**第一步。** $u=t\restriction X$ 属于 $M$。因为 $t\restriction V_\lambda$ 的图可编码为 $V_\lambda$ 的子集，已在 $M$ 中。而对每个 $A\in X$，

$$
t(A)=\bigcup_{\xi<\lambda}t(A\cap V_\xi).
$$

此式只用 $t(\lambda)=\lambda$ 和 $t[\lambda]$ 在 $\lambda$ 共尾。故在 $M$ 中可以由这个编码重建全部 $u$。$u$ 的初等性也是关于共同集合的绝对判断。

**第二步。** 对于每个 $B\in M$，若 $M$ 认为它是 $Y$ 的可覆盖子集，则 $t\restriction B\in M$。取 $M$ 中满射 $g:Z\to B$，$Z\subseteq X$，则 $g$ 属于 $V_{\theta+\omega}^M$。由

$$
t(g(x))=t^*(g)(u(x))\qquad(x\in Z)
$$

知道所需限制可以从 $g,t^*(g),u$ 恢复，三者都在 $M$。不必选择每个点的代表。

**第三步。** 在 $M$ 中，从所有符合第 1 条的图开始，后继步删去某个挑战 $B$ 没有延长的图，极限取交。按 Hartogs 定理在某一序数阶段稳定。对所有内模型可覆盖且包含 $X\cup\{a\}$ 的 $B$，上一步所得 $t\restriction B$ 均存活到最后。

这是外部对稳定阶段以前各序数的归纳。后继步面对 $B'$，只要用 $t\restriction(B\cup B')$ 即可。极限步直接取交。因此内模型中算出的最后集合非空，给出

$$
M\models G(\lambda).
$$

## 3. 一张真实低处图已足以阻断向外移动

由 $G$ 的定义，取 $a=P\subseteq V_\lambda$ 即得 $R(\lambda)$。实际上还得到 $X$ 上的完整自图，因而保持 $\lambda$ 以下的二阶公式。由[第 80 篇](../extensions/80-predicate-window.zh-CN.md)的论证得到 totally Reinhardt。

假设有

$$
e:V_{\lambda+1}\longrightarrow V_{H+1}
$$

初等，临界点正是 $\lambda$ 且 $e(\lambda)=H$。取[第 63 篇](63-countable-test.zh-CN.md)中给出的超滤列 $\vec D$，将其作为 $a$，将 $\theta$ 取得充分高。在 $G$ 的某张部分初等图中一次加入所有 $D_n$。它们每一个都固定，因为 $\vec D$ 固定，且所有自然数在 $X$ 中已经逐点固定。所以

$$
A\in D_n\iff u(A)\in D_n\qquad(A\subseteq\lambda).
$$

令 $v=u\restriction V_\lambda$。第 63 篇最后一节的对角递归只涉及 $\lambda$ 的子集和小于 $\lambda$ 的序数，所有参与的参数都在真实的 $u$ 的定义域中。因此 $\operatorname{Fix}(v)\in D_n$ 对所有 $n$ 成立，矛盾。

这里即使只允许逐个加入新自变量，固定整列也已足够。对每个 $n$ 分别延长同一初始部分图，得到的 $u$ 仍然相同。

## 4. 把单点改成一批是否增加强度

**没有。** 要求第 1 节中的每次挑战只许一个新点，仍能推出原版。甚至可以去掉对部分图定义域须可覆盖的要求，在下面取限制时自然恢复它。

用单点版本处理更高的 $V_{\theta+\omega}$，同时固定 $\theta,a$。对每个部分图 $q$，在原定义域上添入所有由其有限多个参数在这个大秩段中唯一指明的对象，并按相同公式传递它们。唯一性、不同定义之间的相等，以及结果的部分初等性，均由原图的有限参数初等性保证。记所得为 $\widehat q$。若 $q'$ 延长 $q$，则 $\widehat q'$ 延长 $\widehat q$。

现在限制到 $V_\theta$，只留定义域可由 $X$ 覆盖且包含 $X\cup\{a\}$ 的限制图。给定可覆盖的 $B\subseteq V_\theta$，只须向所用的原图挑战一个点，即一张从 $X$ 的子集满射到 $B$ 的函数 $g$。它属于大秩段。新图的闭包包含各 $g(x)$，因为 $x\in X$ 已在定义域里。再把原限制图的域与 $B$ 合起来取限制即可。$V_\theta$ 由固定的 $\theta$ 唯一定义，故这些限制图相对于 $V_\theta$ 仍然部分初等。

所以实质限制在最开始就有一个定义于全 $X$ 的共同真实图。单点版能应对任意有限轮及其全部后续挑战，不是对每个长度分别找一次图的有限近似。
