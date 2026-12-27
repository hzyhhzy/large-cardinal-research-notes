# 42　没有统一见证的高秩坍缩，给出另一条到两轮 Berkeley 的路线

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[第 41 篇](41-pointwise-stabilisers.zh-CN.md)的 $\mathsf S,\mathsf C$。这里提出一个新条件 $\mathsf U$，其作用是把两个相反方向的秩约束放在同一份初等子结构上。整个原像要足够高，但指定的参数必须来自原像中秩严格低于 $\delta$ 的部分。

## 42.1　定义

$\mathsf U(\delta)$ 要求 $\delta$ 为封闭高度，且对每个序数 $\lambda>\delta+\omega$ 和 $p\in V_\lambda$，有极限序数 $\alpha,\theta$ 及初等图

$$
e:V_\alpha\to V_\theta,\qquad
d=\operatorname{crit}(e),\quad e(d)=\delta,\quad
\lambda<\alpha,\quad\lambda<e(\delta),\quad p\in e[V_\alpha].
$$

$d$ 须是封闭高度。$\alpha,\theta$ 均为本次存在量词选出的高度。因 $\operatorname{rank}(p)<e(\delta)$，$p$ 的原像必在 $V_\delta$ 中。没有规定 $\alpha$ 和 $e(\delta)$ 这两项谁更大。

等价地，取初等子结构 $M\prec V_\theta$，含 $\delta,p$，$M\cap V_\delta=V_d$，坍缩后的模型是高于 $\lambda$ 的真实秩段。其中每个秩低于 $\lambda$ 的已入选对象，其坍缩的秩都必须低于 $\delta$，且 $e(\delta)>\lambda$。只要求指定的 $p$ 落在 $M$ 内，不要求 $M$ 含整个 $V_\lambda$。

本文研究的全条件是 $\mathsf U(\delta)+\mathsf S(\delta)$。$\mathsf U$ 对每个输入分别找出一个结构，$\mathsf S$ 对**一切**合格初等子结构的逐点稳定子给出轨道要求。

**先得小源。** $\mathsf U(\delta)$ 蕴涵 $\mathsf C(\delta)$。给定目标极限 $\zeta>\delta+\omega$ 及 $q\in V_\zeta$，取 $\lambda>\zeta+\omega$，令 $p=(\zeta,q)$。设 $\zeta=e(\bar\zeta)$，由 $\zeta<e(\delta)$ 得 $\bar\zeta<\delta$，而 $\zeta>\delta+\omega$ 保证 $\bar\zeta>d+\omega$。限制到 $V_{\bar\zeta}$ 的图正好以 $V_\zeta$ 为目标，且值域包含 $q$。

## 42.2　小秩段中可见的所有稳定子

若 $\mathsf U(\delta)+\mathsf S(\delta)$，取任何一份第 1 节的图。则

$$
\boxed{V_\delta\models\mathsf C(d)+\mathsf S(d).}
$$

理由是 $V_\theta$ 认为在 $\delta$ 处，对于每个 $\zeta>\delta+\omega$ 的极限高度，只要 $\zeta$ 加上例如 $\omega+10$ 的余量仍小于 $\theta$，$\mathsf C,\mathsf S$ 所要求的结论都成立。对 $\mathsf C$ 只需检查定义域低于 $\delta$ 的图。对 $\mathsf S$ 需检查 $V_\zeta$ 的子集和自图。两种判断以及平稳性、真实秩段的满足关系都在这个余量内绝对。

沿 $e$ 拉回，有相应结论对 $d$ 成立，直到 $\alpha$ 中留够余量的每个 $\zeta$。这些结论在外部也正确。因 $\alpha>\lambda>\delta+\omega$，可取所有 $\zeta<\delta$，故在 $V_\delta$ 里完全成立。$\delta$ 封闭，给出所需的 ZF 集合模型。

还能让这样的 $d$ 落在任给的闭无界集 $C\subseteq\delta$。把 $C$ 加在输入中，取稳定子 $j$ 满足 $j(d)\in C$，由 $j(C)=C$ 得 $d\in C$。于是

$$
V_\delta\models
\text{“有无界多的 }d\text{ 满足 }\mathsf C(d)+\mathsf S(d)\text{”}.
$$

对外部观察者，这些 $d$ 构成 $\delta$ 的一个平稳子集。内部模型本身并不把其全体序数看作集合。

