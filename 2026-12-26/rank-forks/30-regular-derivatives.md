# 30　用正则聚点筛选序号后的首次无界点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [28](28-all-parameters.md)、[29](29-two-cofinalities.md) 的 $D_y,f,m,C$。本篇按主线建议，用正则基数反复取正则聚点来筛选 $D_L$ 的序号。出现了比 [29](29-two-cofinalities.md) 中 $f(x)$ 严格低的首次无界点，但输入也必须更换。

## 1　聚点阶数

令 $R_0$ 为所有不可数正则基数，$R_{i+1}$ 是所有属于 $R_i$ 且为 $R_i$ 聚点的序数，极限步取交。对任意给定序数 $i$，$R_i$ 在全体序数中无界。这由 [106 §4](../../2026-12-25/Rank-Berkeley-Mahlo.md) 的平稳反射迭代立即得到，那里在每一步采用了更强的平稳要求。

若 $\alpha\in R_i$ 则 $i\le\alpha$，对 $i$ 归纳即可。故对不可数正则 $\alpha$ 可定义

$$
                       r(\alpha)=\max\{i:\alpha\in R_i\}.
$$

这些计算都是局部的。给足容纳 $\alpha$ 以下关系的有限秩余量就够，因为每一层只查更低序数、先前各层和正则性。特别当 $e(f(x))=\alpha$ 时，若 $\alpha$ 正则，则 $f(x)$ 也正则且

$$
                       e(r(f(x)))=r(\alpha).
$$

令 $S_i$ 为所有 $x<L$ 中满足如下要求者。在任意高处存在一个以 $x$ 为输入的 $D_L$ 见证，其上图域高为 $\tau^L_\alpha$，且 $\alpha\in R_i$。$S_i$ 非空，否则对每个输入取最小失败阈值再取界，会限制 $R_i$ 的高度。$S_i$ 非增，并且从一个 $i_0$ 起恒等于同一个非空集 $S^\star$，因为对每个最终失败的输入可取最早失败下标。取 $\rho>L$ 使每个 $\alpha>\rho$、$\alpha\in R_{i_0}$ 的见证的输入都已在 $S^\star$。

## 2　较小上界能读出较低的输入

固定 $x\in S^\star$，$c=m(x)$，且

$$
            \neg\exists v\in S^\star\quad(v<x\ \land\ m(v)<c).    \tag{1}
$$

取以 $x$ 为输入的上图 $e$，其序号为 $\alpha>\rho$，$\lambda=r(\alpha)>i_0$。对于 $j<\lambda$，设

$$
    I_j=\{v<L:\{\beta<\alpha:\beta\in R_j,\
                \tau_\beta^L\text{ 有输入 }v\}\text{ 在 }\alpha\text{ 中共尾}\}.
$$

每个 $I_j$ 非空。因为 $\alpha\in R_{j+1}$，而 $\alpha$ 正则且 $L<\alpha$，对每个输入取共尾性失败的上界可以同时取界。$I_j$ 随 $j$ 非增，且

$$
                         j\ge i_0\Longrightarrow I_j\subseteq S^\star .
$$

整个序列 $\langle I_j:j<\lambda\rangle$ 属于 $\operatorname{ran}e$，因为它能由 $p,L,\alpha,D_L\cap\tau_\alpha^L$ 算出，这些参数都在值域中，参见 [28 (1)](28-all-parameters.md)。这里没有要求 $i_0$ 本身属于值域。

于是

$$
                       [i_0,\lambda)\cap\operatorname{ran}e=\varnothing .
                       \tag{2}
$$

若 $j$ 在左边，则 $v=\min I_j$ 与 $m(v)$ 都在 $\operatorname{ran}e$ 中。所以 $v<x$ 且 $m(v)<c$，违反 (1)。这也直接排除 $\lambda$ 是后继，因为它的前驱必在值域中。

## 3　只剩两种共尾性

有

$$
              \boxed{\operatorname{cf}\lambda=C
                              \quad\text{或}\quad
                              \operatorname{cf}\lambda=L.}    \tag{3}
$$

