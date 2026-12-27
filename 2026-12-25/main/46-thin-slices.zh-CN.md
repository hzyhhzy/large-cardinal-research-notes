# 46　正规测度被一个序数切成很薄的层

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

本篇把[第二临界点](45-second-critical.zh-CN.md)与同秩测度的比较合并。思想上可对照 Goldberg 关于 Ketonen 秩和小反链的论证，见 [Measurable cardinals and choiceless axioms，Lemma 4.6 与 Theorem 4.7](https://arxiv.org/pdf/2106.05916#page=18)。以下在本题条件下直接以两个具体的序型证明，不需要一般的超滤比较定理。

设 $Y^\circ(h)$ 成立，不要求额外的任意输入读出。以下用到的后果只有三条。

1. 在任意高的 $V_\gamma$ 上，给定任何有限多个常元，都存在固定它们及 $h$ 的初等自图，其临界点小于 $h$。这是[第 34 篇](34-self-measure.zh-CN.md)的高处回应。
2. 有一张临界点为 $h$ 的向外图把 $h$ 送到更高的封闭高度，且留出有限层秩。故 $h$ 上全部正规测度组成的集合 $\mathcal M$ 可良序，各 $Q_D={}^h h/D$ 均良序。具体可取 $b_D=\min\bigcap_{A\in D}e(A)$，以 $b_D$ 区分测度，按 $[f]\mapsto e(f)(b_D)$ 嵌入序数，见[小源取交](../obstructions/02-small-source.zh-CN.md)。只需要这一份外图。
3. 每个 $Z\subseteq X=V_{h+1}$ 都在某个正规测度 $D$ 的 $\Gamma_D$ 中。这里 $\Gamma_D$ 取[第 45 篇](45-second-critical.zh-CN.md)第二节右侧的直接求和定义，即使 $D$ 没有相应外图也可使用。这是[第 34 篇的局部捕获](34-self-measure.zh-CN.md)。

## 一　两个位置

令 $\tau(\alpha)=\Theta(V_{\alpha+1})$，$\alpha<h$。由封闭性和对部分预良序取长度，$\tau(\alpha)<h$。对每个 $D\in\mathcal M$，令

$$
o(D)=\operatorname{otp}(Q_D),\qquad
\pi(D)=\operatorname{otp}\{[f]_D:[f]_D<[\tau]_D\}.
$$

于是 $\pi(D)<o(D)<\Theta(\mathcal P(h))\le\Lambda=\Theta(X)$。若 $D=U_e$ 满足第 45 篇的假设，则这里的 $\pi(D)$ 正是那里逆塌缩图的临界点。因为在 $\alpha<h$ 处的 $\Theta(V_{\alpha+1})$ 在 $V_h$ 计算正确，而 $e(\tau)(h)=\Lambda$。

**移动引理。** 对任意足够高的 $V_\gamma$ 的初等自图 $j$，若 $j(h)=h$ 且 $j(D)\ne D$，则

$$
\boxed{o(D)<\pi(j(D)).}
$$

若 $j$ 在 $j(D)$ 几乎处处固定点，则每个 $A\subseteq h$ 与 $j(A)$ 在 $j(D)$ 下等值，推出 $D=j(D)$。故 $j(D)$ 几乎处处 $j(\alpha)>\alpha$。在这样的非零极限位置定义

$$
p_\alpha=\{A\subseteq\alpha:\alpha\in j(A)\}.
$$

它是超滤，函数商 $Q_{p_\alpha}={}^\alpha\alpha/p_\alpha$ 由 $[g]\mapsto j(g)(\alpha)$ 良序化。其序型 $b(\alpha)$ 严格小于 $\tau(\alpha)$，因为函数图属于 $V_{\alpha+1}$。无效位置填零，非零极限位置为闭无界集。

在 $f[\alpha]\subseteq\alpha$ 的有效点，令 $g_f(\alpha)$ 为 $[f\restriction\alpha]_{p_\alpha}$ 在当地商中的位置。其余点填零。对 $f,f':h\to h$，在二者共同闭包点中的有效点上，

$$
g_f(\alpha)<g_{f'}(\alpha)
\iff
\alpha\in j(\{\beta<h:f(\beta)<f'(\beta)\}),
$$

相等同理。故 $[f]_D\mapsto[g_f]_{j(D)}$ 是到 $[b]_{j(D)}$ 严格前段的保序单射。而 $[b]_{j(D)}<[\tau]_{j(D)}$，证毕。

## 二　每一层的大小小于 $h$

固定 $\beta<\Lambda$，记 $\mathcal M_\beta=\{D\in\mathcal M:\pi(D)=\beta\}$。取一张该层的良序，点名它、$h,\beta$，在充分高的秩段中取一张上述自图 $j$。移动引理表明它逐点固定此层。若这张良序的序型大于 $\operatorname{crit}(j)$，那么下标为 $\operatorname{crit}(j)$ 的那一个测度被固定，它的下标却被移动，矛盾。因此这张良序的序型不超过 $\operatorname{crit}(j)<h$。对任一给定的层均如此，无需选择同一张 $j$。

## 三　精确切口

取任一外图导出的 $U$，只要求它满足第 45 篇第一节的条件。则

$$
\boxed{
\mathcal M\cap M_U=\{D\in\mathcal M:\pi(D)<\pi(U)\}
=\{D\in\mathcal M:o(D)<\pi(U)\}.
}
$$

理由如下。若 $D\in\mathcal M\cap M_U$，则 $i(D)=D$，因为 $D\subseteq X$。在 $M_U$ 中对正规性、$Q_D$ 的计算及其序型都是正确的。可由 $i$ 的初等性先得内部正规性与良序性，再用所有 $h\to h$ 的函数均已在 $M_U$ 中得实际序型。故 $o(D)<\Theta(X)^{M_U}=\pi(U)$。

反过来若 $\beta=\pi(D)<\pi(U)$，则 $i$ 固定 $\beta$，在 $M_U$ 中定义相应的层。其像就是 $\mathcal M_\beta$。由第二节和初等性，原层在 $M_U$ 中也能用小于 $h$ 的序数枚举。该序数被逐点固定，故 $\mathcal M_\beta$ 的每一项都在 $i$ 的值域内。这个值域中 $X$ 的子集均由逆塌缩逐点不变地给出，故 $D\in M_U$。

更一般地，有

$$
\boxed{\Gamma_U=\bigcup_{\pi(D)<\pi(U)}\Gamma_D.}
$$

$V_H$ 对局部捕获正确，故 $M_U$ 也满足局部捕获。其内部所有地方表都是实际的表，反过来所有外部地方表也在其中，因为可以用 $V_h$ 的子集统一编码。$X$ 完全相同，故用同一测度和同一表求和得到的子集完全相同。代入上式所述的正规测度范围即可。

于是对两个满足第 45 篇条件的 $U,U'$，若 $\pi(U)<\pi(U')$，则

$$
o(U)<\pi(U'),\qquad U\in\Gamma_{U'},\qquad
\Gamma_U\subsetneq\Gamma_{U'} .
$$

严格包含用 $U\notin\Gamma_U$。若 $\pi(U)=\pi(U')$，则 $\Gamma_U=\Gamma_{U'}$。这没有证明整个 $M_U$ 与 $M_{U'}$ 相同。

## 四　所有层合在一起有多长

先固定一张 $\mathcal M$ 的良序。按所在层号、再按该良序在本层的下标，得到 $\mathcal M$ 到 $\Lambda\times h$ 的单射。若 $|\mathcal M|<\Lambda$，按 $\Theta(X)$ 定义，存在 $X$ 到 $\mathcal M$ 的部分满射。局部捕获再把一个地方表作为第二输入，就得到 $X\times X$ 到 $\mathcal P(X)$ 的部分满射，违背 Cantor 定理。因此

$$
|\mathcal M|=\Lambda=\Theta(\mathcal P(h)).
$$

后一等号因为 $\pi(D)<\Theta(\mathcal P(h))$，再次用层宽上界即可。特别地 $o(D)$ 的上确界为 $\Lambda$。

对每个 $\xi<\Lambda$ 取固定良序中第一个 $o(D)>\xi$ 的测度。读取函数 $h\to h$ 在此商中的位置，舍去不小于 $\xi$ 的值，给出一列统一的部分满射 $s_\xi:\mathcal P(h)\rightharpoonup\xi$。故任意 $X\to\Lambda$ 的函数 $b$ 都有界。否则用 $(x,y)\mapsto s_{b(x)}(y)$ 即违反 $\Theta(X)$ 的定义。由此也得到 $\Lambda$ 正则。

这些结论并没有把 $Y^\circ$ 所有输入的见证同时选出。良序在此处只选择正规测度，不能选择实现它的图。
