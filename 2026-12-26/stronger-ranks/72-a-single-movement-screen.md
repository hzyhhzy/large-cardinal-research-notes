# 72　只用一次移动的递归筛法

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[67](67-the-last-surviving-colors.md) 的固定输入和 [68](68-disjoint-stationary-sets.md) 的分割可以在更弱的背景重做。若只需要分割，完全不必有同一临界点的共尾首跳或比较测度。

## 一　假设

在 ZF 中取正则不可数 $K$，序数 $\omega<\delta<K$ 和集合 $X$。要求 $K$ 上的非平稳理想对给定的 $X$ 编号并封闭，按压引理成立，且 $X$ 的子集不共尾映到 $K$。给定一族以 $X$ 为标号的低作用 $a_x:X\to X$，以及

$$
                       \pi_\zeta:X\twoheadrightarrow\zeta
                               \qquad(0<\zeta<K).
$$

假设对每个 $h:K\to\delta$，有平稳多的 $\alpha>\delta$，存在严格递增 $q:\alpha\to\alpha$ 及 $x\in X$，满足

$$
                c=\min\{\beta:q(\beta)>\beta\}<\delta,
          \qquad q(h(\beta))=h(q(\beta))\quad(\beta<\alpha).
$$

另用以下两种情况之一。

* 这些 $\alpha$ 的共尾度为 $\omega$，且 $q\pi_\alpha=\pi_\alpha a_x$。
* 这些 $\alpha$ 正则不可数，$q$ 在可数共尾度点连续，任意 $q$ 的正固定点 $\zeta<\alpha$ 有 $q\pi_\zeta=\pi_\zeta a_x$。

要求在一次推理中固定其中一种情况。允许再用一组已给定的条件筛选 $q,x$，前提是对所有 $h$ 仍有上述见证。第二种情况甚至可只在可数共尾度固定点检验。

## 二　固定输入

沿 $\eta<K$ 递归取 $h(\eta)$ 为满足下列条件的最小 $c<\delta$。在平稳多的 $\alpha>\eta$ 处，有一对如第一节的 $q,x$，临界点为 $c$，但公式中改用**某个** $u:\alpha\to\delta$ 使

$$
                         u\restriction\eta=h\restriction\eta .
$$

每一步都有解。把前面已取到的值任意延长到 $K$，用假设取得平稳多的 $\alpha$，再对可用临界点的最小值作按压。

随着 $\eta$ 增加，见证条件只会变严。因此 $h$ 非递减，且因 $K$ 正则大于 $\delta$ 而最终恒为某个 $m$。取首个 $h(b)=m$ 的 $b$。对任意 $\eta>b$，在该步见证最小值的每张图都有

$$
                                    q(b)\ge\eta .
$$

否则 $u(q(b))=h(q(b))=m$，而 $q(u(b))=q(m)>m$。这一步只用了临界点的一次移动。

## 三　分割

固定 $\eta>b$，低作用标号有某个 $x$ 在平稳多的 $\alpha$ 处可用。按压最小的可用 $q(b)$，得一个 $\gamma\ge\eta$，在平稳多的 $\alpha$ 上可同时实现这个 $x,\gamma$。由第一节的无共尾映射条件，可取同一个 $x$ 对无界多的 $\gamma$ 如此。

对这些 $\gamma$ 分别令

$$
   F_\gamma=\{\zeta\in(b,K):\operatorname{cf}\zeta=\omega,\
      \forall y\in X\;(\pi_\zeta(y)=b\ \Longrightarrow\
                                   \pi_\zeta(a_x(y))=\gamma)\}.
$$

显然不交。第一种情况每个集合直接含有上述平稳多的 $\alpha$。第二种情况则照 68 第三节，每个集合在平稳多的正则点含有闭无界集上的全部可数共尾度点，于是也平稳。将未覆盖的点并入首份，得到 $K$ 份平稳分割。由 [71](71-rigidity-above-the-small-berkeley-property.md) 第二节，$V_{K+1}$ 因而刚性。

## 四　用于 69 的一般条件

单独假设 [69](69-condensation-with-a-single-action.md) 的 $\mathsf{CondAct}(d)$，若还具备第一节的非平稳理想性质、无共尾映射性及统一满射表，则可取 $\delta=d$，低标号只需 $X$ 编码的 $V_d$ 自图，其作用为 $a^+$。

给定 $h$ 及任一闭无界集 $D\subseteq K$，取足够高的传递秩段作目标，将 $h,\Pi,D$ 加为常元。所得 $\alpha=\Theta^N(X)$ 正则且在 $D$ 中。由给定任意有限个输入都能同时延伸，源结构中的三张表正是它们在 $\alpha$ 的限制。对任意 $\zeta<\alpha$ 若在环境中可数共尾，原目标对此有正确判断，故源结构也有一条共尾列，而源及其成员均在 $N$ 内。

在 $N$ 上取作用时同时固定三张限制表及 $\alpha$，任取一张作用图在 $\alpha$ 上的限制就满足第二种情况。这里真正用到的仅是存在一张非平凡自图固定所选参数，并未用完整的作用条件。所需附加假设在 10 的 $W'$ 中由 26、32、51 保证。这个抽象证明没有把在外层模型非平稳的集合也当作内模型非平稳。
