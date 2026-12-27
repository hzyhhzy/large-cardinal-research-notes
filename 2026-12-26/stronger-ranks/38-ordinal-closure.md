# 38　初等切点以下的序数长度闭包

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

仍在 $W'$ 中用 [35](35-condensation.md) 的 $E$，令 $H_b=E[b\times X]$，取 $d<b<K$ 正则，$H_b$ 是传递的 $(H,\in,E,\Pi,P,X,d)$ 初等子结构，序数高度为 $b$。[36](36-the-seed-cut.md) 的 $k,\ell$ 都有这一性质。

**定理。** 对每个 $\alpha<b$，

$$
                    ({}^\alpha H_b)^{W'}\subseteq H_b .
                      \tag{1}
$$

这里的结论使用 $W'$ 的全部序列。对更大的 $V_L$ 未作同一断言。

## 一　强编码在 $H$ 中的表述

[32 第二节](32-uniform-coding.md) 对 $0<\alpha<K$ 的结论是，有小的二元关系族 $\Gamma$，使每张满射 $\phi:X\to\alpha$ 和每个 $R\subseteq X^2$ 都有 $R'\in\Gamma$ 满足

$$
                     R'\subseteq R,\qquad
      \phi[\operatorname{dom}(R')]=\phi[\operatorname{dom}(R)].
                     \tag{2}
$$

所有这些关系、满射和一张见证 $\Gamma$ 小的编号均属于 $H$。因为 $X$ 及其有限次积是小的，单个 $R$ 的传递闭包也小，小关系族的传递闭包可按 [30](30-hereditary-small-model.md) 合并。故这项存在断言在 $H$ 中成立。

若 $0<\alpha<b$，由初等性可在 $H_b$ 里取一张在 $H$ 满足上述条件的 $\Gamma$。特别地对 (2) 检验的 $R$ 不必先在 $H_b$ 内。并且 $\Gamma$ 的每个成员都在 $H_b$ 内。

## 二　读回整张序列

设 $f:\alpha\to H_b$ 在 $W'$ 中，$\alpha<b$。$\alpha=0$ 显然，以下取 $\alpha>0$。对每项取它在 $E$ 中的最小序数下标。由 $b$ 的正则性，所有下标都小于某个 $\gamma<b$。因此值域包含在 $H_\gamma$ 内。该集合在 $H_b$ 内，由 $\gamma,E,X$ 唯一定义。

取 $H_b$ 中的满射

$$
                      \phi:X\to\alpha,\qquad \psi:X\to H_\gamma .
$$

它们在 $H$ 中存在，故可由初等性取到。考虑

$$
                R=\{(x,y)\in X^2:\psi(y)=f(\phi(x))\}.
$$

以第一节的 $\Gamma$ 取 $R'\subseteq R$ 满足 (2)。那么

$$
                  f=\{(\phi(x),\psi(y)):(x,y)\in R'\}.
$$

右边由 $H_b$ 的三个参数唯一确定，因而属于 $H_b$。这里没有沿 $\alpha$ 选择一列 $X$ 代表。

## 三　哪些谓词可在两图间互相辨认

在 [36](36-the-seed-cut.md) 的情形，若 $f:k\to H_k$ 在 $W'$ 中，则

$$
                    v(f)\restriction k=u(f).
                     \tag{3}
$$

由于 $f$ 及其取值的传递闭包小，$f\in H$。对每个 $\alpha<k$，由 (1) 有 $f\restriction\alpha\in H_k$。两图对每个这样的限制取相同的像，且 $u[k]=v[k]$ 共尾于 $k$。这就得到 (3)。

另有一个类似条件。若 $Y\subseteq H_k$ 在 $W'$ 中且对每个 $\beta<k$ 都有 $Y\cap H_\beta\in H_k$，则 $v(Y)\cap H_k=u(Y)$。证明同样用 $H_k=\bigcup_{\beta<k}H_{u(\beta)}$。此条件不能对所有 $Y\subseteq H_k$ 直接省去。例如 $X\in H_k$，$X$ 已由有界下标覆盖，而 $H$ 中并非每个 $X$ 的子集都在 $H_k$ 内，否则小集 $H_k$ 会包含全部 $\mathcal P(X)$，违背 Cantor 定理。
