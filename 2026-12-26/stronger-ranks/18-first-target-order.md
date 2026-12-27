# 18　首次实现高度的序型与一个固定的函数商

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇的分离结论只用低处的一张非平凡自图和一张足够高的外图。与 [17](17-isolated-targets.md) 不同，局部判据只提外图，不需要每张测度还支持非平凡自图。

## 一　假设与记号

在 ZF 中固定封闭高度 $d$。统一用

$$
       p:V_{d+\omega\cdot3}\prec V_{H+\omega\cdot3},\qquad
       \operatorname{crit}(p)=d,\quad p(d)=H
$$

作外图，$U_p$ 在 $d$ 处导出。对于 $Y\subseteq d$，若它属于至少一张这样的 $U_p$，令 $m(Y)$ 为所有相应 $H$ 的最小值。令

$$
                M=\{m(Y):Y\subseteq d,\ m(Y)\text{ 有定义}\},\qquad
                \gamma=\operatorname{otp}(M).
$$

这里的 $M$ 是序数集，与 [08](08-direct-limit.md) 的类模型无关。$M$ 为集合，不需给每个 $Y$ 选择一张图。

假设有一张外图 $p_*$ 的目标 $L>\sup M$。另假设有一张足够高的秩段初等自图 $q$，固定 $d$ 且临界点小于 $d$。例如 $q$ 的高度超过 $L+\omega$ 即可。使用[旧稿 24](../../2026-12-25/obstructions/24-first-gap.zh-CN.md) 和[旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 的结论，记

$$
 K_d=\sup\{\rho_d(B)+1:B\text{ 是 }d\text{ 上 }d\text{ 完备超滤}\}.
$$

所有这些超滤的函数商良序，序型 $o(B)<K_d$，且 $\rho_d(B)\le o(B)$。每个固定秩层里，任一超滤都可由一项 $A\subseteq d$ 与同层其他超滤隔开。还有

$$
                       K_d<\Theta(\mathcal P(d)).
$$

这里 $\Theta(X)$ 取从 $X$ 的子集可满射到的序数的上确界。上述低处秩、商和层都能在任一外图目标的 $V_H$ 中正确计算。因为 $H$ 封闭，所用集合都在有界的秩内。

## 二　一个函数读出目标的位置

在 $V_d$ 中对 $\alpha<d$ 计算同样的首次实现高度集 $M_\alpha$，只计算目标小于 $d$ 的外图。非封闭 $\alpha$ 处置空。定义

$$
                          g(\alpha)=\operatorname{otp}(M_\alpha).
$$

这是 $d\to d$ 的函数。每个 $M_\alpha$ 由 $\mathcal P(\alpha)$ 的子集满射覆盖，所以在 $d$ 中有界。

对任一外图 $p$，记 $B=U_p$。则

$$
 \boxed{\quad
      [g]_B=p(g)(d)=\operatorname{otp}(M\cap H)<\rho_d(B).
      \quad}                                                     \tag{1}
$$

其中 $[g]_B$ 记它在 $d^d/B$ 良序中的序号。中间等号因为 $V_H$ 对每一个低于 $H$ 的首次实现都计算正确。它也拥有全部 $Y\subseteq d$，故没有遗漏这部分的候选者。

为证其余两步，取种子集合 $B_0=\{p(f)(d):f:d\to V_d\}$。它含 $d$ 和每个 $Y\subseteq V_d$，并且对 $V_H$ 中的有限参数唯一定义封闭。任取 $\xi<\operatorname{otp}(M\cap H)$，对应的首次高度 $m(Y)$ 可在 $V_H$ 中由 $d,Y$ 定义，其在该序数集中的位置 $\xi$ 也可如此定义。故从零到 $\operatorname{otp}(M\cap H)$ **包括末项**都属于 $B_0$。由旧稿 24，首个漏掉的序数是 $\rho_d(B)$。即使 $q$ 的原始高度不超过某个特别大的 $H$，首漏等式的证明仍用相同的低处秩层隔离结论，后者已由 $p_*,q$ 给出。函数商按 $[f]_B\mapsto p(f)(d)$ 保序双射到 $B_0$ 中的序数，故在这段初段上恒等，(1) 得证。

## 三　不能统一读出 $\gamma$

称一个序数在各 $V_H$ 中可统一读出，意指同一公式用 $d$ 和同一固定的有限个 $V_{d+1}$ 参数，在每一个实际的外图目标 $V_H$ 中唯一确定该序数。

**分离引理。** $\gamma$ 不能这样读出。

否则在 $d$ 上定义集合 $X$。对 $\alpha<d$，在 $V_d$ 中以 $\alpha$ 代替 $d$，把各固定参数截到 $V_\alpha$ 来运行该公式。若得到唯一序数且该序数不大于 $g(\alpha)$，则令 $\alpha\in X$。沿任一 $p$ 搬运，在种子 $d$ 处参数截断恰好恢复原参数。因此

$$
                    X\in U_p\quad\Longleftrightarrow\quad
                                  \operatorname{otp}(M\cap H)\ge\gamma .
$$

由 $p_*$ 知 $X\in U_{p_*}$。可是其首次实现高度 $m(X)$ 在 $M$ 中，这个高度处的初段序型严格小于 $\gamma$，矛盾。

任何小于 $\Theta(V_d)$ 的序数都有一个定义在 $V_d$ 的某个子集上的预良序作码。其关系用一个 $V_{d+1}$ 参数编码即可，各 $V_H$ 读出的序型一致。$\Theta(V_d)$ 自身也由 $d$ 一致定义。因此

$$
                \Theta(V_d)<\gamma<\rho_d(U_{p_*})<K_d.            \tag{2}
$$

后一半使用 (1)。这里没有假设 $V_d$ 可良序。

## 四　同一个函数在其他正规测度上的序位必须共尾

**定理。** 记 $\mathcal N$ 为 $d$ 上所有非主正规 $d$ 完备超滤。则

$$
                         \sup_{B\in\mathcal N}[g]_B=K_d.
$$

更一般地，$\mathcal N$ 可以替换成任一在各 $V_H$ 中从允许参数统一定义的子族，只要该子族含有 $U_{p_*}$。例如可以再要求 $[g]_B<\rho_d(B)$，亦可加入在各 $V_H$ 中绝对的有界秩测度检验，只要 $U_{p_*}$ 通过这些检验。

若不共尾，则令 $\delta=\sup_B([g]_B+1)<K_d$。这在各 $V_H$ 可统一读出，且由 (1) 知 $\delta>\gamma$。取不小于 $\delta$ 的首个实际 $d$ 完备超滤秩 $\mu$。它也可统一读出。取达到 $\mu$ 的一张 $E$，用一项固定的 $A\subseteq d$ 把它与同秩层的其他成员隔离。于是 $E$ 可由这些允许参数在各 $V_H$ 一致恢复。因

$$
                         \gamma<\delta\le\mu\le o(E),
$$

可取单个 $f:d\to d$ 在 $E$ 的函数商中代表 $\gamma$。把其图作为又一个允许参数，就能统一读出 $\gamma$，与第三节矛盾。

相反，由 (1) 所有实际外图测度的 $[g]_B$ 至多为 $\gamma$。所以即便限定为第四节那些通过额外检验的正规测度，其中未由所述真实外图实现的部分仍给出共尾于 $K_d$ 的序位。这里用的是同一个 $g$，没有随测度更换函数。

## 五　在平稳方程下应用

若在封闭 $\Theta$ 上有 [07](07-stationary-equations.md) 的一次响应，在 $V_\Theta$ 中取其共同临界点 $a$ 作 $d$。外图目标在该模型无界，故可超过其内的 $\sup M$。[13](13-unbounded-jumps-to-samples.md) 第一节和 07 的测度条款给出 $V_a$ 的非平凡自图 $t$，其 $F_t\in U_K$。取更晚的高图 $k$，则 $k(t)$ 是所需的 $q$，高度可超过先前所选目标且固定 $a$。因此 (1)、(2) 和第四节的共尾性都在 $V_\Theta$ 中成立。它们区分了真实外图和通过给定低秩检验的测度，未建立原假设的相容性。
