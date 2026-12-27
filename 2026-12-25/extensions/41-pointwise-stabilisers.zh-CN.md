# 41　把问题改为初等子结构的逐点稳定子

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这条路线把一个秩段中所有合格的初等子结构都当成输入。原来的单行首先选定一张向外图，然后要求得到一列按次序互相吸收的图。这里没有指定一行，也没有跨图的吸收规则。新要求涉及每个合格子结构中**全部参数一起**的对称性，还允许子结构的传递坍缩不是真实秩段。

全篇在 ZF 中工作，$\delta$ 是[封闭高度](../main/00-baseline.zh-CN.md)。这里的“稳定子”指逐点稳定子的幺半群，无需有逆映射。以下是新候选及逻辑推论，不证明相容。

## 41.1　两个条件

给定极限序数 $\theta>\delta+\omega$ 和 $M\prec (V_\theta,\in)$，假定 $\delta\in M$，并且对某个封闭高度 $d<\delta$ 有

$$
M\cap V_\delta=V_d .
$$

定义

$$
\begin{aligned}
G(M)&=\{j:V_\theta\to V_\theta:j\text{ 初等且 }\forall x\in M\ j(x)=x\},\\
S(M)&=\{j(d):j\in G(M),\ j(d)>d\}.
\end{aligned}
$$

$\mathsf S(\delta)$ 断言每个这样的 $\theta,M$ 都有 $S(M)$ 在 $\delta$ 中平稳。由于 $j(\delta)=\delta$，上述所有值都小于 $\delta$。由于 $j$ 逐点固定 $V_d$，若 $j(d)>d$，它的临界点就是 $d$。

还需保证有足够多可用的 $M$。定义 $\mathsf C(\delta)$ 如下。给定任意极限 $\theta>\delta+\omega$ 和 $p\in V_\theta$，有上述 $M$ 含 $p$，而且它的传递坍缩恰为某个 $V_\alpha$，$\alpha<\delta$。等价地，有初等图

$$
e:V_\alpha\longrightarrow V_\theta,\qquad
\operatorname{crit}(e)=d,\quad e(d)=\delta,\quad p\in e[V_\alpha],
\qquad \alpha<\delta.
$$

这个等价版本中的 $d$ 也须封闭。由子结构到图是取逆坍缩。$M$ 含 $V_d$，且 $\delta$ 在坍缩后成为 $d$。反向取 $M=e[V_\alpha]$，由秩和初等性得到截段等式。

$\mathsf C$ 中只要求含一个任给的参数。有限多个参数能合并，低于 $d$ 的下标也能逐项固定。不能把任意长的集合落在值域中，替换成它的全部元素都落在值域中。$\mathsf S$ 的全称量词则遍历所有合格子结构，无论它们是不是由 $\mathsf C$ 找到的。

## 41.2　第一项实质后果

$\mathsf C(\delta)+\mathsf S(\delta)$ 蕴涵 $\delta$ 是 club Berkeley。给定传递集 $T\ni\delta$ 和闭无界集 $C\subseteq\delta$，把它们打包为 $p$，取足够高的 $\theta$ 并应用 $\mathsf C$。取 $j\in G(M)$ 使 $j(d)\in C$。由 $j(C)=C$ 及初等性，$d\in C$。又 $j(T)=T$，故 $j$ 限制到 $T$ 正是所需的初等自图，临界点 $d$ 在 $T$ 内。

若只假设 $S(M)$ 无界，亦可推出本结论。否则 $d\notin C$，则 $C\cap d$ 在 $d$ 下有界，所有 $j\in G(M)$ 都固定 $C$ 中首个不小于 $d$ 的成员。这个成员会界住 $S(M)$，矛盾。

## 41.3　逐点固定在低处确实是精确的

设 $S(M)$ 无界。记

$$
F(M)=\{x\in V_\theta:\forall j\in G(M)\ j(x)=x\}.
$$

首先 $F(M)\cap V_\delta=V_d$。任何秩在 $[d,\delta)$ 中的 $x$ 都能取到一个 $j$ 使 $j(d)>\operatorname{rank}(x)$，从而移动 $x$。

