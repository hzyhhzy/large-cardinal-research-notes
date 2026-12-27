# 35　同一个下图可把整个低秩图族送到任意高的带参数图族

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

续 [34](34-uniform-seed-prediction.md)。取最小的 rank Berkeley 基数 $\delta$，并照 [27](27-unbounded-upper-fork.md) 预先增大 $b,H$，使所有真图固定 $\delta$，且 $b>\delta+\omega$。以下 $x$ 是 [34](34-uniform-seed-prediction.md) 的固定输入，$c=m(x)$。记

$$
              B=V_b,\qquad \mathcal D=\{h\restriction B:h\in\mathcal H_x\}.
$$

$\mathcal D$ 是 OD 集合，不要求其每个成员都是 OD。图的应用以 $s\cdot t$ 表示，按有界秩上的限制取像再取并。

## 1　同时实现

对任意 OD 对象 $Q$ 和足够高的任意秩 $\gamma$，可取一张 $d\in\mathcal H_x$，满足 $\operatorname{crit}d=c$，使对**每个** $h\in\mathcal H_x$ 都存在高度 $\gamma$ 的真图 $j_h$，有

$$
 \begin{gathered}
        j_h(x)=x,\qquad j_h(Q)=Q,\qquad
        \operatorname{crit}j_h=d(\operatorname{crit}h),\\
        j_h\restriction B=(d\restriction B)\cdot(h\restriction B),\\
        j_h(d(z))=d(h(z))
             \qquad (z\in B\text{ 或 }z<x\text{ 为序数}).
 \end{gathered}                                                   \tag{1}
$$

所有 $j_h$ 可组成一张表。还可同时要求它们固定 $G(x)$，并在 $V_{G(x)}$ 上的限制属于 $\mathcal H_x$。这里 $\gamma$ 取高于有关对象及计算所需秩即可。

证明取 [34 (4)](34-uniform-seed-prediction.md) 的上图 $e$，使 $e(F)(x)$ 编码 $(Q,\gamma,G(x))$，取它的配对下图 $d$。在该上图的域内记 $y=e(x)$，$G(y)=e(G(x))$ 仍是局部值。由 $F:x\to V_{r(x)}$，编码对象属于 $V_{r(y)}$，特别 $\gamma<G(y)$。由 [33 §2](33-local-fork-tower.md) 和 [27 §6](27-unbounded-upper-fork.md) 的内部端点计算，$e(h)$ 固定 $x$。又 $h(F)=F$，故 $e(h)$ 固定 $e(F)(x)$。令 $j_h=e(h)\restriction V_\gamma$ 即可。最后两式用 $e,d$ 在 $B$ 和 $x$ 上一致。

可以取 $\gamma$ 超过一切所需统一判定界，得到如下形式。给定 $Q$ 后，存在单个 $d$ 使所有 $(d\restriction B)\cdot s$，$s\in\mathcal D$，均有任意高的、固定 $Q,x,G(x)$ 的真延拓。因为失败的低图属于一个集合，对各自最小的失败高度取界即可。这里允许 $d$ 依赖 $Q$。低图在任意单个高度可延拓，不表示它们能沿一条兼容链延拓。

## 2　对低秩谓词的限制

对任意预定有限元数的 OD 关系 $R$，其自变量可取自 $B$ 或 $x$，令

$$
        R^d(\vec z)\quad\Longleftrightarrow\quad R(d(\vec z)).
$$

取 (1) 的 $Q$ 包含整个关系，得到

$$
                     R^d(h(\vec z))\ \longleftrightarrow\
                     R^d(\vec z)\qquad(h\in\mathcal H_x).       \tag{2}
$$

同一个 $d$ 适用于任意事先给定的有限个这种关系。若把一族关系编码为一张表作参数，一般只能得到整张表的相应结论，不能把所有移动的下标当作逐点固定。

也可以把 $R$ 取成任意高集合结构的真值表，含有限个 OD 常元。于是存在同一个 $d$，使该结构在参数 $d(\vec z)$ 与 $d(h(\vec z))$ 处的全部一阶真值一致，对所有 $h$ 及低元组同时成立。这比只要求某一对序数同类型更强。

## 3　共同不动点的一个后果

对 $\mu<\delta$，可取 $d\in\mathcal H_x$ 使

$$
                         \operatorname{crit}d=c,\qquad
                         d(c)>\mu .                            \tag{3}
$$

这里可在选择 $p$ 时预先固定一张 OD 表。对每个可能的 $\xi<\delta$，记录它作为 rank Berkeley 基数失败的最小高度 $\beta_\xi$ 及相应的一个序数下界，只对无限基数 $\xi$ 需要记录。整张表取一个共同秩界，由 [27 §1](27-unbounded-upper-fork.md) 加入相应标记。于是每张真图 $k$ 都满足

$$
             \kappa_\omega(k)=\sup_{n<\omega}k^n(\operatorname{crit}k)
                         =\delta .
$$

否则 $\xi=\kappa_\omega(k)<\delta$ 是无限基数，且由可数连续性固定。故 $\beta_\xi$ 及相应序数下界也固定。该下界若低于 $\operatorname{crit}k$，则 $k\restriction V_{\beta_\xi}$ 已给出反例。否则该下界属于 $[\operatorname{crit}k,\xi)$，必被 $k$ 移动，同样矛盾。

所以每张真图都移动从其临界点到 $\delta$ 之前的每个序数。在 (1) 中令 $Q$ 包含 $\mu$，取 $h=d$，则 $j_d$ 固定 $\mu$，而其临界点为 $d(c)$，得到 (3)。

特别地，$\mathcal H_x$ 中所有图在 $\delta$ 以内的共同序数不动点恰好组成 $c$。对于任意一张 OD 函数 $q:\delta\to\omega$，可以由 (2) 取 $d$ 使

$$
             q(d(h(\zeta)))=q(d(\zeta))
                          \qquad (h\in\mathcal H_x,\ \zeta<\delta).
$$

若取 $h=d$，则 $q$ 在 $\langle d^{n+1}(c):n<\omega\rangle$ 上常值。不能由此得到矛盾。若允许把依赖某个非 OD 轨道的函数当作 $q$，(1) 的证明便没有提供这种参数。