## 42.3　同一个 $d$ 在整个宇宙里仍有小秩段性质

固定一个参数 $p$，把 $\lambda$ 任意增大。存在某个 $d<\delta$ 在任意大的 $\lambda$ 处都能出现。否则，对每个 $d$ 取不再可行的首个上界，替代公理将这些界合成一个总界。此处不必为每个 $\lambda$ 同时选择图。

固定这样的 $d$。上一节的证明已得任一给定 $\zeta$ 处的 $\mathsf C(d),\mathsf S(d)$，只要重新取同临界点且 $\alpha>\zeta+\omega\cdot2$ 的图即可。于是**原宇宙**也有 $\mathsf C(d)+\mathsf S(d)$，因而 $d$ 是 club Berkeley。

给定传递集 $T\ni\delta$ 和闭无界集 $C\subseteq\delta$，固定输入 $p=(T,C)$，取前述反复出现的 $d$。再取一份以它为临界点且捕获 $p$ 的图 $e$。$\mathsf S(\delta)$ 用在 $M=e[V_\alpha]$ 上，给 $j\in G(M)$，$j(d)\in C$，所以 $d\in C$。限制到 $T$ 得临界点恰为 $d$ 的初等自嵌入，且 $d$ 本身为 club Berkeley。

按[原先的层级](../early/diagonal.zh-CN.md)，这给出

$$
\boxed{\mathsf U(\delta)+\mathsf S(\delta)\ \Longrightarrow\ P_2(\delta).}
$$

更具体地，$\mathsf C+\mathsf S$ 的实际见证高度在 $\delta$ 中平稳，且可以要求成为当前任意给定高处挑战的临界点。未证明这些更低的 $d$ 也有 $\mathsf U(d)$。

## 42.4　为什么第二次跳跃和第一次跳跃必须分开

本篇所有 $e$ 均令 $e(d)=\delta$，但 $e(\delta)$ 必须无界。一个固定的 $d$ 可以用于任意高输入上界 $\lambda$ 的结论，不能换成一张固定的 $e$，也不能换成一个对所有参数 $p$ 都合用的 $d$。后一要求只要令 $p=d$ 就不可能满足。

若在给定 $e$ 时，把 $\theta$ 加强为对足够低的有限公式总能正确反射整体 $\mathsf U(\delta)$，则会遇到下列具体风险。假定对**每份所需的任意高源**都能令 $V_\theta\models\mathsf U(\delta)$，且另对每个给定的 $\zeta<\alpha$，$V_\alpha$ 中见证 $\mathsf U(d)$ 的相关图可在外部正确识别。后一点对比 $\alpha$ 低足够多的目标高度成立。只要把有关判断的定义内置足够的秩余量，便有 $V_\alpha\models\mathsf U(d)$，且可把解传到外部。固定反复出现的 $d$ 即给出真正的 $\mathsf U(d)+\mathsf S(d)$。若这个加强是未经附加前提就从本篇条件推出来的，取最小合格 $\delta$ 即矛盾。所以不能假定任意高源能与任意要求的正确目标同时取得。

这里给出最直接的绝对性处理。把定义中允许的 $\lambda$ 保持不变，将 $\theta$ 限为极限，要求 $\theta+\omega$ 的相关计算均有空间。若只是要为固定低挑战把 $V_\alpha$ 认为的图带到外部，则它的目标 $V_\xi$ 必为 $V_\alpha$ 的一个元素，图本身也在 $V_\alpha$ 中。只要 $\alpha$ 是极限序数，对 $V_\xi$ 中任一固定公式的满足判断可由通常的相对化直接进行，所有有限元组及判定公式所需的集合均在 $V_\alpha$ 内。需要整张满足表时也可在定义中明写见证表，并验证递归条件。它的外部正确性由公式复杂度归纳给出。正则、封闭和所要求的有界秩数据同样可按此处理。

## 42.5　与旧反证的关系

这里的图 $e$ 只有逐点稳定子的轨道大。没有要求沿此轨道同时选出每个位置的一张图，也没有要求某个保持稳定子全体记录的图在该轨道点取临界点。故[端点反证](../main/47-no-tower.zh-CN.md)没有直接适用。另一方面，本篇推出 $P_2(\delta)$，从而[可数共尾障碍](../main/53-down-to-p2.zh-CN.md)确实适用。当下没有解决这一障碍，也没有证明本篇新条件的相容性。
