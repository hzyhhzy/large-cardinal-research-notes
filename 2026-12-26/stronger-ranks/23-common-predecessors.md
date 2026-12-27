# 23　所有真实测度的共同前驱

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [20](20-virtual-support-at-the-first-target.md)，在 ZF 中假设 $10(d)$。记 $\mathscr U_d$ 为 $d$ 上所有 $d$ 完备超滤，包含主超滤，$\lhd,\rho_d$ 取自[旧稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 对整个 $\mathcal W_d$ 的比较。称 $U_e$ 为真实测度，若它在临界点 $d$ 处由某个

$$
                           e:V_{d+1}\prec V_{H+1}
$$

导出。这里不限于见证 10 的长图，也不要求 $U_e$ 支撑低处的自图族。

## 一　真实测度以下，秩不等式恰好是比较关系

**定理。** 任给真实测度 $U_e$ 与 $B\in\mathscr U_d$，有

$$
      B\lhd U_e
      \quad\Longleftrightarrow\quad
      \rho_d(B)<\rho_d(U_e)
      \quad\Longleftrightarrow\quad
      B\in T_e=\{e(w)(d):w:d\to V_d\}.
$$

当 $B$ 是正规测度时，求和表示还可在 $U_e$ 几乎处处使用非主正规超滤。

由 [20 第三节](20-virtual-support-at-the-first-target.md) 和[旧稿 24、25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)，$\mathscr U_d$ 的每个同秩层都可用一个 $d$ 的子集隔离其中任一成员。设 $K_d=\sup_{B\in\mathscr U_d}(\rho_d(B)+1)$。有

$$
                 V_{d+1}\subseteq T_e,\qquad
                 T_e\cap K_d=\rho_d(U_e).
$$

后一个等式用到首漏等式和初段性。具体地，若 $\xi\in T_e\cap K_d$，取首个不小于 $\xi$ 的非空秩层，其秩及该层本身在 $T_e$ 中。用隔离集读出任一成员 $C$。因 $C$ 的函数商序型至少为 $\xi$，用代表函数便能读出每个 $\zeta<\xi$。这里仅需 $T_e$ 对 $V_H$ 中有限参数的唯一定义封闭。由同一层隔离，$\rho_d(B)<\rho_d(U_e)$ 意味着 $B\in T_e$。比较关系蕴含严格秩不等式是定义。

剩下要从 $B=e(w)(d)$ 推出 $B\lhd U_e$。求和公式直接由

$$
             e(\alpha\mapsto A\cap\alpha)(d)=A\qquad(A\subseteq d)
$$

得到。但还要检查 $w(\alpha)$ 在几乎处处属于 $\mathcal W_\alpha$，其定义用的是所有值小于 $d$ 的函数。不能只检查值小于 $\alpha$ 的函数，也不能从可数完备直接推出商良基。

在 $V_{d+1}$ 取一项真实陈述，存在固定 $a<d$，对每个 $\xi<d$ 都有 $V_d$ 的初等自图，临界点为 $a$，首跳高于 $\xi$。这来自 10 的任一次响应。图和 $V_d$ 的满足关系都可编码为 $V_d$ 的子集，因而沿 $e$ 搬运，得 $V_H$ 的初等自图 $q$，其中 $q(a)$ 在 $H$ 可任意高。取一张使

$$
                             q(d)\ge q(a)>\Theta(\mathcal P(d)).
$$

按 [19 第二节](19-separating-the-support-from-the-outer-map.md) 的归属分型，在 $q(d)$ 上由所有 $q(A), A\in B$ 分出的非空型可按首点良序，型数至多由 $\mathcal P(\mathcal P(d))$ 的子集满射。需要时把上式右端提高到 $\Theta(\mathcal P(\mathcal P(d)))$，它仍小于 $H$。每一坏型都不在 $q(B)$，故全真型在 $q(B)$。取其中一点 $\eta$。对任意 $f:d\to H$，由 $H$ 正则有 $f\in V_H$，所以

$$
                        [f]_B\longmapsto q(f)(\eta)
$$

保序嵌入 $H$。在此论证中不要求 $q$ 的临界点为 $d$。

于是 $V_H$ 看见对于每个 $\beta<H$，值小于 $\beta$ 的 $d$ 上函数模 $B$ 成良序。沿 $e$ 在种子 $d$ 求值，得 $U_e$ 几乎处处 $w(\alpha)$ 是 $\alpha$ 上的超滤且对每个 $\beta<d$，值小于 $\beta$ 的商良序。因为 $\alpha<d$ 时每个 $\alpha\to d$ 都有界，任何一个等价类以下的类都能改用同一界内的代表，故整个商良序。此即 $\mathcal W_\alpha$ 的要求。正规性与非主性在 $B$ 具备时也直接沿 $e$ 判断。定理得证。

特别地，对 $d$ 完备超滤而言，真实测度的严格前驱集完全由其秩决定。两张不等秩的真实测度可比较。同秩的不同测度有相同的 $d$ 完备前驱，尚未推出它们相等。

## 二　低处检验的所有见证都有统一有界的逼近

令 $\mathcal A\subseteq\mathscr U_d$ 在每个实际 $V_H$ 中由同一个公式和同一组参数 $d,X_1,\ldots,X_k$ 定义，$X_i\subseteq V_d$。这是对定义在各目标间绝对性的要求。对 $Y\subseteq d$ 定义

$$
     m(Y)=\min\{\rho_d(B):B\in\mathcal A,\ Y\in B\}
$$

且仅在有候选时定义，令 $\delta=\sup\{m(Y)+1:m(Y)\text{ 有定义}\}$。

**定理。** 对每个真实测度 $U_e$，有

$$
                       \delta<\rho_d(U_e).
$$

因此在拓扑基本开集 $[Y]=\{B:Y\in B\}$ 下，$\mathcal A$ 的闭包等于其秩小于 $\delta$ 的子族的闭包。该子族每个成员都是所有真实测度的严格前驱，故没有一个是真实测度。

事实上 $Y,\mathcal A\in T_e$，故每个有定义的 $m(Y)$ 在 $T_e\cap K_d$ 中，严格小于 $\rho_d(U_e)$。于是 $\delta\le\rho_d(U_e)<K_d$。又 $\delta$ 本身也能在 $V_H$ 中由允许参数读出，所以严格小于 $\rho_d(U_e)$。给每个非空邻域取最小秩即有结论，完全不需要同时选取代表。

例如可取 $\mathcal A$ 为满足 [19](19-separating-the-support-from-the-outer-map.md) 的 $P(d,B)$、全二阶切点反射及多值正规性的所有正规测度。于是对 10 的真实支撑测度 $D$ 的每个邻域，既有本节给出的共同前驱，又有 [20](20-virtual-support-at-the-first-target.md) 给出的高秩非真实测度。两端都能通过同一批低秩检验。

## 三　最小实现目标中的平稳逼近

取 10 的最小目标 $L$，相应的长图 $p$ 与 $D=U_p$。在 $V_L$ 中求 [21](21-stationary-families-and-closure.md) 的 $\mathcal S_d$。这个集合由 $d$ 在 $V_L$ 中定义，未必在其他 $V_H$ 中定义出同一集合。所以第二节的计算现在只对 $p\restriction V_{d+1}$ 作一次，得到某个 $\delta_L<\rho_d(D)$，使

$$
        D\in\overline{\{B\in\mathcal S_d:\rho_d(B)<\delta_L\}},
        \qquad
        \forall B\in\mathcal S_d\
        (\rho_d(B)<\delta_L\ \Longrightarrow\ B\lhd D).
$$

这里第一式用了 21 的闭包结论，第二式用了第一节。因此这一处逼近可完全在 $D$ 的严格前驱中进行，而且这些前驱确实在 $V_L$ 中反复由上方的平稳族实现。

若 $d$ 也取最小，则 [22 第三节](22-average-and-invisible-disagreement.md) 对任一次响应的 $B_+$ 可选在这个有界秩子族中。对 $B_-$ 也可作同样改进。先按原证明取 $B_-$，将 $\mathcal S_d$ 再限制到在相应直极限 $N$ 上与 $D$ 一致的成员，并在其中要求 $d\setminus S$ 大。此限制在 $V_L$ 中可由 $d$ 和该族的外码定义，因为在 $N$ 上与 $D$ 一致只需按跳点尾段判定。外码属于 $V_{d+1}$，见 [09](09-external-coding.md)。因此其最小秩仍严格小于 $\rho_d(D)$，再取一个达到最小值的成员即可。若同时考虑所有响应，按外码取这些最小秩加一的上确界，仍如第二节得到严格低于 $\rho_d(D)$ 的统一界。

本节与第二节的差别在于 $\mathcal S_d$ 的定义使用了 $V_L$ 中无界高处的图。对这一集合没有把低于 $D$ 的结论加强成低于所有真实测度。
