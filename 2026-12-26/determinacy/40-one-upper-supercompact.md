# 在单个较高超紧截段取得完整的 canonical 模型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用 [39](39-single-limit.md) 的全高内模型 $W$ 和其中的假设。外层 $V$ 满足 ZFC，有普通 extendible $t$ 是普通 extendible 的极限。再假设有一个 $\theta>t$ 超紧且其下的超紧在 $\theta$ 中平稳。例如，一个高于 $t$ 的普通 extendible 足够，见 [38 第 3 节](38-supercompact-transfer.md) 的平稳性证明。

在这些条件下，有满足 ZFC 和真类多个超紧的模型 $U$ 使得

$$
                N^U=W_\theta,\qquad
                N^U\models\text{普遍弱准确定性}.                  \tag{1}
$$

这里 $U$ 取适当集合强迫扩张的秩 $\theta$。若需要一个原外层中的传递集模型，可先把有关集合结构取可数初等子结构再作传递坍缩和强迫。另有原高度的恒等式

$$
                              F_*(W_\theta)=W_\theta .              \tag{2}
$$

以下说明两种局部化，第一种辨认 $U$ 的 canonical 模型，第二种在 $W_\theta$ 内部再取一次运算。

## 1. 怎样把全高的生成结论截到 $\theta$

[39 式 (2)](39-single-limit.md) 写成 $W$ 的内部说法时，可把外部 club 谓词换成如下判据。对 $C_\eta=\mathcal P(\eta)^W$ 和 $D\in W$，$D\subseteq[C_\eta]^{\le\omega}$，问 I 是否有「值域在 $D$」的获胜弱准策略。这和外部含 club 一致，由普遍弱准确定性、对外部可数列闭以及外部选择公理。II 的获胜弱准策略恰好判定否定情况。因此原来每个构造片段都可在 $W$ 中用此判据重算。

这个表示的存在对给定 $x$ 可作 $\Sigma_2$ 断言。具体地，存在一个足够高的极限秩 $Z=V_\gamma^W$，有 $\alpha,\eta<\gamma$，在 $Z$ 中用其 $\mathcal P(\eta)$ 和上述判据作构造到 $\alpha$ 得到 $x$，并且每个实际查询的值域博弈在 $Z$ 中有一方的获胜弱准策略。要求 $Z$ 中含有关的全部样本、历史、满足关系表和所需计算。可要求使用的结构和材料连同它们的秩加 $\omega\cdot 2$ 都低于 $\gamma$，并要求 $\gamma$ 对加 $\omega\cdot 2$ 封闭。因而所有对局、答复列和所用的样本都已在此秩，对策略获胜的检验绝对。实际计算有集合多次查询，由替换给出一个秩界，使每次的至少一方有某个足够低的见证，无须同时挑选全部策略。断言 $Z=V_\gamma$ 可连同秩递归写成存在量词后接 $\Pi_1$，其余检验均可对给定集合结构作有界检验或随同加入满足关系表。因此这个断言是 $\Sigma_2$。

由 38 第 2 节，$\theta$ 在 $W$ 中超紧，尤其 $W_\theta\prec_{\Sigma_2}W$，见 [Aguilera–Bagaria–Lücke, Definition 6.4 后的说明](https://arxiv.org/pdf/2411.11568#page=35)。对每个 $x\in W_\theta$ 反射上面的断言。低处的实际策略也在 $W$ 中有效，故其判定与外部 club 滤子一致，得到

$$
          W_\theta=\bigcup_{\alpha,\eta<\theta}L_\alpha(C_\eta)[F_\eta^V].
                                                                    \tag{3}
$$

从右到左也可直接由全高表示并检查层的秩。

## 2. 先在截段内部取得不动点

记 $M=W_\theta$。由 36 第 6 节的压缩，$M$ 有普遍弱准确定性。这里可在 $t$ 与 $\theta$ 间取不可达门槛，由 39 得到相对于 $V$ 的完整覆盖和逼近。取平稳多个外层超紧 $\beta\in(t,\theta)$，同时满足 $W_\beta\prec W_\theta$。这用外层不可达高度上的通常 Skolem 闭包。每个这样的 $\beta$ 在 $W$ 中超紧，由 38。它在 $M$ 中仍超紧。对固定 $\delta<\theta$，存在秩嵌入版的 $\delta$ 处见证为 $\Sigma_2$，包含秩段的正确性和目标对相应函数闭的检验均可用 $\Pi_1$ 表达，故可用到 $W_\theta$ 的反射。也可把 38 的式 (3) 用于压缩高处已有的该见证到 $\theta$ 以下。

再与这些 $\beta$ 的极限点 club 相交，即有无界多个 $F_*$ 的选取点。对 $M$ 用 [11 第 2 至 4 节](11-fixed-point.md) 和 38 第 3 节的修订，$M$ 与 $F_*(M)$ 有相同序数集。每个局部的 canonical 模型由其序数集与外部的 club 判定生成，见 [37 第 2 节 (iii)](37-rank-pairs.md)。所以 $F_*(M)$ 是 (3) 右边，得 (2)。

## 3. 在 $\theta$ 处恢复选择

现在在 $W$ 中使用 $\theta$ 的超紧性，依 07 第 2 节的同一迭代取 $Q_\theta$。令 $G$ 为泛型，$U=(W[G])_\theta$。由 [Aguilera–Bagaria–Lücke, Theorem 6.6](https://arxiv.org/pdf/2411.11568#page=36)，$U$ 满足 ZFC 且保留下方每个 $W$-超紧，故有真类多个超紧。

对第 2 节所用 $\beta$ 中的无界多个选取点，$W_\beta\prec W_\theta$ 保证 $Q_\beta=Q_\theta\cap W_\beta$，并且有 07 的初段和秩截段等式。这里只用二者之间的正确度，无需 $\theta$ 对 $W$ 为 $\Sigma_3$ 正确。于是 $U_\beta=(W[G_\beta])_\beta$。在 $\beta$ 处的 07 结论可从 $M$ 内部计算，$M[G_\beta]$ 和 $W[G_\beta]$ 的秩 $\beta$ 相同。理由是 $Q_\beta\in M$，秩 $\beta$ 以下的名字可从偏序和低秩名字递归取到，计算全在 $\theta$ 以下。因而

$$
                     N^{U_\beta}=F_*(M)_\beta=M_\beta.
$$

在 $U$ 中，$\beta$ 超紧，且可取两边共同的更低超紧。用手稿的 $\Sigma_2$ 定义，得 $(N^U)_\beta=N^{U_\beta}$。让 $\beta$ 无界即得 (1)。

因此 [25](25-closed-virtual-berkeley.md) 及使用其中低秩初段、齐次性和 $M=N^U$ 的后续论证，可在这组模型中使用。这里 $U$ 的明确大基数结论是真类多个超紧。若要真类多个 extendible，须另行保证足够多的低 extendible 被保留。