证明只采用整列 $I_j$，不要求 (2) 中的缺口可以缩小。由于 $I_j$ 非增，$v_j=\min I_j$ 非降。若 $\operatorname{cf}\lambda\ne L$，则 $w=\sup_{j<\lambda}(v_j+1)<L$。共尾性小于 $L$ 时取共尾子列的上界，大于 $L$ 时取最早实现每个值的下标之界可知该列最终常值。$w$ 由全列定义，因而 $w<x$。

此时 $I_j\cap w$ 仍非空且非增。若 $\operatorname{cf}\lambda\ne C$，同理用

$$
              a_j=\min\{m(v):v\in I_j\cap w\}
$$

得到 $\sup_{j<\lambda}(a_j+1)<C$，并且这个上界在值域中，所以不超过 $c$，事实上严格低于 $c$。现取任一 $j\ge i_0$ 即违反 (1)。这证明 (3)。

若 $\operatorname{cf}\lambda=C$，上述 $w<x$ 满足 $m[S^\star\cap w]$ 在 $C$ 中无界。否则相同的 $a_j$ 列仍有严格小于 $C$ 的界，照旧矛盾。若 $\operatorname{cf}\lambda=L$，则用全部 $I_j$ 上的最小临界点得到最终常值 $a<c$，这个值由全列定义。所有 $j<\lambda$ 均有临界点为 $a$ 的成员。在 $I_j$ 中只取临界点为 $a$ 的最小输入，所得非降列必在 $L$ 中无界，否则其最小共同严格界在值域中且小于 $x$，仍矛盾。因此这个 $a$ 满足

$$
                      \{v\in S^\star:m(v)=a\}\text{ 在 }L\text{ 中无界}.
$$

特别，对 $S^\star$ 的最小输入，只能出现 $\operatorname{cf}\lambda=L$。对达到 $\min m[S^\star]$ 的输入，只能出现 $\operatorname{cf}\lambda=C$。

## 4　首次无界点严格降低

$\alpha>L$ 给出 $f(x)>x$，且 $f(x)$ 不可数正则。由 (3)，$\lambda<\alpha$，所以 $r(f(x))<f(x)$。实际上对满足 (1) 的每个 $x$，

$$
 \begin{gathered}
   G(x)<r(f(x))<f(x),\qquad
            \operatorname{cf}r(f(x))\in\{c,x\},\\
   r(f(x))=\min\{\zeta:\{e(\zeta): e\text{ 是输入 }x
                         \text{ 的 }D_L\text{ 上图}\}
                         \text{ 在序数中无界}\}.
 \end{gathered}                                                  \tag{4}
$$

共尾性由 $e(c)=C,e(x)=L$ 及 (3) 得出。对这个输入，$e(r(f(x)))$ 在全体序数中无界，因为 $x$ 属于每个 $S_i$。若 $\zeta<r(f(x))$，对 $\alpha>\rho$ 且 $\lambda>i_0$ 的上图用 (2)，得 $e(\zeta)<i_0$。其余若 $\alpha>\rho$，则 $e(\zeta)<\lambda\le i_0$，因为 $f(x)$ 正则，任一见证的序号也正则。若 $\alpha\le\rho$ 则已有 $e(\zeta)<\alpha$。最后 $e(G(x))=G(L)$ 一致，故 $G(x)<r(f(x))$。

由于 [29 §4](29-two-cofinalities.md) 对原来那批最小输入给出的首次无界点是 $f(x)$，(4) 说明原来满足 29 (1) 的输入没有一个能在 $S^\star$ 中继续满足本篇 (1)。特别不能直接把原来的最小输入用于新的筛选。

若只保留 $r(\alpha)$ 为后继的见证，原来的 $I_j$ 也要只允许较低的后继阶数见证。此时即使 $r(\alpha)=\gamma+1$，若 $\gamma$ 是极限序数，$R_\gamma$ 在 $\alpha$ 中无界也没有给出同样多的后继阶数至少为 $\gamma$ 的较低序号。这说明单独删去极限阶数还不能绕过 (2) 的障碍。
