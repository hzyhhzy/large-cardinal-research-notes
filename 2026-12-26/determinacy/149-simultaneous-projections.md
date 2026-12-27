# 一张同时实现所有可数有序投影的表，恰到 $\Theta$ 处分岔

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿的索引长度可以不可数。每份分布检验只看一个给定的可数子列，同时满足全部检验的是一张函数表。用 ZF、AD 和 $\mathrm{DC}_{\mathbb R}$，记 $S=[\mathbb R]^{\le\omega}$，$\kappa=\omega_1$，$D$ 为 $\kappa$ 上的闭无界测度。对 $S$ 上的性质，说它**最终成立**，意为有某个 $s_0\in S$ 使每个 $s\supseteq s_0$ 都满足它。

## 1. 结论

对每个至多可数的序数集 $a$，用 $U_a$ 表示按 $a$ 的自然次序取的 $D$ 的有序积。具体用下列基集刻画，其依据见第 2 节。

$$
 X_C(a)=\{x:a\to\kappa:
         \forall i\in a\quad x_i\in C,\quad
                          x_i>\sup_{j\in a\cap i}x_j\},
                  \qquad C\subseteq\kappa\text{ 闭无界}.            \tag{1}
$$

空前缀的上确界是零。

对任一序数 $\theta$，考虑如下要求。存在一份 $F:S\to{}^\theta\kappa$，使对每个至多可数 $a\subseteq\theta$ 和每个 $E\subseteq{}^a\kappa$，

$$
          E\in U_a\quad\Longleftrightarrow\quad
                        F(s)|a\in E\ \text{最终成立}.               \tag{2}
$$

**定理。**

* 若 $\theta<\Theta$，总有 (2)，甚至每个 $F(s)$ 的非零支撑都至多可数。
* 在 $\theta=\Theta$ 时，(2) 成立当且仅当 $\Theta$ 单射到 $\mathcal P(\mathbb R)$。即使只要求对每对 $i<j<\Theta$ 有 $F(s)_i<F(s)_j$ 最终成立，也等价。
* 所以上升到 ZF 加 $\mathrm{AD}^+$ 后，$\mathrm{AD}_{\mathbb R}$ 恰好断言在 $\theta=\Theta$ 处无法做到 (2)。这不需要额外假定工作宇宙中实数上的正规细测度存在。由 $\mathrm{AD}_{\mathbb R}$ 得到不可能性这一向仍不需要 $\mathrm{AD}^+$。

这不是要求找到一条长 $\Theta$ 的严格递增可数序数列。每次检验所用的起点 $s_0$ 可以随具体的 $a,E$ 改变。

## 2. 可数投影的测度与选择要求

