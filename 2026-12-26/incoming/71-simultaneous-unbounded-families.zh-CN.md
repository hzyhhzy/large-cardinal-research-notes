# 71　驻集假设下，整族交换自图可同时升高任意序型多次

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [70](70-separated-tuples-of-commuting-extensions.zh-CN.md) 的两式和记号。本篇另要求共同首跳集 S 在 $\Lambda$ 中平稳。只对 $\Lambda$ 上一族 K 作此假设。结论是一条条件性模型下界，不据此断言有这样的 K。

## 一　任意大集中的整族

给定 $Y\in\mathcal W$ 和 $A\subseteq V_d$。在 $V_\Lambda$ 中存在一族 $\mathcal R$，具有以下性质。

* 每个 $q\in\mathcal R$ 都是 $V_{d+\omega}$ 上的初等自图，固定 $d,A,Y$。其临界点 $c<d$，临界列上确界 $\alpha_q<d$，并且 $s_q=q|V_{\alpha_q+\omega}\in Y$。
* 临界点集 I 在 d 中无界。定义 $I_0=I$，$I_{\xi+1}=I\cap\operatorname{Lim}(I_\xi)$，极限处取交。每个 $I_\xi$ 在 d 中无界，其中 $\xi<d$。
* 若 $q,r\in\mathcal R$ 的临界点分别为 $c<c'$，则 $\alpha_q+\omega\cdot2<c'$，有 $r\cdot q=q$，两图交换，且彼此逐点固定对方的临界列。
* 对任意 $\eta,\tau<\Lambda$，有严格递增的极限高度 $(\Gamma_\xi:\xi<\tau)$，每项超过 $\eta,d+\omega$，和相应的自图族 $\mathcal R_\xi$。它们在各自高度上满足相同的图与图之间的要求，每图固定 $d,A,Y$。从高处到任何较低一层，限制恰好满射到那一族，最底层为原先的 $\mathcal R$。要求各高图固定所经的较低高度。

最后一项只给出每个指定长度各自的一整条系统。长度取遍 $V_\Lambda$ 中的所有序数。没有得到由同一条长为 $\Lambda$ 的系统同时见证这些断言，也没有对同临界点的不同图提出交换要求。

**证明。** 令 $K_*$ 为 70 第一节给出 $\mathcal W$ 的无界子族。记

$$
 F(p)=\min\{k(d):k\in K_*,\ k(d)>p\},\quad
 C=\{\nu<\Lambda:\nu\text{ 是极限序数且 }F[\nu]\subseteq\nu\},
 \qquad J=S\cap C .
$$

C 为 club，J 平稳。按 [两式路线 07 的对角交](../stronger-ranks/07-stationary-equations.md)，可取 $b=h(d)\in J$ 使 J 的前 b 阶导集都在 b 中无界。具体说，每个 $J_\xi$ 都是 J 与已确定的少于 $\Lambda$ 个 club 的交。取 $\operatorname{Lim}(J_\xi)$ 的对角交，再与 J 相交即可。导集运算和截到 b 相容。

对每个 $p\in J\cap b$，使用所有满足下式的 r，

$$
             r=j\cdot k,\qquad j(d)=p,\quad
             k(d)=F(p),\quad j\in K,\quad k\in K_* .
$$

这里只按谓词收集，不在各非空纤维中作选择。因 $F(p)<b$ 且 $p<p'$ 时 $F(p)<p'$，不同临界点对应互不相交的区间。由 70 第三节可知各图固定 $b,h(A),h(Y)$，有 $s_r\in h(Y)$，且所需分离、交换、保持前图和固定彼此临界列全部成立。

第一层取全部 r 在 $V_{b+\omega}$ 上的限制。对任意 $\eta,\tau<\Lambda$，依序取 S 中超过 $b+\omega,\eta$ 的前 $\tau$ 个首跳 $u_\xi$，令 $\Gamma_\xi=u_\xi+\omega$。所有 r 固定 $u_\xi$ 及其有限后继，故限制给出相应高层，应用也与全高计算相符。这些层在 $V_\Lambda$ 中组成一个集合，任意两层间的限制满射由所用的同一批全图保证。于是整个存在断言对 $b,h(A),h(Y)$ 成立，沿 h 的初等性拉回即得所需的单个 $\mathcal R$。参数中不必加入 K 或 $\mathcal W$。

## 二　整族的低图迹必为零集

事实上只要一族有第一项和第三项的分离条件，就有

$$
                     T=\{s_q:q\in\mathcal R\}\notin\mathcal W.
$$

否则 I 属于共同的第一坐标边际 U，而第二坐标也有同一边际 U，见 [66](66-a-deletion-invariant-sequence-measure.zh-CN.md)。因而能在 T 中找到 t，使 $c_0^t,c_1^t$ 同属 I。这与在两临界点处的分离冲突。

所以 70 的大集上任意有限分离元组可同时延伸，以及本篇在任意大集中取得一整族可同时升高的图，可以同时成立。若把后者加强为一整族的低图迹本身仍为大集，就会矛盾。

还有一条单独的限制。即使只保留每个临界点上的低图迹，在无界多个临界点处各选一张图也未必合法。下一篇将由可数检验给出禁止这种选择的定理。
