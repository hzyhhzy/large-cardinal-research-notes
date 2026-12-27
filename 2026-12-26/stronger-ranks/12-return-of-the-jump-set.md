# 12　只用一次族内的测度检验

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

背景为 ZF。本篇的 $R(\Theta)$ 是候选公理。下界为条件定理，未给出相容性上界。[旧稿 15](../../2026-12-25/obstructions/15-one-row-projection-no.zh-CN.md) 对指定序号的单行已有反证，这里明确保留同一跳点上的整个纤维。

## 一　规则与下界

在一个封闭高度 $\Theta$，每给定 $A\subseteq V_\Theta$，要求 $K\subseteq E_A$ 有共同临界点 $a$ 且满足 [07](07-stationary-equations.md) 的两条方程。用 $S$ 表示跳点集。若 $S$ 无界，由 [05](05-coherent-family.md) 第一节，以下测度与 $k\in K$ 的取法无关。

$$
                        U=\{X\subseteq a:a\in k(X)\}.
$$

要求 $S$ 无界并且

$$
             \exists j\in K\qquad S\cap j(a)\in j(U).                 \tag{R}
$$

规则本身没有给出 $\Theta$ 上的测度，也没有要求 $S$ 在 $\Theta$ 中平稳。一个 $j$ 即够。若 $k>j$，令 $e=j\cdot k$，则 $\operatorname{crit}(e)=j(a)$，它在该点导出的测度正是 $j(U)$。因此 (R) 等价于

$$
                        j(a)\in e(S\cap j(a)).
$$

这里的右侧取决于整个跳点集，不需要把 $K$ 作为 $e$ 所保持的对象。

**定理。** $R(\Theta)$ 蕴涵平稳多个 $a<\Theta$ 满足 [10](10-outer-measure.md)，且 $V_\Theta$ 也如此判断。因此

$$
 V_\Theta\models\mathrm{ZF}+\text{“有无界多个 }a\text{ 满足 10”}.
$$

取一次响应 $K$，见证为 $j$，记 $d=j(a)$。令 $H$ 由所有 $i<j$ 在 $V_d$ 上的限制组成。每个 $i$ 固定 $d$，这些限制仍满足两条方程。对**任意** $X\subseteq V_a$，所有 $H$ 中成员都保持 $j(X)$ 作谓词。并且 $S_H=S\cap d\in j(U)$。因此 $V_\Theta$ 看到在 $d$ 处存在这样的族，额外输入为 $j(X)$，跳点集属于 $j(U)$。沿 $j$ 拉回此存在命题，对每个 $X$ 得到一个相应的族，且跳点集属于同一 $U$。原来的 $j\restriction V_{a+\omega\cdot2}$ 正好提供 10 需要的外图。所有见证及对有界秩段初等性的检验都在 $V_\Theta$ 中。

因为 $S$ 无界，可把任意闭无界集 $C$ 标入 $A$ 以保证 $a\in C$。若 $\sup(C\cap a)<a$，这个上界或零以及 $C$ 所确定的下一个成员被所有 $k$ 固定，阻止 $k(a)$ 无界。若 $C\cap a$ 为空，直接用 $\min C$。定理得证。

实际上即使 (R) 改为

$$
       \exists j\in K\ \exists D\in\mathcal D_a\quad S\cap j(a)\in j(D)
$$

也有相同的外部下界。若还要求在 $V_\Theta$ 给出下界，$\mathcal D_a$ 就在 $V_\Theta$ 内计算。证明中把 $U$ 换成 $D$，采用 $D$ 自己的外图即可。这里 $\mathcal D_a$ 的定义见 [11](11-normal-measure-on-families.md)。

## 二　两个不能忽略的限制

**第一个限制来自缺少选择。** 在上述 $d$ 处，10 也以 $j(U)$ 为共同测度成立，按 $V_\Theta$ 的判断。这是把刚才的 10 在 $a$ 处的结论沿 $j$ 正向搬运得到的。$H$ 是输入为空的一次响应，跳点集属于 $j(U)$。由 10 的第二节，在任何 $j(U)$ 大的跳点集上都不可能给每个跳点选取一张 $H$ 中的图。连那里的可数测试序列也不能同时指定。特别地，不能把同跳点的族缩成单个成员后仍声称 (R) 保持。由高处作出的实际选择若存在，选择表的秩也小于 $\Theta$，故此限制对外部成立。

**第二个限制来自 [06](06-factorization.md) 的有限层检验。** 写 $P=j\restriction V_{a+1}$。对每个正整数 $n$，令 $S_n(d,P)$ 是所有 $V_{d+n}$ 上临界点为 $a$、固定 $d$ 及每个 $P(X)$ 的初等自图的跳点。由 (R)，

$$
               S\cap d\ \subseteq\ \bigcap_{1\le n<\omega}S_n(d,P)
                       \ \in j(U).
$$

因而这里甚至存在一张正规测度同时包含全部有限层的跳点集。06 的最后一节只排除了利用 $d,a,P$ 和 $V_a$ 中参数在某个固定的有限层内可以唯一定义出的这种滤子。不能以 $P$ 是 $j$ 的低段为由假定 $j(U)$ 也有这样的定义。由 $P$ 和 $a$ 能恢复 $U$，但把 $j$ 作用到 $U$ 所需的输入秩已超过 $P$ 的定义域。

## 三　10 给出的较弱命中

假设只有 10 在 $\Theta$ 成立。[11 第三节](11-normal-measure-on-families.md) 说明给定第一次响应 $K$，再取一次响应，有 $d=j(a)$ 和某个 $B\in\mathcal D_d$ 使 $S\cap d\in B$。在第二次响应强制保持第一次响应的外码以后，$B$ 在 $j$ 的像上的投影恰为 $U$。

$$
                       \forall X\subseteq a\quad j(X)\in B\iff X\in U .
$$

若 $B$ 本身在 $j$ 的像中，便有 $B=j(U)$，满足 (R)。只知道上面的投影等式时，尚不能得到这一点。

特别地，假设存在 10 的高度，取最小者 $\Theta$。在这个高度，每个包含无界跳点的这样一族都不能有 (R)，即使该族只保持空谓词。否则第一节定理的单次响应已足以给出更小的 10。于是在最小的 10 高度上，第二轮的共同测度 $B$ 必须离开 $j$ 的像。[11](11-normal-measure-on-families.md) 的 $G$ 也必为非主。这是相容性检查时需区分的两种强度。
