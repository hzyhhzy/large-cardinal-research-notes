# 单个普通 extendible 极限处的普遍弱准确定性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [36](36-cross-height.md)、[37](37-rank-pairs.md)、[38 第 2、3 节](38-supercompact-transfer.md) 的条件和证明。这里**不使用** 38 第 1 节关于超紧处的序数集逼近。运算改用 38 的 $F_*$，低截段界的要求为超紧且 $\Sigma_3$ 正确，选取点是又为低截段界的极限的截段界。完整覆盖和逼近仍只在通常的 extendible 处从一步结论取得。

## 1. 外层只要求一个 extendible 是 extendible 的极限

在 ZFC 中假设 $t$ 为普通 extendible，且其下无界多个普通 extendible。以下是结论。

1. 有任意高的不可达 $\rho$ 及其同高度传递模型 $W^\rho$ 满足

$$
       \mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}
           +\text{有真类多个 extendible}+\text{普遍弱准确定性}.
                                                               \tag{1}
$$

   这些模型相互是秩截段，且对外部可数列闭。
2. 它们的并是一个以集合参数定义的内模型 $W$，有 ZF、DC、$\mathrm{AD}_{\mathbb R}$ 和普遍弱准确定性。对每个外层不可达 $e>t$ 有完整覆盖和逼近。还有

$$
         W=\bigcup_{\eta\in\mathrm{Ord}}
                 L(\mathcal P(\eta)^W)[F_\eta^V],                   \tag{2}
$$

   其中 $F_\eta^V$ 是相应底集的外部 club 滤子谓词。高于 $t$ 的外层超紧与 extendible 向 $W$ 传递。这里没有另假设它们无界。
3. 以 $V_t$ 为外层的同高度下降列有平稳多个指标给出 (1)。

式 (2) 是**全高并模型**的结论。本节假设下，尚未在每个 $\rho$ 证明 $W^\rho=F_*(W^\rho)$。

## 2. 选择一批可以比较的高度

在 $V_t$ 中，普通 extendible 无界。足以用 $V_t\prec_{\Sigma_2}V$ 和对固定目标秩存在 extendibility 见证的 $\Sigma_2$ 写法。按照 36 第 4 节作下降列 $\langle M_s^t:s<t\rangle$。这个构造只用 38 第 3 节修订过的选取点，故一般地在任何不可达 $\rho$ 使得 $V_\rho$ 有无界多个普通 extendible 时，都能作出 $\langle M_s^\rho:s<\rho\rangle$。记 $d_s^\rho$ 为 $V_\rho$ 中第 $s+1$ 个普通 extendible，从下标 $0$ 起计。各层相对于 $V_\rho$ 在 $d_s^\rho$ 处有完整覆盖和逼近。记

$$
    p_s^\rho=\bigl(d_s^\rho,M_s^\rho\cap H((d_s^\rho)^+)\bigr),
                    \qquad p=\langle p_s^t:s<t\rangle .
$$

$H$ 在外层计算，$p$ 是一个集合参数，单个 $p_s^t$ 的秩小于 $t$。

令 $\mathcal H$ 为所有满足下列条件的不可达 $\rho>t$。

* $V_\rho$ 中普通 extendible 无界。
* 对每个 $s<t$，$p_s^\rho=p_s^t$。

这个类无界。任取高目标，使用 $t$ 的 extendibility，取初等嵌入，临界点为 $t$，其像超过所给目标。限制到 $V_{t+\omega}$，得到 $V_{\rho+\omega}$ 为目标，$\rho$ 即 $t$ 的像。下降列在原高度加 $\omega$ 的秩内可作集合结构的递归，或者直接把现成的列及其性质送过去。每个较早的参数都被逐点固定，故 $\rho\in\mathcal H$。

同样，若 $\rho\in\mathcal H$ 且

$$
                  k:V_{\rho+\omega}\longrightarrow V_{\sigma+\omega},
         \qquad \operatorname{crit}(k)=t,\qquad k(\rho)=\sigma,
                                                                    \tag{3}
$$

则 $\sigma\in\mathcal H$。只需分别固定所有 $s<t$ 和 $p_s^\rho$，不要求整个参数列 $p$ 被固定。

对每个 $\rho\in\mathcal H$，$t$ 是 $V_\rho$ 中普通 extendible 的极限点，且在外层能取得 (3)。由 36 第 5、6 节，$W^\rho=M_t^\rho$ 满足 (1)。其中在 36 的高处模型使用 $F_*$，含真类多个超紧的恢复选择扩张已经够用。相同序数集的结论也继续成立。确实 [11](11-fixed-point.md) 第 2 至 4 节的低 $\beta$ 只用超紧和迭代初段等式，第 1 节式 (1) 适用于这个修订的运算。于是

$$
                  D^\rho=F_*(W^\rho),\qquad
                  \mathcal P(\eta)^{D^\rho}=\mathcal P(\eta)^{W^\rho}
                              \quad(\eta<\rho).                    \tag{4}
$$

## 3. 同一内模型的不同截段

