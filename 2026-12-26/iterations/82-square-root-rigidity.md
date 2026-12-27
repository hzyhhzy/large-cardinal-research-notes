# 同一平方的 I1 低图由有界种子底集单向确定

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [81](81-root-domination.md) 并解决其末尾提到的严格包含问题。假定 $Y=V_\mu$ 满足 ZFC，$X=V_{\mu+1}$，取 [57](57-i1-bounded-ultrapower.md) 的环境，尤其 $L(X)$ 有 DC 及 $\mu$ 选择。可用一般 I1 的原始底集，也可用 I0 的首次极限底集。下文所说的根均为临界列共尾于 $\mu$、其正延拓在 $X$ 上初等的低图，不要求有高层真提升。

**定理。** 设 $a,b$ 是根，$a\cdot a=b\cdot b=k$。则

$$
                   B(a)\subseteq B(b)\quad\Longrightarrow\quad a=b ,
                                  \qquad B(t)=[t^+[X]]_Y .
                                                                    \tag{1}
$$

对一般 I1，此处的 $k$ 也只是一张低图。

## 1. 序数逐点稳定给出有界秩段上的同时稳定

设 $a_n$ 是同一 $k$ 的根列，在每个 $\alpha<\mu$ 上 $a_n(\alpha)$ 逐点最终稳定。假定它们有共同的正临界点下界 $\delta$，其中 $\delta$ 可取为某张根的临界点，例如点态不增时取首张的临界点。则

$$
                 (\forall z\in Y)\quad a_n(z)\ \text{最终稳定}.
                                                                    \tag{2}
$$

这是 [26 §1](26-common-application.md) 共同应用引理的序列版本。为明确何处需要统一性，重述论证。

令 $\lambda=\operatorname{crit} k$，故 $a_n(\operatorname{crit}a_n)=\lambda$。在 $Y$ 内取一个可扩展基数 $\eta<\delta$，如 26 §1。用该节所引 [Goldberg，作者版 §4.1，命题 4.11 及定理 4.15](https://math.berkeley.edu/~goldberg/Papers/UniquenessOfElementaryEmbeddings.pdf#page=13)，有
$\mathrm{HCD}(\eta)=\mathrm{HCD}(\lambda)$，且 $Y$ 是 $\mathrm{HCD}(\eta)$ 的一个临界点下界以下的小强迫扩张。所有 HCD 和强迫表示均在 $Y$ 中解释。可把强迫和泛型都取在 $V_\delta$ 中。

每个 $Y$ 中序数 $\rho$ 上的 $\lambda$ 完备超滤子 $D$ 都能由某个 $k^{\circ m}$ 和序数种子 $\xi$ 导出，取 $k^{\circ m}(\lambda)>|\mathcal P(\rho)|$，按 26 式 (1) 作交即可。因

$$
                        a_n\cdot k=k\cdot k
$$

对全部 $n$ 成立，$a_n(D)$ 仅由 $a_n(\rho)$、$a_n(\xi)$ 及共同的 $(k\cdot k)^{\circ m}$ 在相应幂集上的限制确定，故最终稳定。每个固定的 $\mathrm{CD}(\lambda)$ 成员只用有限多个这样的参数及序数定义，所以在 $a_n$ 下也最终稳定。对任意 $z\in Y$ 取一个在 $\mathrm{HCD}(\eta)$ 中的旧名。该名的像最终稳定，强迫和泛型逐个不动，得 (2)。

若对某个固定 $\rho<\mu$ 有一个序列 $\langle\beta_n:n<\omega\rangle\in Y$，各 $\beta_n<\rho$，则把 (2) 用于这一整列，得

$$
          (\forall^\infty n)(\forall i<\omega)\quad
                         a_n(\beta_i)=a_{n+1}(\beta_i).
                                                                    \tag{3}
$$

因此不能在每一步都在这个有界段内留下不同的序数值。此处选择的序列须在 $Y$ 中，下面在 $L(X)$ 里选择，所以它确实在 $Y$。

## 2. 把同一段内的严格差异不断送到下一对

若 (1) 失败，由 81 和 26，有 $\alpha<\mu$ 满足 $a(\alpha)>b(\alpha)$。取 $\lambda_j>\alpha$，其中

$$
             \lambda_0=\lambda,\qquad \lambda_{j+1}=k(\lambda_j).
$$

每张根 $u$ 都把 $\lambda_j$ 送到 $\lambda_{j+1}$。因为 $u(\operatorname{crit}u)=\lambda$，且 $u\circ u=k\circ u$。以下只用这一个固定的 $j$。

仍令 $w=a\cdot b$。如 81 §1–2，$k,w\in B(b)$，在 $L(B(b))$ 中都是平方同为 $b_b(k)=k\cdot k$ 的根，此处 $\mu$ 不变。有界种子底集在该处仍满足 $B(k)\subseteq B(w)$，此式按目标模型解释。关键为

$$
                 k(a(\alpha))>w(a(\alpha)),\qquad
                     a(\alpha)<a(\lambda_j)=b_b(\lambda_j).
$$

第一个式子由 $a(a(\alpha))>a(b(\alpha))$，第二个式子把严格差异保持在同一个参数段的像中。于是沿 $b_b:L(X)\to L(B(b))$ 反映，因 $b_b(b)=k$，在 $L(X)$ 中有一个 $k$ 的根 $c$，满足

$$
                 B(b)\subseteq B(c),\qquad
                (\exists\beta<\lambda_j)\ b(\beta)>c(\beta).
                                                                    \tag{4}
$$

这是关于原根 $b$ 的存在断言。它不要求 $w$ 本身在 $b_b$ 的逐点值域内。

## 3. 完成证明

从 $(a,b)$ 开始，用 (4) 和 $L(X)$ 的 DC 取根列 $a_n$，以及 $\beta_n<\lambda_j$，使

$$
              B(a_n)\subseteq B(a_{n+1}),\qquad
                     a_n(\beta_n)>a_{n+1}(\beta_n).
$$

按 81，对每个 $\xi<\mu$，$a_n(\xi)$ 单调不增，故最终稳定。并且 $\operatorname{crit}a_n\ge\operatorname{crit}a_0$。于是 §1 适用。由于 $\lambda_j<\mu$，所取的见证列在 $Y$ 中。令 (3) 中 $i=n$ 即得矛盾，证明 (1)。

此证明依赖于两次不同的下降。先在所有违例的输入中取最小值，得到 81 的单向比较。再在一个固定有界段内反复产生新的严格差异，用同时稳定性排除。后一部分没有把 $b\cdot a$ 误当成 $B(a)$ 的成员，也没有在 $X$ 中定义其自身的一般真值。

## 4. 回到首次极限

按 [79](79-hull-support.md) 定义有限支撑 $F(y)$，$y$ 为任一低图根，$k=J_\omega|Y$。则

$$
                F(y)=\{i\}\quad\Longleftrightarrow\quad y=x_i .
$$

向右由 $B_i\subseteq B(y)$ 及本定理，向左由 79 §4。因此可从单个 $R_{\{i\}}$ 及共用的 $X_*,k$ 低参数恢复 $x_i$。对 $N$ 中任一真根，若高层最小支撑有两项以上，则低图的 $F(y)$ 也至少有两项，否则低图就等于某个 $x_i$，由真提升唯一性，高层支撑只能有一项。

对一般无限 $A$，该结论的前提要求已知哪一个 $B(y)$ 包含单独的 $R_{\{i\}}$。本定理没有从 $R_A$ 选出这些单项底集。
