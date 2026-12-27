# 只在一个高度内取低对，得到全部不动点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [36](36-cross-height.md) 的记号、其第 2 至 4 节和第 6 节的策略压缩。仍依赖手稿 *A canonical model of set theory*、[02](02-external-games.md)、[07](07-descent.md) 和 [11](11-fixed-point.md) 的条件性论证。这里删去 36 第 1 节的第二条假设，并补上完整不动点。

## 1. 陈述

取 ZFC 中的不可达 $\mu$，在 $V_\mu$ 中令 $E$ 为普通 extendible 基数的类，$E_1=E\cap\operatorname{acc}(E)$。假设 $E_1$ 在 $\mu$ 中无界。取任意 $t\in E_1$。从 $M_0=V_\mu$ 开始，后继取 $F$，非零极限取交，则

$$
      W=M_t\models\mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}
        +\text{有真类多个 extendible}+\text{普遍弱准确定性},
                   \qquad W=F(W).                                \tag{1}
$$

这里可直接取 $t=\min E_1$。一旦固定，往后的下降列就恒定。这与 [08](08-all-games.md) 取外部谓词的方法不同，所有需要的嵌入都在 $V_\mu$ 中。

由 36 第 2 至 4 节，$M_s$ 对 $s\le t$ 都是传递 ZF 模型，含所有低于 $\mu$ 的序数，对外部可数列闭，符合 07 的输入。$M_s$ 相对于 $V_\mu$ 在 $d_s=\delta_{s+1}$ 处有覆盖和逼近，$\delta_i$ 递增枚举 $E$。对 $s<t$ 有 $d_s<t$。下文简写 $M_{s,\lambda}=M_s\cap V_\lambda$。

## 2. 三个可用集合结构表达的事实

先取统一的界 $a<\mu$。对每个 $s<t$，如果 $M_s$ 有一个值域博弈没有获胜弱准策略，就在外层选一个反例。令 $a$ 大于所有选出的棋盘与胜集的秩，也大于 $d_t$。这样的界存在，因 $t<\mu$，$\mu$ 正则。值域博弈指 [11 第 1 节](11-fixed-point.md) 的游戏。

取任一 $\lambda\in E_1$ 高于 $a$，以及任一 $s<t$。考察集合结构构成的对

$$
                       P=M_{s,\lambda},\qquad Q=M_{s+1,\lambda}.
$$

$\lambda$ 是 $M_s$ 的选取点。因此 $Q=N^U$，其中 $U$ 是 07 式 (1) 在 $\lambda$ 处的 ZFC 模型。$P,Q$ 都是 ZF 模型，在 $V_\mu$ 中对外部可数列闭。以下关于每个低对的断言都在 $V_{\lambda+\omega}$ 中为真。

**(i) 换字母表。** 对 $Q$ 的每个游戏和 $P$ 的每个从非空集合到该棋盘的映射，逐字逆像游戏在 $P$ 中有获胜弱准策略。这由 07 的第 1 节第 4 条先在 $M_s$ 中得到，再由 36 的第 6 节把策略压到 $P$。这里 $\lambda>d_s$ 是外层不可达。

**(ii) 值域博弈的后果。** 若 $P$ 有值域博弈确定，则 $P$ 与 $Q$ 有相同的序数集。对任意 $\eta,\tau<\lambda$，写 $C_\eta=\mathcal P(\eta)^P$，若

$$
                      h:C_\eta\longrightarrow C_\tau
$$

在 $P$ 中是保持可数交的布尔代数同态，便有 $h\in Q$。

确实，$P$ 的值域博弈确定已蕴含 $M_s$ 的值域博弈确定。这是因为一旦 $M_s$ 有反例，上面选的那个就在 $P$，而低处的策略也在 $M_s$ 获胜。任何反例对局及其记忆列都不会超出秩 $\lambda$。故由 11 的式 (1)，$M_s$ 与 $M_{s+1}$ 的所有序数集相同。

为说明关于 $h$ 的断言，对 $\xi<\tau$ 取

$$
                 U_\xi=\{S\in C_\eta:\xi\in h(S)\}.
$$

