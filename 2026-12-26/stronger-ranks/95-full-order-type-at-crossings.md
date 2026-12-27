# 95　各个固定测度之上，第二层分歧达到整个比较秩高度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [94](94-one-level-selectable-two-levels-impossible.md) 的 $\mathsf{Cover}(L,U)$、$A,\mathcal F_a$。本篇给出比不可选更强的纤维结论。证明借用了同组入射方向的一个办法，取给定可数列首次越过某个生成集的序数截段的位置。

## 一　使用生成集时需要的事实

记 $\mathscr U_a$ 为 $a$ 上所有 $a$ 完备超滤，包括主超滤，令

$$
                    K_a=\sup_{B\in\mathscr U_a}(\rho_a(B)+1).
$$

给定 86 的入射图 $t$ 临界点 $a$，有 $P(a,U_t)$，故取源端一次响应的成员 $i$ 得 $t(i):V_L\prec V_L$，它固定 $a$ 且临界点小于 $a$。因此对 $t$ 及 $\mathcal F_a$ 的每张 $v$ 都可用 [旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 的结论

$$
   K_a<L,\qquad \sup_n s_n^v=K_a,\qquad
   H_j=\{t(f)(s_j^t):f:a\to V_a\},\qquad H_j\cap K_a=s_{j+1}^t.
                                                               \tag{1}
$$

同样 $\sup_j s_j^t=K_a$。这里使用的低临界点自图只在 $L$ 内的固定秩段上作有限次应用取尾，$t,v$ 只用有界余量的超滤编码、小收集及谓词上的作用，见 94 第一节。没有要求 $L$ 是其中某个测度的最小实现目标。

每个 $H_j$ 含 $V_{a+1}$ 的全部元素，对 $V_L$ 中用其中有限个参数的唯一定义封闭。每张 $B\in\mathscr U_a$ 若 $\rho_a(B)<s_{j+1}^t$ 则在 $H_j$ 中，用其秩和一个同层隔离集即可。对任意 $v\in\mathcal F_a$，$B_n^v$ 确实属于 $\mathscr U_a$，因为 $v$ 固定小于 $a$ 的交的长度。

有一个可对所有 $j$ 同时使用的观察。给定任一外界表 $G:L\to V_L$，只要其图作为 $V_L$ 的子集属于 $\operatorname{ran}t$，就有

$$
                              G(a)\in H_j\quad(j<\omega).
                                                               \tag{2}
$$

因为 $G=t(g)$ 对某个 $g:a\to V_a$ 成立。$a\in H_j$ 可写成 $t(h)(s_j^t)$，故 $G(a)=t(g\circ h)(s_j^t)$，可把 $h$ 的越界值预先改成零。由覆盖，给定 $G$ 后能作此计算的 $a$ 组成 $U$ 大集。

例如，不可能在 $U$ 大集上同时选出函数 $G(a)$ 从 $V_{a+1}$ 的某个子集共尾到 $K_a$。若有，把其余位置补空，按 (2) 选一个相应的 $t$。每个输入都在 $H_0$，每个输出遂小于 $s_1^t$，矛盾。特别不可能一致选出任意可数共尾列。

## 二　穿越位置的精确宽度

令

$$
      G(a)=\{(B_n^v:n<\omega):v\in\mathcal F_a\}
                                \qquad(a\in A)
$$

其余位置填空。这些值都在 $V_L$ 中。取 $t$ 使 $a=\operatorname{crit}(t)\in A$，且 $G\in\operatorname{ran}t$。

任给 $v\in\mathcal F_a$ 和 $j<\omega$，令 $n$ 为满足

$$
                        s^v_{n+1}\ge s^t_{j+1}
$$

的最小自然数。由 (1)，$B^v_i\in H_j$ 对每个 $i<n$ 成立。所以由 (2)，

$$
       Z=\{s_{n+1}^w:w\in\mathcal F_a,\
                          \forall i<n\ B_i^w=B_i^v\}\in H_j.
$$

要计算 $Z$，只用 $G(a)$、有限前缀、$a$ 和 $n$，不必在 $V_L$ 内量化指向本身的全长图。

若 $\operatorname{otp}(Z)<K_a$，则该序型在 $H_j\cap K_a=s_{j+1}^t$ 内。于是每个序号都在 $H_j$，从 $Z$ 和序号唯一读出的每个成员也在 $H_j$，与 $s^v_{n+1}\in Z$ 矛盾。因此

$$
                        \boxed{\ \operatorname{otp}(Z)=K_a.\ }
                                                               \tag{3}
$$

选取 $j$ 充分大，就能让 $n$ 超过任何预定有限下界。故在 $U$ 几乎所有 $a$，对**每张** $v\in\mathcal F_a$，有任意晚的位置 $n$ 使以前每张种子测度完全不变，而第 $n$ 张种子测度的比较秩已有序型 $K_a$ 的不同取值。取 $n>0$ 时整张 $U_v$ 及 94 的第一层表已固定。这些不同秩由实际出现的第二层表给出。这里未对所有秩同时选取实现者。

若 $t$ 自己也在 $\mathcal F_a$ 内，取 $v=t$ 时恰有 $n=j$，因此在这张图的每个位置都有 (3)。特别当 $\mathcal F_a$ 取 86 的所有对应入射图时，在 $U$ 几乎所有 $a$ 存在这样一张逐位置有全宽度的图。

## 三　保留附加条件

同一论证适用于 $G(a)$ 中再按有限个 $H_j$ 参数切出的子族，只要仍含原来 $v$ 的种子列。例如可要求 $Y\in B^w_n$ 对预定 $Y\in B^v_n$ 成立，因为 $Y\subseteq a$。还可允许任意由 $G(a)$、$a$、有限个 $V_{a+1}$ 元素和小于 $K_a$ 的有限个序数在 $V_L$ 中唯一定义的条件。后者只需先增大 $j$ 使这些序数落入 $H_j$。结论保持任意晚的全宽度位置。

本篇用的是上端共同支撑与图像覆盖。对于单张 10 外图而没有这项覆盖的情形，同高度真实图的分歧另见 [56](56-cofinal-realizations-at-the-full-height.md)。
