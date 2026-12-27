# 每一个有限块都含原始投影时，极限长度的序数作用完全相同

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 $N=M[J]$ 内，记标准种子测度为 $\mu=\mu_J$，长度 $\rho$ 的序数作用为 $D_\rho$。这里使用 [118](118-veblen-iteration.md) 所定义的有限支撑项，不假定有真正的无穷 Fubini 积测度。

取任意非零极限序数 $\rho$，给定一列测度 $V_i$ 及推前函数，使

$$
     \mu^{\otimes r_i}\longrightarrow V_i
                            \longrightarrow\mu\qquad(i<\rho)
$$

其中 $0<r_i<\omega$。两张箭头都只要求是测度推前。测度的底集可随 $i$ 变动。更一般地，第二张箭头只在某个序型为 $\rho$ 的下标子集上给出也可以。

**定理。** 对任意序数 $\alpha$，各位置用对应的 $V_i$ 作有限支撑项，按各有限支撑上的顺序积比较，得到的良序恰好长

$$
                              D_\rho(\alpha).                      \tag{1}
$$

即使 $r_i$ 无共同有限上界也成立。

## 1　两个方向的比较

按 [124 §1](124-finite-projection-iteration.md)，将第 $i$ 项变为连续 $r_i$ 个 $\mu$ 位置上的函数，可将题中商序嵌入到用 $\mu$ 的长度 $\sum_{i<\rho}r_i$ 的商。把 $\rho$ 按连续的 $\omega$ 段分开，每段的和恰为 $\omega$，故总长仍为 $\rho$。这也证明题中的商良基。相反，在给出的下标子集上用第二种推前，可以把长度 $\rho$ 的原始商嵌入题中的商。比较两个良序的长度即有 (1)。

两张具体序嵌入一般并不互逆，不能从这段论证把所有项逐项对应到相同的序号。

## 2　任意保参数见证的一次右复合

若 $U$ 是 $N$ 内的保参数真见证，取 $p=U\circ J$ 的适当化，则

$$
        N_p=N,\qquad
        D_\rho^p(\alpha)=D_\rho^J(\alpha)
                     \quad(\rho\text{ 非零极限},\
                                  \alpha\in\mathrm{Ord}).          \tag{2}
$$

第一式因为 $p$ 的 $\Theta$ 以下不动点恰好是 $J$ 的。用到 $U$ 固定所有这些点，由 [30](30-stationary-generation.md)。第二式用

$$
        \mu^{\otimes(r+1)}
             \longrightarrow\mu_U\otimes\mu
                  \simeq\mu_p\longrightarrow\mu .
$$

第一箭头由 124，末箭头取最后一个变量。中间同构为 [116 §1](116-finite-right-padding.md) 的普通复合计算。明确地说，写 $u=U|V_\lambda,\ j=J|V_\lambda,\ \Delta=J|X$，则联合种子为
$(U(\Delta)(u),U(j))$，其判据使用 $U(J(R))$。其中 $R\subseteq X^2$ 在 $M$ 内，可用 $X$ 的子集编码，在有关有界层内处理。第二个种子的自然延拓可以反读第一个种子的原像 $u$。于是这对种子在普通复合下生成 $X$，与低图 $p|V_\lambda$ 互相有限表示。这里没有在所有序数上预设适当化与原普通复合相同。得到两有限测度的同构以后是同一个 $N$ 中的计算，故 (1) 对任意值域界适用。

也可把 $V_i$ 换成每项各自选定的 $\mu_{U_i}\otimes\mu$，或在其中穿插单独的 $\mu_{U_i}$ 和原始 $\mu$，只要能输出 $\mu$ 的位置仍有序型 $\rho$，且所用函数已给在同一 $N$ 中。这时 (1) 在所有序数上仍完全相同。

## 3　逐块比较图固定全体序数

在 (2) 的情形，令 $H_\xi$ 为 [125](125-limit-stage-comparison.md) 比较 $p,J$ 的图。则

$$
                       H_\xi|\mathrm{Ord}=\mathrm{id}.             \tag{3}
$$

先证明 $\xi=1$。[25 §2–3](25-iterated-comparison.md) 的图 $F=H_1$ 由各有限阶段的相容族计算。在 $\widehat p$ 的目标中对其定义施像，所得图相同。具体说，起点换为 $N_1^p$，$p_m$ 变为 $p_{m+1}$，其到首次极限的图向后移一位，另一边由 $\widehat p^{\circ m}(\widehat I_0)$ 给的图也向后移一位。目标模型不变，因为 $p$ 保两参数。每个有限阶段代表都可推进一步，故所定义的类图在两个模型中相同。这个比较逐个集合执行，不要求整份类图属于任一集合。

若 $F$ 漏了序数，最小的一个在两边的定义相同，故被 $p$ 固定。由 118 及 (2)，

$$
       \operatorname{Fix}p=D_\omega^p[\mathrm{Ord}]
                            =D_\omega^J[\mathrm{Ord}].
$$

右侧却包含于 $F[\mathrm{Ord}]$，矛盾。故 $F$ 在序数上满，从而恒等。这个论证也可避开类图定义不变的说法。取每个 $m$ 的 $\widehat p^{\circ m}(\widehat I_0)$ 在序数上的值域，则其可数并恰为 $F[\mathrm{Ord}]$，各项随 $m$ 递增，取像只去掉第一项，故最小缺口仍被固定。

在任意后继块中用 125 §2 的搬运，每一步的局部比较同样逐点固定序数。极限处 125 §3 的任一目标序数都能从较早阶段表示，故比较依然在序数上满。由此得到 (3)。

一个后果是 $\rho=0$ 或 $\rho$ 为任意非零极限时，

$$
 \begin{gathered}
    \mathrm{HOD}^{N_\rho^p}=\mathrm{HOD}^{N_\rho^J},\\
    \mathcal P(\alpha)^{N_\rho^p}\subseteq
                   \mathcal P(\alpha)^{N_\rho^J}
                               \qquad(\alpha\in\mathrm{Ord}).
 \end{gathered}
$$

第二式由 $H_\xi$ 对序数的固定性直接得到。第一式中，两个模型的同一序数定义给出同一序数集，因为每份定义可用同一组序数参数在源侧执行，并由初等性传往目标。最后用规范良序将任一 HOD 成员的传递闭包及隶属图编码为序数集即可。

同理对相对化的纯底模 $L(X_\rho^p)$ 及 $L(X_\rho^J)$ 仍成立。特别取 [27](27-incomparable-grounds.md) 的 $p=(J_1\cdot J)\circ J$，首次极限处的 HOD 完全相同，在所有序数集上有一个方向的包含，而两个扩张底仍然不可比较。该例的序数集包含也可看出严格性。在 $G_p$ 中取共同秩段 $Y$ 的一份良序枚举，比较图将它原样送入 $G$。将 $x_0\subseteq Y$ 沿此枚举编码，就是 $G$ 中而不在 $G_p$ 的一个序数集。