在 $U$ 中每个 $U_\xi$ 都是可数完备的 $Q$-超滤子。所需可数列未新增，且 $C_\eta=\mathcal P(\eta)^Q$。由手稿 Propositions 3.1、3.2，$U_\xi\in Q$，并有在 $Q$ 中对这些超滤子统一给序数码的单射 $\pi$。在 $P$ 中形成序数列 $\langle\pi(U_\xi):\xi<\tau\rangle$，由序数集相同它属于 $Q$。在 $Q$ 中用该列和 $\pi$ 恢复 $h$。$\tau=0$ 时结论直接。此证明只用 $h$ 及两个低模型，没有用 $h$ 是否来自某个给定的大嵌入。

**(iii) 生成。** $Q$ 中每个集合都在某个

$$
                     L_\alpha(C_\eta^Q)[F_\eta],
                                  \qquad\alpha,\eta<\lambda,       \tag{2}
$$

其中 $C_\eta^Q=\mathcal P(\eta)^Q$，$F_\eta$ 用 $V_\lambda$ 的外部 club 滤子。此处按照手稿中构造 $N$ 的次序与谓词约定，只需对构造中实际出现的集合测试该谓词。

先在 $U$ 使用 $Q=N^U$ 得到表示。对任一 $D\in Q$，$D\subseteq[C_\eta^Q]^{\le\omega}$，由 (i) 对恒等代换取得 $P$ 中的值域博弈获胜弱准策略。在 $U$ 和 $V_\lambda$ 中都可给裁判预选回答，成为同一方的普通获胜策略。两个模型对涉及的可数列分别都与 $P$ 一致。因此在两边，若 I 胜则 $D$ 含 club，若 II 胜则补集含 club。理由是令对手枚举任一个非空且对策略封闭的可数样本。于是两边的 club 谓词在所需测试上一致，逐层构造得到 (2)。反过来，在 $V_\lambda$ 用此谓词作出的这些层也都含于 $Q$。

这里三条结论可用 $P,Q,V_\lambda$ 及通常的集合结构满足关系表达。证明时用了高处的 $M_s$ 和辅助强迫，断言中不出现它们。

## 3. 送到同一高度以下的另一个低对

在 $V_\mu$ 中用 $t\in E$ 取

$$
      j:V_{\lambda+\omega}\longrightarrow V_{\nu+\omega},
      \qquad j(\lambda)=\nu,\quad \operatorname{crit}(j)=t,\quad
                       \lambda<j(t)<\nu<\mu .
$$

$\nu$ 不可达。若从一般的 extendibility 见证开始，只需对略大域取见证后再限制。令

$$
                    \langle R_s:s\le j(t)\rangle
                           =j(\langle M_{s,\lambda}:s\le t\rangle).
$$

对 $s<t$，$d_s<t$，故 [36 式 (4)](36-cross-height.md) 给出 $R_s=M_{s,\nu}$。由极限交和下降性，

$$
            R_t=W_\nu,\qquad j(W_\lambda)=R_{j(t)}\subseteq R_{t+1}.
                                                                    \tag{3}
$$

对每个 $X\in W_\lambda$，在每个 $M_s$，$s<t$，用同一式 (4) 得 $j\upharpoonright X\in M_s$，故

$$
                               j\upharpoonright X\in W_\nu .       \tag{4}
$$

秩界可由 $X$ 和 $j(X)$ 直接得到。将第 2 节对所有 $s<t$ 的统一断言传递，就得到 $P'=W_\nu$、$Q'=R_{t+1}$ 满足 (i)、(ii)、(iii)，把其中的外层 $V_\lambda$ 换为 $V_\nu$。这里没有假定 $R_{t+1}=F(W_\nu)$，也没有要求 $V_\nu$ 对 extendible 基数的计算与 $V_\mu$ 一致。

现在取任意 $W$ 中游戏 $(X,A)$。上面的 $\lambda$ 可任意取高，故可令 $X,A\in W_\lambda$。由 (3)、(4)，$j(X),j(A)\in Q'$ 且 $j\upharpoonright X\in P'$。于是 (i) 适用于 $(j(X),j(A))$ 及此映射。对每个 $x\in X^\omega$ 有 $j(x)=(j\upharpoonright X)^\omega(x)$，所以得到原游戏在 $W_\nu$ 中的获胜弱准策略。它在 $W$ 中仍胜，因为所有相关的可数列都在低秩内。这就得到了 $W$ 的普遍弱准确定性。

