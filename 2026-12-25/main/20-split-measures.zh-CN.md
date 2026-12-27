# 20　两种下降为什么不能合并

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

> 后续进展见[最短反证](../obstructions/06-absorption-no.zh-CN.md)和[总表](Early-guide.zh-CN.md)。第二层末图及依赖它的加强均已被排除。本文保留原始推导，独立引理须按其实际前提使用。

考虑[任意关系版和向外版](19-open-rank.zh-CN.md)。固定封闭高度 $H$，把同一正规测度 $U$ 的两种能力分开。

* $S(U)$ 表示它支持第 19 篇 $A(H)$ 的全部作用和不动点集。
* $E(U)$ 表示在无界多处 $\theta$ 有 $e:V_{\theta+\omega}\to V_\eta$，临界点 $H$，$e(H)>\theta+\omega$，且 $U=\{X\subseteq H:H\in e(X)\}$。

由第 19 篇的稳定化和限制，$A^\uparrow(H)$ 等价于存在 $U$ 同时满足 $S(U),E(U)$。本篇的假设一直是这个加强版。下文说的测度都是非主正规测度。

## 1　比较关系和一个不用选择公理的秩

写 $W\lhd U$ 表示存在一个序列 $w$，使得在 $U$ 几乎处处 $w_\alpha$ 是 $\alpha$ 上的测度，并且

$$
X\in W\quad\Longleftrightarrow\quad
\{\alpha<H:X\cap\alpha\in w_\alpha\}\in U.
$$

也写作 $W=\Sigma_U w$。任何充分高的 $E(U)$ 见证都满足

$$
e(w)(H)=W.
$$

左边是 $H$ 上的测度。对每个 $X\subseteq H$，用 $e(X)\cap H=X$ 代入，逐个检查其成员即可。目标含有所有这些 $X$。

当 $E(U)$ 成立时，序数函数商 $Q_U={}^H H/U$ 以模 $U$ 的小于为序，良序，因为 $[f]\mapsto e(f)(H)$ 是保序单射。记其序型为 $o(U)$。一般的测度只在相应商良序时使用这个记号。

**秩引理。** 若 $E(U)$、$W\lhd U$ 且 $Q_W$ 良序，则 $o(W)<o(U)$。

取上面的 $e$。目标秩段包含计算 $Q_W$、其序关系和良序性所需的所有低秩集合。序型及相应序同构也可取到，因为可先把源高度取在它们的秩以上。于是 $U$ 几乎处处 $Q_{w_\alpha}$ 良序。记 $b(\alpha)=o(w_\alpha)$，其余处填零。每个有效值小于 $H$，否则低秩函数集的一个子集可满射到 $H$，违反封闭性。

对 $f:H\to H$，在 $f[\alpha]\subseteq\alpha$ 且有效时，令 $g_f(\alpha)$ 为 $[f\upharpoonright\alpha]_{w_\alpha}$ 在当地良序中的位置，其余处填零。闭包点构成闭无界集。由 $\Sigma_U$ 的定义，$[f]_W\mapsto[g_f]_U$ 是从 $Q_W$ 到 $Q_U$ 中 $[b]_U$ 严格前段的保序单射。故秩严格下降。特别地，这个关系在所有满足 $E$ 的测度之间有最小元原理。不需要为等价类选择代表，也不需要依赖选择公理。

## 2　降下任意关系版

令 $B_\alpha$ 收集所有在 $V_H$ 中支持 $A(\alpha)$ 的测度，即把 $S$ 的量词限制在 $V_H$ 内。$B_\alpha$ 是低秩集合。对任一个充分高的 $e$，$V_{e(H)}\models A(H)$，证法见第 19 篇。故 $\{\alpha:B_\alpha\ne\varnothing\}\in U$。

这里无需同时选取全部 $B_\alpha$ 的成员。把 $\langle B_\alpha:\alpha<H\rangle$ 编为一个低处谓词，取 $S(U)$ 给出的、保持该序列的作用 $J$，高度列为 $r$。因 $D=\{i:r_i=i\}\in U$，首点 $d=r_0$ 满足 $B_d\ne\varnothing$。任选一个 $b\in B_d$。对 $i\in D$，令

$$
w_i=J_{t_i}(b)\in B_i,\qquad t_i(\xi)=i+\xi,
$$

其余位置填空。于是 $W=\Sigma_U w\lhd U$。对每个充分高的 $e$，$e(w)(H)=W$，且 $V_{e(H)}$ 认为 $W$ 支持 $A(H)$。任意给定的集合高度都落在某个这样的 $e(H)$ 以内，作用的初等性是关于集合的绝对判断。因此

$$
\boxed{\exists W\lhd U\quad S(W).}
$$

## 3　降下向外图

固定任一 $S(U)$ 给出的作用，限制所有图到 $V_H$，记为 $J$。对每个 $\alpha<H$ 令 $\sigma_\alpha$ 为把 $H$ 递增枚举到 $H\setminus\{\alpha\}$ 的映射。若 $r_\alpha=\alpha$，定义

$$
v_\alpha=\{X\subseteq\alpha:\alpha\in J_{\sigma_\alpha}(X)\}.
$$

其余处填空。令 $W'=\Sigma_U v\lhd U$。对任意充分高的 $e$，$e(r)_H=H$。在 $B=e(H)$ 上由 $e(J)$ 得到保序重排的作用。插入第 $H$ 位的图在 $H$ 产生的测度正是 $e(v)(H)=W'$。

给定任意 $\theta>H+\omega$，取 $B>\theta+\omega$。选 $\gamma\in(\theta+\omega,B)$。令 $g$ 固定 $H$ 之前且把 $H+\xi$ 送到 $\gamma+\xi$。这是 $B$ 上的增映射。它分解为 $g=q\circ\sigma_H$，其中 $\sigma_H$ 此处在 $B$ 上使用，$q(H)=H$，其余点令 $q(\sigma_H(\xi))=g(\xi)$。$q$ 严增且固定到 $H$ 为止。因此 $e(J)_q$ 固定 $H$，$e(J)_g$ 仍在 $H$ 产生 $W'$。它把 $H$ 送到 $e(r)_\gamma\ge\gamma$。将这张图限制到 $V_{\theta+\omega}$，对应目标取其像高度的秩段，即得

$$
\boxed{\exists W'\lhd U\quad E(W').}
$$

实际上，固定的每个原作用都给出这样的 $W'$。目标秩段包含整个 $B$ 的所有增自映射，故这里没有遗漏外部的 $g$。

## 4　精确的障碍

假定 $A^\uparrow(H)$，在同一 $H$ 的所有同时满足 $S,E$ 的测度里取 $o(U)$ 最小的一个。则 **第 2 节产生的任何 $W$ 都不满足 $E$，第 3 节产生的任何 $W'$ 都不满足 $S$**。否则第 1 节的秩引理直接反证最小性。

这说明若能把两种下降合在同一个测度上，就会彻底排除向外版。现有证明只说明两类较小的测度分别非空，不能交换或合并见证。还可验证两类在某种意义下相当接近，见下一篇。
