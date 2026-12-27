# 同一理想反例中的选择恰在 $\mathfrak b$ 失败

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [86](86-unlabelled-counterexample.md)、[87](87-unlabelled-choice.md) 的行号模型 $R_D$。记 $\mathfrak b$ 为 $(\omega^\omega,\le^*)$ 中最小无界族大小。它及有关的实数族都在共同的低秩段内。

**定理。** 对所有 $D\subseteq\omega$ 有

$$
               R_D\models\mathrm{DC},\qquad
               R_D\models\mathrm{AC}_\theta
                               \iff\theta<\mathfrak b .           \tag{1}
$$

上界适用于每个具有该行号理想的 ZF 中间模型。下界的论证也适用于其中任何由 $B_R$ 和一张有标模有限表的地面限制生成的模型。因而 86 所区分的模型还能同时保持可数依赖选择及相同的序数长度选择界。

## 1　下界

先看 $\mathcal I=\{H:(\forall i)\ |H\cap C_i|<\omega\}$。每个 $C_i$ 都无限，取递增枚举。给 $H\in\mathcal I$，令 $f_H(i)$ 是使 $H\cap C_i$ 包含于该枚举前 $f_H(i)$ 项的最小自然数。对 $f\in\omega^\omega$，令 $H_f$ 为逐行取前 $f(i)$ 项的并。则

$$
               H_f\subseteq^*H_g\iff f\le^*g,\qquad
                            H\subseteq H_{f_H}.
$$

此外 $H\subseteq^*L$ 蕴涵 $f_H\le^*f_L$。所以 $\mathcal I$ 在模有限序下的最小无界族大小正是 $\mathfrak b$。

对每个 $D$，[81 §3](81-ideal-choice.md) 的候选表证明一字不改即可用于 $R_D$，只须在解码时用它自己的两个固定参数 $B_R$ 及 $O_{\mathcal I}|{\mathcal I_D}$。具体地，任一 $R_D$ 中的元素由这两个固定参数、地面数据及有限多个允许子列经有限修改而得。给 $K$ 中长 $\theta<\mathfrak b$ 的 $R_D$ 元素列，按 81 §1 先取每项的解码，将地面数据覆盖于一个地面可良序集合。所有用到的子列下标都由某个 $H\in\mathcal I$ 模有限包含。故用 $\vec u|H$ 及可良序的有限修改就能在 $R_D$ 中给出一个覆盖该列的共同可良序候选集。

对选择问题在候选集中各取第一个合格者。对可数依赖选择，先在 $K$ 中取链，再用可良序候选集上的有限链树反映回来，见 81 §3。这里 $B_R$ 就是各模型共有的 $\mathscr B_{\mathcal I}(\vec u)$，由 82 式 (4)。这些步骤没有把全体子列的有标表假设在 $R_D$ 内。

## 2　一条能检验 $\mathfrak b$ 的子列

选 $J=\{j_0<j_1<\cdots\}\in\mathcal I$ 如下。让 $j_n$ 是一个深度 $n+1$ 的段的顶点。在相邻两个所选顶点之间留出至少一个完整的深度不小于 $n+1$ 的段。每种深度无限次出现，故能依次取到。每行最多取一个顶点，所以 $J\in\mathcal I$。

置

$$
              b_r(n)=\left|(j_n,j_{n+1})\cap
                                    \bigcup_{i\ge r} C_i\right|.
$$

则 $b_{r+1}(n)\le b_r(n)$，而对 $n\ge r$ 严格小于，因为中间的完整段用到了第 $r$ 行。87 §1 的可行计数族是

$$
                 \mathcal F_J=\{f:(\forall r)\ f\le^* b_r\}.
                                                                    \tag{2}
$$

一方面任何 $H\in\mathcal I$ 在固定有限多行中只含有限多个点，故计数最终不超过 $b_r$。另一方面，在每个区间里取行号最大的 $f(n)$ 个位置，不够时全取。由 (2) 右侧，每个固定 $r$ 以前的行最终都不再使用，故所得集合属于理想，且计数最终恰为 $f$。

## 3　上界

对每个 $r$ 选两两不交的无限集 $A_r\subseteq[r,\infty)$。给定 $f\in\omega^\omega$，令 $h_f$ 在每个 $A_r$ 的前 $f(r)$ 项上取 $b_r$ 的值，其余取零。则 $h_f\in\mathcal F_J$，因为对给定 $t$，只有 $r<t$ 的有限个点可能违反对 $b_t$ 的要求。

反过来对 $h\in\mathcal F_J$，令

$$
                     g_h(r)=|\{n\in A_r:h(n)\ge b_r(n)\}|.
$$

由 $h\le^*b_{r+1}$ 及 $A_r$ 上的严格不等式，这个数有限。若 $h_f\le^* h$，则 $f\le^*g_h$，因为各 $A_r$ 互不相交。因此从一个大小 $\mathfrak b$ 的无界实数族取得的各个 $h_f$ 在 $\mathcal F_J$ 中无上界。这是 [迭代 75 §2](../iterations/75-choice-examples.md) 关于递减列下界的同一计算。

由第 1 节及 87 式 (2) 得 $\mu_J=\mathfrak b$。用 87 式 (3) 即得上界和 (1)。