## 4. 识别低对的第二项

由 11 的式 (1)，$W$ 和 $F(W)$ 有相同的序数集。又由 36 第 6 节的压缩，$W_\nu$ 也有普遍弱准确定性，因为 $\nu>d_t$ 不可达。于是 (ii) 在 $P',Q'$ 处的前提已成立，所以

$$
                C_\eta^{Q'}=C_\eta^{W_\nu}=C_\eta^{F(W)}
                                \quad(\eta<\nu).                   \tag{5}
$$

由 (iii) 有

$$
                                 Q'\subseteq F(W).                 \tag{6}
$$

为看清这个包含，取高于 $\nu$ 的 $\lambda'\in E_1$。第 2 节 (iii) 也适用于 $P=W_{\lambda'}$、$Q=F(W)_{\lambda'}$，这里只用 07 和压缩，$\lambda'>d_t$。对 $\eta<\nu$，两个表示 (2) 的基底相同，见 (5)。$V_\nu$ 和 $V_{\lambda'}$ 对 $[C_\eta^{Q'}]^{\le\omega}$ 上的 club 判定完全一致，因为样本空间、闭包运算及其检验均在低秩内。故逐层比较到任何 $\alpha<\nu$，得到 (6)。

## 5. 完整不动点

先取 $A\in W$，$A\subseteq C_\eta^W$。在第 3 节取 $\lambda$ 高到包含 $A,C_\eta^W,\eta$。由 (3)，$j(A)\in Q'$。由 (4)，

$$
               h=j\upharpoonright C_\eta^W:
                       C_\eta^{W_\nu}\longrightarrow C_{j(\eta)}^{W_\nu}
$$

在 $W_\nu$ 中。这个映射保持布尔运算和可数交，因为所有输入可数列在原域内，且 $j$ 固定自然数。这里不要求 $j(C_\eta^W)$ 包含 $W_\nu$ 的每个 $j(\eta)$ 的子集，只要求 $j(S)$ 是这样的子集。于是 (ii) 给 $h\in Q'$。因此

$$
                         A=h^{-1}[j(A)]\in Q'\subseteq F(W).
$$

这就给出了所有 $C_\eta$ 的子集的一致性。

若 $W\ne F(W)$，取秩最小的反例 $x\in W\setminus F(W)$，则 $x\subseteq F(W)_\gamma$ 对某个 $\gamma<\mu$ 成立。在足够高的选取点用手稿 Proposition 2.4，在 $F(W)$ 中取从某个 $C_\eta$ 到 $F(W)_\gamma$ 的满射。沿它取 $x$ 的逆像，由上段此逆像属于 $F(W)$，所以 $x\in F(W)$，矛盾。等号成立。07 给出 $\mathrm{AD}_{\mathbb R}$，其余性质前面已得，证完 (1)。

## 6. 对恢复选择的应用

取高于 $d_t$ 的 $\tau\in E_1$，令 $M=W_\tau$，$U=(W[G])_\tau$，$G$ 为 07 的 $Q_\tau$ 泛型。由 (1)，$M=N^U$ 且 $M$ 有普遍弱准确定性。后者用 36 的策略压缩。$U$ 满足 ZFC 和真类多个 extendible。[25](25-closed-virtual-berkeley.md) 只需 $M$ 是这个截段，$Q_\beta$ 对无界多个 $\beta<\tau$ 是完全初段、齐次、可数闭，并满足相应的秩截段等式。这些 $\beta$ 可用 $E\cap(d_t,\tau)$ 提供。$Q_\beta$ 在 $M$ 中由 $\beta$ 定义，因为它由同一公式在 $W_\beta$ 中定义。无需额外取 $W_\tau\prec W$ 的 $\tau$。

暂不从此推出任意 ZFC 加大基数宇宙的第一份手稿模型 $N$ 都满足 (1) 中的确定性。
