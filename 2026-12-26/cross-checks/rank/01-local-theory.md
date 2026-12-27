# 正则点上的局部理论、弱正规性和首个分歧

> 研究草稿 · [本辑目录](../README.md) · [总览与适用范围](../../README.zh-CN.md)

在 ZF 中假设 $\lambda$ 是 rank Berkeley。下文仅给出必要条件。使用[旧稿 106](../../../2026-12-25/Rank-Berkeley-Mahlo.md)的结论作为输入。为便于独立复核，主引理只用一对已具有指定性质的集合映射，不用极小性。

## 文献界线

- [Goldberg §2.2](https://par.nsf.gov/servlets/purl/10472499#page=5) 的定义是任意 $\gamma<\lambda\le\eta$ 都有 $V_\eta$ 的初等自嵌入，临界点严格介于 $\gamma,\lambda$。其命题 2.1 在具有类替代的背景下从全宇宙非平凡初等自嵌入得到 rank Berkeley。
- [Schlutzenberg §2](https://arxiv.org/pdf/2002.01215#page=3) 在 ZFR 中让关于 $j$ 的公式进入 ZF 模式，要求 $j$ 是纯成员语言的非平凡 $\Sigma_1$ 初等嵌入，继而可证完全初等的模式。二阶语境下 Reinhardt 由这样的类见证。下文无须把任意外部映射的限制当作集合，也不要求 $j$ 保持自身。
- [McCallum 2601.10231](https://arxiv.org/abs/2601.10231) 已撤回。可数集合上 $\omega$-club 商由固定底序数的高嵌入逐点固定的方法见 [Li 引理 2.2](https://hexagonmath.org/pdf/2612.08428v1#page=2)，不作为新结果。

## 同时反射

任取极限 $\nu>\lambda$，令 $b=\nu+\omega$。旧稿 106 将共同限制取在 $V_b$，给出正则 $\kappa>b$ 和两个足够高的秩段自嵌入 $d,e$，满足

$$
 d(b)=e(b)=b,\quad d\restriction V_b=e\restriction V_b,\quad
 d\restriction\kappa=e\restriction\kappa,\quad d(\kappa)=\kappa<L=e(\kappa).
$$

可令二者固定 $\nu$，只需在旧稿有限参数步骤一并加入；也可从 $b$ 恢复 $\nu$。旧稿的高度余量 $\omega^2\cdot(\kappa+2)$ 足以形成下述真值关系及所有在 $\kappa$ 上的超滤。

对 $\xi>b$，取

$$
 M_\xi=(V_{\xi+\omega},\in,\xi),\qquad
 T_\xi=\operatorname{Th}(M_\xi;\,V_\nu)
$$

即用公式代码和来自 $V_\nu$ 的实际有限参数元组记下完整满足关系。其秩低于 $b$，虽计算时需用更高的秩。于是

$$
 T_L=e(T_\kappa)=d(T_\kappa)=T_\kappa.
$$

定义 $U=\{A\subseteq\kappa:\kappa\in e(A)\}$。它延伸 club 滤子，集中于正则点，且对每个在 $U$ 大集上回归的 $f:\kappa\to\kappa$，存在 $\alpha<\kappa$ 使 $\{\rho:f(\rho)<\alpha\}\in U$，因为 $e(f)(\kappa)<\kappa$ 且 $e[\kappa]$ 在 $\kappa$ 共尾。这是本文用的弱正规性，未声称 $U$ 为 $\kappa$ 完备。

**结论。** 集合 $\{\rho>b:\rho\text{ 正则且 }T_\rho=T_\kappa\}$ 属于 $U$。向上取像后，$\kappa$ 正是条件要求的点。整张真值表一次反射，不需要取大批 $U$ 成员的交。

可以把 $V_\nu$ 换成全体能由 $V_\nu$ 上良基外延关系及指定点编码的集合。用实际代码作常元名，解码由良基递归给出。为免小高度上的解码问题，先取 $\nu$ 以上足够大的 $\xi$，或只对在 $V_{\xi+\omega}$ 内有传递塌缩的代码记录答案。事实上每个合法代码的塌缩属于 $V_\kappa$。其关系和指定点落在 $V_b$，故 $d,e$ 对塌缩给出相同的像。若某个这样的塌缩有秩至少 $\kappa$，则其传递闭包中点的秩遍历所有小于 $\kappa$ 的序数，因而可在 $V_\nu$ 的一部分上拉回长 $\kappa$ 的预良序。这个预良序本身秩小于 $b$，其两个像应有相同长度，矛盾。这里若塌缩很高，直接在原宇宙拉回预良序即可，不需先让嵌入作用于塌缩。反射时在理论中加入“所有合法代码均有塌缩”的标志，或仅用预良序代码如下。

特别地设 $\Theta=\Theta(V_\nu)$ 是非空序数中最小的非部分满射像。则 $\Theta\le\kappa$，而 $\kappa$ 不为部分满射像只推出这个弱不等式。事实上 $d,e$ 对 $V_\nu$ 上预良序的全体以及它们按长度比较的关系给出相同像，该比较预良序的长为 $\Theta$。若 $\Theta=\kappa$，同样矛盾。因此 $\Theta<\kappa$。用各个预良序实际编码相应序数，得到一次反射所有 $<\Theta$ 的序数参数，可混用有限个 $V_\nu$ 参数。所有编码所需有限次秩增加都在 $b$ 以下。

## 更高的单独序数参数和对角障碍

对任一有限序数元组 $s\in\kappa^{<\omega}$，将 $s$ 作为额外常元录入相同格式的低秩真值表 $T_\kappa(s)$，表内只写常元号。由

$$
 T_L(e(s))=e(T_\kappa(s))=d(T_\kappa(s))=T_\kappa(e(s))
$$

可知 $U$ 几乎所有 $\rho$ 都高于 $s$ 的各坐标且 $T_\rho(s)=T_\kappa(s)$。这里的大集可能随 $s$ 改变。

设在 $U$ 大集上有 $s\in\rho^{<\omega}$ 使 $T_\rho(s)\ne T_\kappa(s)$。将有限元组按最大坐标、再按长度、再字典序良序化，空元组放最前，用位置编码。对任意无限初始序数 $\mu$，$\mu^{<\omega}$ 的这些位置恰好遍历 $\mu$，由有限笛卡尔积的良序基数运算可证。$\Theta$ 是无限初始序数。

在发生分歧的正则 $\rho>\Theta$ 上，令 $f(\rho)<\rho$ 是最小失败元组的**位置**，其余点填零。则 $f$ 在 $U$ 意义下不等于任何常数，因为每个位置对应唯一固定元组。弱正规性给出最小 $\beta<\kappa$ 使 $f<\beta$ 在 $U$ 大集上成立。则

$$
 \Theta\le\beta,\qquad \sup e[\beta]\le e(f)(\kappa)<e(\beta)=d(\beta).
$$

前者来自上面的同时反射，后者来自最小性。$\beta$ 为极限，否则 $f$ 几乎处处为前驱常数。把 $f$ 在小集上改零，$f_*U$ 在 $\beta$ 上不含任何有界集。另取

$$
 W=\{A\subseteq\beta:\sup e[\beta]\in e(A)\}.
$$

它延伸 $\beta$ 上 club，且由种子共尾性弱正规。两种超滤不必相等。如果 $\beta$ 奇异，则 $\operatorname{cf}(\beta)$ 也为 $e$ 的不连续点，由对共尾函数取像可得，不意味着它是理论的失败界。

更重要的是存在具体的低值函数表 $g:\beta\to V_b$ 满足 $d(g)\ne e(g)$。取按位置编号的理论表 $T_\kappa(s)$ 限制到 $\beta$。在位置 $e(f)(\kappa)$，两张像表分别是真实的 $T_\kappa$ 和 $T_L$ 对相应元组给出的值，故有分歧。对所有小于 $\sup e[\beta]$ 的位置则没有分歧，因为 $e(f)(\kappa)$ 就是两表首个失败位置。这里没有选择任何见证理论分歧的低参数。

因此，若能证明两图对所有长度 $<\kappa$ 的这类低值表相同，就得到对角反射。当前尚无这种证明。即使对角反射成立，也仍不能将任意高秩参数加入理论，更没有得到不一致性。