再令 $X,Y\in F(M)\cap V_{\delta+1}$，则

$$
X\cap V_d=Y\cap V_d\ \Longrightarrow\ X=Y.
$$

把左边的等式沿所有 $j\in G(M)$ 搬运，就在无界多个 $V_{j(d)}$ 上相等，取并即可。若 $M=e[V_\alpha]$ 且 $\alpha>d+1$，每个 $x\subseteq V_d$ 的 $e(x)$ 都在 $M$ 中，故

$$
\boxed{F(M)\cap V_{\delta+1}=M\cap V_{\delta+1}=e[V_{d+1}].}
$$

这里仅附加了传递坍缩在 $d+1$ 层完整的条件。无需指定具体图之间有什么关系。

特别地，给同一个 $M$ 的任意两张移动 $d$ 的图 $j,k$，只要 $j(d)\le k(d)$，便对全部 $x\subseteq V_d$ 有

$$
j(x)=e(x)\cap V_{j(d)}=k(x)\cap V_{j(d)}.
$$

因此它们在 $d$ 处直接导出的正规测度一致。这只是对**同一份** $M$ 的推论。对于携带新输入的 $M'$，没有给出共同的端点集、共同测度或共同回应。

## 41.4　不能要求整个固定点集也初等

下面只需要一份合格 $M=e[V_\alpha]$，其中 $\alpha>\delta+\omega$，$e:V_\alpha\to V_\theta$ 初等，$e(d)=\delta$，$S(M)$ 无界。令

$$
\rho=\sup e[\delta].
$$

由 $\delta$ 正则和 $e(\delta)$ 正则且严格大于 $\delta$，可知

$$
\operatorname{cf}\rho=\delta,\qquad \rho<e(\delta),\qquad \rho\notin M.
$$

最后一项是因为任何 $\beta<\delta$ 都有 $e(\beta)<\rho$，任何 $\beta\ge\delta$ 都有 $e(\beta)\ge e(\delta)$。对 $j\in G(M)$，$\delta$ 固定，$j[\delta]$ 共尾于 $\delta$，故 $j$ 在共尾性为 $\delta$ 的序数处连续。$e[\delta]$ 中每一项都被 $j$ 固定，于是 $j(\rho)=\rho$。因此 $F(M)$ 真包含 $M$。

若 $F(M)\prec V_\theta$，则有共尾函数 $f:\delta\to\rho$ 落在 $F(M)$ 中。对每个 $\beta<\delta$，令 $\xi_\beta$ 为首个满足 $f(\xi_\beta)>e(\beta)$ 的位置。这个位置由所有稳定子固定的参数唯一定义，故属于 $F(M)\cap\delta=d$。因此 $f[d]$ 在 $\rho$ 中共尾，与 $\operatorname{cf}\rho=\delta$ 矛盾。

由此可见，把全体固定点当作另一个初等子结构，再把它加入下一轮输入，会产生具体障碍。第 1 节的条件没有要求这种操作。

## 41.5　另外两条容易误加的条件

第一条。若再规定任一份 $M$ 和任何扩大后的 $M'$ 同时使用同一个稳定子，而且允许 $M'$ 指定原稳定子 $j$ 的图，则从 $k\circ j=j$ 推出 $k$ 固定 $j$ 的值域内一切点，再若 $k(j)=j$，就得 $j\circ k=k\circ j=j$，由单射性 $k$ 只能是恒等图。涉及全高图时可把相应等式限制到固定的较低秩段。故不能无条件把同一张图继续用于不同输入。

第二条。也不能把 $\delta$ 去掉，要求**每个**由某张秩段图 $e$ 给出的缺口 $(d,e(d))$ 都可由逐点稳定子在缺口内移动 $d$。若允许等高度的图，先取有临界点的一个合格 $e$ 和一张移动 $d$ 的稳定子 $j$。则 $j$ 自己的值域有同样的形状，首个跳跃是 $j(d)<e(d)$。再对 $j$ 应用同一要求，就能做到更小。取全部这样的图中首个跳跃最小者即可反证，不需要相依选择。对固定单个高度 $\delta$ 所作的判断不具有这一递降闭包。