若 $\rho<\sigma$ 均在 $\mathcal H$，则对 $s<t$，由参数相同和 36 的同高唯一性，

$$
                   M_s^\rho=(M_s^\sigma)_\rho.
$$

取交得 $W^\rho=(W^\sigma)_\rho$。故由 $p$ 定义的并 $W$ 有 $W_\rho=W^\rho$，并且对外部可数列闭。

为核实 $W$ 的 ZF，可对这个可定义类在外层使用反射，再在充分高的 $W^\rho$ 中对反射出的集合结构用分离和替换。亦可固定待用公式，在每个低秩上用外层替换界住所需见证的秩，再取闭包点。幂集由截段得到。低处游戏的策略在并模型中继续有效，因记忆及对局的有关可数列均包含在足够低的秩。故 $W$ 有上述确定性。

对外层不可达 $e>t$，在每个 $\rho>e$ 的截段里，先把各层 $s<t$ 的门槛从 $d_s^\rho<t$ 提到 $t$，再用 36 第 2 节 (c) 在 $e$ 得到 $W^\rho$ 相对于 $V_\rho$ 的覆盖和逼近。给全高处的测试数据，选包含它们的 $\rho$，按 36 第 3 节的剪切方法即可传到并模型。这样每个外层不可达 $e>t$ 都可用。

若要对某个超紧或 extendible $\delta>t$ 作传递，先选外层不可达 $t<e<\delta$，再用 38 第 2 节或 36 第 3 节的证明。两处用到任意高的外层不可达，此处由 $\mathcal H$ 保证。

## 4. 从下一级的测度码取回任意一个低子集

由 [37 第 2 节 (iii)](37-rank-pairs.md)，

$$
                   D^\rho=
           \bigcup_{\alpha,\eta<\rho}
                   L_\alpha(\mathcal P(\eta)^{W})[F_\eta^V].        \tag{5}
$$

确切地说，逐个选取点应用该节，用 (4) 确定基底，club 谓词由值域游戏决定。由于样本空间和所有 club 运算在任一含有足够高秩的不可达高度中相同，构造片段一致。故 $D^\rho$ 彼此按包含递增，其并 $D$ 正是 (2) 右边，并且 $D\subseteq W$。

固定 $\eta$ 及 $A\subseteq C_\eta=\mathcal P(\eta)^W$，$A\in W$。取足够高的 $\rho\in\mathcal H$ 和 (3) 中的 $k$，使 $k(t)>\rho$。由 36 式 (6)、(7) 的证明，

$$
             k\upharpoonright C_\eta\in W^\sigma,\qquad
               k(A)\in M_{k(t)}^\sigma\subseteq D^\sigma .
$$

第一式用 $s<t$ 各层的完整逼近和低参数固定，第二式只用整列的像与下降性。按 (4)，$W^\sigma$ 和 $D^\sigma$ 有相同序数集。故按 37 第 2 节 (ii) 的布尔同态论证，

$$
             k\upharpoonright C_\eta\in D^\sigma.
$$

这里若所用同态秩很高，仍可先在 $W^\sigma$ 中取足够高的选取点，再用手稿 Propositions 3.1、3.2 和序数码。取 $k(A)$ 的逆像即得 $A\in D^\sigma\subseteq D$。

最后假设有 $x\in W\setminus D$，取其秩最小，故 $x\subseteq D\cap V_\gamma$ 对某个 $\gamma$ 成立。由 $D^\rho$ 递增和外层替换，可以一次取 $\rho$ 足够高使

$$
                       D\cap V_\gamma=(D^\rho)_\gamma .
$$

在 $D^\rho$ 中用局部的手稿 Proposition 2.4 取从某个 $C_\eta$ 到该秩截段的满射。$x$ 沿此映射的逆像在 $W$ 中，故由上段在 $D$ 中。在一个同时包含此逆像和满射的后续 $D^\sigma$ 里取像即得矛盾。这就证得 (2)。

## 5. 在 $t$ 以下反射指标

在外层令 $S\subseteq t$ 为所有满足下述条件的 $s<t$ 的集合，即 $s$ 为不可达且为 $V_t$ 中普通 extendible 的极限点，并且 $M_s^t$ 满足 (1)。对任意 $C\subseteq t$ 为 club，取第 2 节中临界点为 $t$ 的 $V_{t+\omega}\to V_{\rho+\omega}$。所得 $\rho$ 在 $\mathcal H$ 中，因此 $t$ 落在 $S$ 的像里，又在 $C$ 的像里。反射可得 $S\cap C\ne\varnothing$。

所以在高度 $t$ 的原下降列中也有平稳多个层满足 (1)。这里不能把它们的指标加说成 extendible，尤其当外层 $t$ 是第一个 extendible 的 extendible 极限时，并没有为每个这种较低指标提供跨高度的嵌入。

本稿的内模型 $W$ 在全高上由自己的序数集和外部 club 谓词生成。若另有足够的选取点使 38 的 $F_*(W)$ 可用，则值域确定性、序数集一致和 37 的 club 比较还给出 $F_*(W)=W$。在当前单个极限的假设下，只使用 (2)。