(1) 的基给出超滤，是 [134 第 3 节](134-mixed-club.md) 在 $\kappa=\omega_1$ 的情形。这里可以只用 $\mathrm{DC}_{\mathbb R}$。由 [Chan、Jackson、Trang，Fact 2.16(1)](https://doi.org/10.1017/fms.2023.130) 所列的 Martin 强分拆性质，任何固定可数长度的正确型序列二着色均有闭无界齐次集。缩到非零极限点以后，满足 (1) 的至多可数序列自动正确型。确实对其各项可用实数选择取得一份共尾 $\omega$ 列的见证。若从长度 $\omega_1$ 的分拆命题开始，只读指定的初段即可。每个正确型初段在闭无界集内可以延长至所需长度，在每次后续位置取超过旧上确界的前 $\omega$ 个闭无界点之上确界，可同时得到全部共尾见证。

有限个基集取共同闭无界限制。可数完备性可以用少于 $\omega_1$ 色的齐次性，或对可数个指定的大集选择各自的闭无界见证再交。这些见证是 $\omega_1$ 的子集，有一张从实数到 $\mathcal P(\omega_1)$ 的满射，由 [Moschovakis 编码引理及其推论](https://paulblarson.github.io/Tutorial_AD_plus.pdf#page=11)，所以只需 $\mathrm{DC}_{\mathbb R}$。同样固定一张

$$
                     r\longmapsto C_r
$$

从实数到 $\omega_1$ 上全部闭无界集的满射。空指标的积按单点主超滤处理。

## 3. 最小点递归

先设 $\theta<\Theta$，取 $p:\mathbb R\to\theta$ 满射，零长度另计。对每个 $s$，置

$$
                  C_s^*=\bigcap_{r\in s} C_r,\qquad b_s=p[s].
$$

这是闭无界集与一个至多可数的位置集。在 $b_s$ 上依序递归，取

$$
        F(s)_i=\min\{\delta\in C_s^*:
                              \delta>\sup_{j\in b_s\cap i}F(s)_j\},
                        \qquad i\in b_s .                           \tag{3}
$$

在其余位置补零。因为取上确界时至多有可数多项，所需最小点总存在。$\omega_1$ 的正则性在此由 $\mathrm{DC}_{\mathbb R}$ 即可。

检验给定的 $a,C$，只要 $s$ 含 $C$ 的一个实数码，且对 $a$ 中每个位置包含一个 $p$ 原像。这里只在一份固定的至多可数 $a$ 上选实数，可将这些要求一起装入一个 $s_0$。故 (3) 保证 $F(s)|a\in X_C(a)$ 最终成立。任意 $E$ 的一侧含基集，另一侧不可能同时最终成立，这就给出 (2)。

在 $\theta=\Theta$ 处，若 $\Theta\hookrightarrow\mathcal P(\mathbb R)$，用 [148 第 1 节](148-long-table-criterion.md) 的表 $p_i:\mathbb R\to i$，$0<i<\Theta$。此时对**所有** $i<\Theta$ 递归定义

$$
       F(s)_i=\min\{\delta\in C_s^*:
                            \delta>\sup_{j\in p_i[s]}F(s)_j\}.      \tag{4}
$$

第零步将 $p_i[s]$ 解释为空。也就是每一位只核对由该位自己的一张满射从当前样本读出的至多可数多位前驱。不同位置的前驱集不要求相互嵌套。

给定至多可数 $a\subseteq\Theta$ 以及闭无界集 $C$，只要 $s_0$ 含 $C$ 的码，并对 $j<i$ 都在 $a$ 中的每一对，含一个 $p_i$ 下 $j$ 的实数原像。这样对每个 $s\supseteq s_0$，每个 $i\in a$ 的计算都已包含 $a$ 中的所有更早项，故 $F(s)|a\in X_C(a)$。再次得到 (2)。

反过来，若仅有各对的最终严格递增，就有 $\Theta$ 个不同的 $S\to\omega_1$ 函数。用固定的实数满射编码其图，得到 $\Theta\hookrightarrow\mathcal P(\mathbb R)$。结合 148 式 (1) 即证第 1 节所有结论。

## 4. Martin 测度的等价表述

设 $W$ 为 $S$ 上任意可数完备细超滤。每个最终成立的条件都在 $W$ 下几乎处处成立，故式 (2) 的同一张 $F$ 满足

$$
                     (s\mapsto F(s)|a)_*W=U_a
                 \quad\text{对每个至多可数 }a\subseteq\theta .       \tag{5}
$$

因此 $F_*W$ 在整个 $\omega_1^\theta$ 上给出一个可数完备超滤，所有指定的可数投影同时正确。

总可以取 Martin 锥测度的像，按图灵度 $d$ 取 $s_d=\{x:x\le_T d\}$，见 [Trang–Wilson，§1](https://sites.cos.unt.edu/~ntrang/SpctPR.pdf#page=2)。每个至多可数的固定实数集可以编码成一个实数，所以只要 $d$ 在其码以上，就包含这份固定样本。故上述构造也可直接用图灵度作输入，得到所有投影的 Martin 测度版本。反向同样，若在图灵度上有 $\Theta$ 个函数模 Martin 测度成严格递增列，把其图沿实数到图灵度的满射拉回，就有 $\Theta\hookrightarrow\mathcal P(\mathbb R)$。

因此 ZF 加 $\mathrm{AD}^+$ 下，实数确定性等价于**没有 $\Theta$ 个从图灵度到 $\omega_1$ 的函数按锥测度严格递增**。也等价于不存在一张以图灵度为输入的表，同时实现全部可数有序投影。即使模测度的整个序数商很长，也不能把其序型或每项的单独存在，当作已经有一列实际的代表函数。

## 5. 支撑在端点的变化

在 $\theta=\Theta$ 时，(2) 一旦成立，不能再要求这些列仅有至多可数个非零位置。否则对每个 $s$ 用 $\omega_1$ 依大小列出其支撑，取所有 $s$ 的并就会有实数满射到 $\Theta$。

更强地，每个满足 (2) 的表，最终每一列的非零支撑在 $\Theta$ 中无界。由 148 第 1 节此时 $\Theta$ 正则。对支撑有界的列取其严格上界，其余列记零，得到一个 $S\to\Theta$ 函数，必有共同界 $\eta<\Theta$。取 $\eta$ 以上任一固定位置，最终该位置非零，故最终支撑必须无界。同一证明表明对每个固定的闭无界 $C\subseteq\omega_1$，最终单列中取值属于 $C$ 的位置在 $\Theta$ 中也无界。没有在不同 $C$ 之间取一个共同起点。
