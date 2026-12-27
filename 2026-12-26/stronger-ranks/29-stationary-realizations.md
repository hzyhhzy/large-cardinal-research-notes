# 29　平稳多次实现与仅仅无界多次实现

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [21](21-stationary-families-and-closure.md) 的 $\mathcal S_d$，在 $10(d)$ 的实现目标 $V_L$ 内计算。令 $D=U_p$，$X=V_{d+1}$，$\mathscr U_d$ 为 $d$ 完备超滤全体，$K_d$ 取 [26](26-inner-feedback-model.md) 的意义。以下平稳性在外部对整个 $L$ 说，和“每次实现中的跳点在该次高度内平稳”是两件事。

## 一　两类真实测度

对 $B\in\mathcal S_d$，考察

$$
 E_B=\{H<L:\exists e:V_{d+1}\prec V_{H+1},\
                      \operatorname{crit}(e)=d,\ U_e=B\}.
$$

因为 $B$ 能在 $V_L$ 内任意高处由整族实现，所以 $E_B$ 无界。在外部将其按 $E_B$ 是否在 $L$ 中平稳分成 $\mathcal S_d^{\rm st}$ 和 $\mathcal S_d^{\rm ns}$。

**第一项逼近。** 每个 $Y\in D$ 都属于一个 $B\in\mathcal S_d^{\rm st}$，甚至可使 $E_B\in p(D)$。

照 [21 第二节](21-stationary-families-and-closure.md) 取一族保持 $Y$ 的原响应 $K$，跳点集 $S\in D$，临界点 $a$。在 $p(K)$ 中取 $g(a)=d$。以

$$
                           \{g\cdot h:g<h,\ h\in p(K)\}
$$

为高处族。它在 $d$ 处的共同测度 $B=g(U_K)$ 含 $Y$，且在 $V_L$ 中属于 $\mathcal S_d$。每个首跳都可由该成员在 $V_{d+1}$ 上的限制实现。因此

$$
                            p(S)\setminus(d+1)\subseteq E_B,
$$

足以给出所述加强。

## 二　平稳实现的秩给出初等子结构

固定 $C\in\mathcal S_d^{\rm st}$，记 $r=\rho_d(C)$。在 $V_L$ 内，以 $X$、$K_d$、$\mathscr U_d$ 作三个带标签的论域。可附加任意有限批关系，只要它们在 $V_L$ 中能由 $d$、有限个 $X$ 中参数及小于 $r$ 的有限个序数定义。例如可带入 $\rho_d$ 的图、$\mathcal S_d$ 和成员关系。把所得结构记为 $\mathfrak M$。

**定理。** 在该结构中，保留整个 $X$、小于 $r$ 的序数、秩小于 $r$ 的 $d$ 完备超滤，得到一个初等子结构。

先证明如下闭包。凡在 $V_L$ 中用上述参数唯一定义的一个小于 $K_d$ 的序数，都小于 $r$。由 $L$ 封闭，$V_H\prec V_L$ 的 $H$ 包含一个闭无界集。可按全部公式对每个秩段内的参数元组取存在见证的最小秩界，取此函数的闭包点。选取充分高的 $H\in E_C$ 落在这个闭无界集里，取实现 $C$ 的 $e$。由 [23 第一节](23-common-predecessors.md)，

$$
            T_e=\{e(f)(d):f:d\to V_d\},
            \qquad X\subseteq T_e,\quad T_e\cap K_d=r .
$$

在 $V_L$ 中作的给定唯一定义在 $V_H$ 中结果相同。而所用参数都在 $T_e$ 中，故这个结果也在 $T_e$ 中。闭包得证。

任一保留的超滤都可从其秩及一项 $X$ 中的隔离集定义，故有限元组的参数仍具有上述形式。现在看初等子结构判据。若存在见证在第一论域，已全部保留。若在序数论域，取最小见证。若在超滤论域，取所有见证的秩的最小值。后二者均由闭包小于 $r$，故总有见证被保留。

同一证明也适用于 $r=\rho_d(D)$，直接用 $p\restriction V_{d+1}$ 和整个 $V_L$。此处不要求 $D\in\mathcal S_d$。

## 三　每个平稳实现都由低于它的非平稳实现逼近

给定 $C,r$ 如上，任取 $\xi<r$、$Y\in C$。在 $V_L$ 中取

$$
 \mu=\min\{\rho_d(B):B\in\mathcal S_d,\ Y\in B,\ \rho_d(B)>\xi\}.
$$

候选含 $C$，且定义所用参数符合第二节的闭包，故 $\xi<\mu<r$。取任一达到 $\mu$ 的 $B$。若 $E_B$ 也平稳，则可将相同的闭包用于 $\mu=\rho_d(B)$。所用的 $\xi$ 仍小于 $\mu$，于是推出 $\mu<\mu$，矛盾。因此所有这样的 $B$ 均属 $\mathcal S_d^{\rm ns}$，且 $B\lhd C$。也就是说

$$
          C\in\overline{\{B\in\mathcal S_d^{\rm ns}:
                                     \xi<\rho_d(B)<\rho_d(C)\}}
                 \qquad(\xi<\rho_d(C)).
$$

可同时要求 $B$ 满足任意有限批 $C$ 所满足的、带第二节所许参数的性质，只须先将 $\xi$ 提高到超过这些参数中出现的序数。

特别地，取 [23 第三节](23-common-predecessors.md) 的统一界 $\delta_L$。它在 $V_L$ 中由 $d$ 定义，严格小于 $K_d$，故严格小于每个 $\mathcal S_d^{\rm st}$ 成员的秩。因此

$$
 D\in
 \overline{\{B\in\mathcal S_d^{\rm ns}:\rho_d(B)<\delta_L\}}
 \ \cap\
 \overline{\{C\in\mathcal S_d^{\rm st}:E_C\in p(D)\}}.
$$

这两批逼近测度没有公共成员，左边每个成员都是右边每个成员的严格前驱。

## 四　参数限制的必要性

$\mathcal S_d^{\rm st}$ 没有非空子族能在 $V_L$ 内仅由 $d$ 和有限个 $X$ 中参数定义。否则取该子族的最小秩，在一张达到最小秩的测度处应用第二节就矛盾。即使另准用低于这个最小秩的序数作参数，证明仍然成立。

因此不能因为第一节的族在外部非空，就把它直接放进 [25](25-feedback-and-choice.md) 的可定义候选族位置。25 对 $\mathcal S_d$ 选出的有界秩见证，恰好都落在本篇的非平稳一侧。
