# 166　第二次检验把应用根放回真实的两式族

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [165](165-iterating-the-measure-test-inside-one-family.md)。以下给出 $R_2$ 和 $R_1$ 之间的一项传递模型下界。其高低各项都来自同一个族及由族成员导出的测度。

## 一　中间原则

在封闭 $d$ 上给一张非主正规 $d$ 完备测度 $D$。对每个 $X\subseteq V_d$，有满足 07 两式、共同临界点 $\lambda$ 的无界族 $L$，保持 $X$ 作谓词。记 $C=U_L$。要求对 $D$ 几乎所有 $t<d$，有 $h\in L$ 跳到 $t$，并有下述一张 $\mathcal U$。

* 它是 [162](162-one-full-height-measure-yields-a-common-map-and-its-square-roots.md) 的全域非主超滤，样本 $M\subseteq V_d$，逆坍缩 $q_M:V_d\prec V_d$。按几乎处处取值得到的图就是 $h$。
* 对 $\mathcal U$ 几乎所有 $M$，存在一族 $L'$ 在 $V_d$ 上满足两式，保持同一 $X$，首跳无界，并且

$$
          q_M\in L',\qquad
          S_{L'}\cap\lambda\in C.                                    \tag{1}
$$

称这项规则为 $\mathsf{Root}(d,D)$。未要求任何 $L'$ 等于 $L$，也没有在每个 $t$ 选出一张 $h$ 组成序列。

## 二　根族的临界点和外部支撑自动对上

由 162，令 $a=\operatorname{crit}(q_M), B=U_{q_M}$，则几乎处处

$$
             q_M\cdot q_M=h,\qquad
             q_M(a)=\lambda,\qquad q_M(B)=C .
$$

故 $L'$ 的共同临界点是 $a$，共同测度为 $B$，(1) 正是 $q_M$ 在 $L'$ 内见证的一次回返。把 $L'$ 中早于 $q_M$ 的成员限制到 $V_\lambda$，得到一族 $G$ 支撑在 $C$ 上。每个 $Y\in M\cap V_{\lambda+1}$ 形如 $q_M(Z)$，$Z\subseteq V_a$。由第一式 $G$ 保持所有这样的 $Y$ 作谓词。故 [163](163-a-single-law-supporting-both-ambient-rows-and-their-roots.md) 的

$$
                      \mathsf{LawRow}(\lambda,d)
$$

成立，而且几乎每张应用根都确实属于一族在同一环境上继续无界的图。

对每个 $X$ 从上述大集取一次 $M,L'$ 即得 $R_1(d)$。另可在 $L'$ 中取任一比 $q_M$ 晚的跳点 $\Gamma$。由 163 第四节还得到

$$
          V_d\models\mathsf{LawRow}(a,\Gamma).
$$

用 $X$ 标记任意低序数并使所有成员保持该标记，可得这些 $a$ 无界。这里 $V_d$ 内的见证来自 $q_M$ 本身的截段，未把全高的 $q_M$ 当成 $V_d$ 内的集合。

## 三　第二次检验给上述整套规则

在 $R_2(\Theta)$ 的一次响应中用 [165 第二节](165-iterating-the-measure-test-inside-one-family.md) 的 $\alpha=1$。于是对每个 $X\subseteq V_d$，有一族 $L$ 保持 $X$，$S_L^1\in D$，且整族能在某个封闭 $\Delta>d+\omega$ 上延长为固定 $d$ 和 $X$ 的族。

给定任意 $t\in S_L^1$，取 $h\in L$ 使

$$
                   h(\lambda)=t,\qquad S_L\cap t\in h(C).
$$

从上述延长族取一张延长 $h$ 的图，限制到 $V_{d+\omega}$ 记为 $\widetilde h$。它固定 $d,X$。取

$$
             \mathcal U=\{Y\subseteq\mathcal P(V_d):
                            h[V_d]\in\widetilde h(Y)\}.
$$

由 163 第四节这是第一项要求的测度。对第二项在种子处直接检验。在 $M_*=h[V_d]$ 上逆坍缩就是 $h$，所需的族取原来的 $L$，首跳条件恰为 $S_L\cap t\in h(C)$，谓词是 $\widetilde h(X)=X$。所以 (1) 成立。这里保留了 $\omega$ 层，整个族和参数的真值计算都在所用的秩段内。此来源还给 [164](164-second-power-extensions-and-the-exact-threshold-for-choice.md) 的高一层选择。

因此有

$$
 \begin{aligned}
 R_2(\Theta)&\Longrightarrow V_\Theta\models
        \text{“无界多个 }d\text{ 上有 }\mathsf{Root}(d,D)
                    \text{ 及 10 的同一张外图支撑”},\\
 \mathsf{Root}(d,D)&\Longrightarrow R_1(d)
        \Longrightarrow V_d\models
             \text{“无界多个高度有 10”}.
 \end{aligned}
$$

第一行的一张外图指每个给定 $d$ 的那一张。它先给出 $D$，可用于所有 $X$。此为候选之间的下界。没有从 $R_1$ 反推更强的准则，也未证明上端相容。
