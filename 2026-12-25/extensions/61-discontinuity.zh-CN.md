# 61　在高处跳过整个源高度，在低处保留任意谓词

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这是[可数检测](../main/63-countable-test.zh-CN.md)之后的一条新候选。工作在 ZF，全部初等性是集合结构的普通初等性。下文是条件定理，尚无相对一致性证明。

称 $\lambda$ 为封闭高度，若它是不可数正则基数，而且对每个 $\gamma<\lambda$，从 $V_\gamma$ 的子集到 $\lambda$ 的函数都有界。这保证 $V_\lambda\models\mathrm{ZF}$。为验证替换，对定义域上每个元素取唯一输出的秩，再应用有界性即可。

## 61.1　条件 $J(\delta,\lambda)$

取正则不可数 $\delta$ 和封闭高度 $\lambda>\delta$。对任意极限序数 $\eta>\lambda+\omega$，任意谓词 $P\subseteq V_\lambda$ 和任意闭无界 $C\subseteq\delta$，存在极限序数 $\theta$ 和初等嵌入

$$
j:V_\eta\longrightarrow V_\theta
$$

满足

$$
\operatorname{crit}(j)\in C,\qquad j(\delta)=\delta,\qquad
j[\lambda]\subseteq\lambda,\qquad j(\lambda)>\eta,\qquad
j(P)\cap V_\lambda=P.
$$

这里 $j[\lambda]=\{j(\xi):\xi<\lambda\}$。图在 $\lambda$ 以下不越界，却将 $\lambda$ 本身移过整个定义域的高度。允许每个输入单独有一张图。没有对图作统一选择，没有要求第二张图吸收它的像。

用自然数标签和有序对把有限多个谓词装入一个 $P$。由于 $\lambda$ 是极限，取迹时能分别还原。特别地，装入 $\{x\}$ 可令 $j(x)=x$，其中 $x\in V_\lambda$。所以 $J$ 推出通常的 almost extendibility，还附带低临界点限制、下方封闭和谓词取迹。这里的术语见 [Goldberg, *Measurable cardinals and choiceless axioms*, §2，Corollary 2.5 前及 Lemma 2.6](https://arxiv.org/pdf/2106.05916#page=6)。后面的证明独立给出，不借用该文的转化定理。

## 61.2　较弱的下压条件 $H(\delta,\lambda)$

保留对 $\delta,\lambda$ 的要求。任给

* 极限 $\chi>\lambda+\omega$，一个高参数 $X\in V_\chi$，
* $x\in V_\lambda$、$P\subseteq V_\lambda$ 和闭无界 $C\subseteq\delta$，

有平稳多个封闭高度 $\mu\in(\delta,\lambda)$，使 $x\in V_\mu$，并存在极限 $b$ 满足 $\mu+\omega<b<\lambda$、$X'\in V_b$ 和初等嵌入

$$
i:V_b\to V_\chi
$$

满足

$$
\begin{gathered}
i(\delta)=\delta,\quad \operatorname{crit}(i)\in C,\quad
i[\mu]\subseteq\mu,\quad i(\mu)=\lambda,\\
i(x)=x,\quad i(X')=X,\quad i(P\cap V_\mu)=P.
\end{gathered}
$$

另外要求两个带常元的结构

$$
(V_b,\in,\delta,\mu,X',P\cap V_\mu),\qquad
(V_\chi,\in,\delta,\lambda,X,P)
$$

对每个公式以及 $V_\mu$ 中的任意有限参数元组，用**相同的参数**代入时真值一致。初等性本身只比较 $a$ 与 $i(a)$，这里还比较 $a$ 与 $a$。

## 61.3　$J$ 推出 $H$

给定上述输入和另一个闭无界 $E\subseteq\lambda$。令 $T\subseteq V_\lambda$ 编码第二个结构里一切带 $V_\lambda$ 参数的真公式。取极限 $\eta>\chi+\omega\cdot2$，向 $J$ 同时提供 $P,T,\{x\},\{C\}$，临界点条件仍用 $C$。所有取迹等式同时成立。

由于 $j[\lambda]\subseteq\lambda$ 且 $j$ 对序数保序不降，$j[E]$ 在 $\lambda$ 共尾。因 $\lambda<j(\lambda)$，由闭性有 $\lambda\in j(E)$。在 $V_\theta$ 内，对搬运后的挑战取

$$
\mu^*=\lambda,\qquad b^*=\chi,\qquad X^{\prime *}=X,\qquad i^*=j\restriction V_\chi .
$$

图的秩至多比 $j(\chi)$ 多有限步，故确实在 $V_\theta$ 中。此时 $i^*(j(P)\cap V_\lambda)=j(P)$，还固定 $j(x)=x$，其临界点属于 $j(C)=C$。小结构的真值就是原来的 $T$。大结构在 $V_\lambda$ 参数上的真值是 $j(T)\cap V_\lambda=T$，故额外的同参数真值条件也成立。由 $j$ 拉回到 $V_\eta$ 即得 $\mu\in E$ 的见证。

这些检验都只涉及 $\chi$ 以下的结构及其图、满足关系和有界秩的集合。所留高度足以保证绝对性。任给 $E$ 均有见证，故成立平稳性。

## 61.4　$H$ 既给出内部模型，也给出外部的 club Berkeley

先在 $V_\lambda$ 内处理任一含 $\delta$ 为元素的传递集 $M$ 和闭无界 $C\subseteq\delta$。令 $x=M$，应用 $H$ 得到 $i$。它限制在 $M$ 上给出 $M$ 的非平凡初等自嵌入，其临界点在 $C$ 中。图属于 $V_\lambda$。因此

$$
V_\lambda\models\mathrm{ZF}+\text{“}\delta\text{ 是 club Berkeley”}.
$$

再取外部任意大的 $M,C$，以高参数 $X=(M,C)$ 应用 $H$，得到 $i(M')=M,\ i(C')=C$。因 $i(\delta)=\delta$，所以 $M'$ 是含 $\delta$ 的传递集，$C'$ 在 $\delta$ 闭无界。用上一段对 $M',C'$ 取自图 $u$。由于 $M'\in V_b$ 且 $b$ 极限，图 $u$ 仍属 $V_b$。将 $u$ 沿 $i$ 搬运即得外部见证。这里的初等性可以逐个公式检验，或在起初把 $M,C$ 及其满足关系一起装进 $X$，把源侧验证的秩余量一并保证。

所以 $H$ 给出了同一个 $\delta$ 在内外的 club Berkeley 性。它未制造第二个 Berkeley 基数。

## 61.5　$J$ 的第二重模型下界

$H(\delta,\lambda)$ 在任意更高的封闭高度 $L>\lambda$ 所给的 $V_L$ 内成立，只要外部已经成立。因为内部每项挑战只涉及 $\chi<L$，所有见证图、闭无界集与满足关系都在 $V_L$ 中。

给定任意闭无界 $E\subseteq\lambda$，再用一次 $J$。有 $\lambda\in j(E)$，而 $j(\lambda)$ 封闭，故

$$
V_{j(\lambda)}\models H(\delta,\lambda).
$$

由 $j$ 拉回存在量词，得某个 $\mu\in E$ 满足 $V_\lambda\models H(\delta,\mu)$。因此

$$
\boxed{\{\mu<\lambda:V_\lambda\models H(\delta,\mu)\}\ \text{在外部平稳}.}
$$

这一步只有在 $J$ 供给的外图下才已证明。$H$ 在低处给出的 $i$ 虽然把 $\mu$ 送到 $\lambda$，却没有把任意高的源高度送得更远。

## 61.6　反证初筛

* 若要求 $j$ 固定 $V_\lambda$ 的每个元素，则临界点变为 $\lambda$。由 61.4 已有更低的 Berkeley，直接违反[主线第 64 篇](../main/64-two-berkeley.zh-CN.md)。现在只要求取迹和给定的一个低处常元。不同输入所用低处图可以不同。
* 若把 $j(P)\cap V_\lambda=P$ 生硬改成 $j(P)=P$，取 $P=V_\lambda$ 就矛盾。
* 若升阶到任意 $\mathcal A\subseteq\mathcal P(V_\lambda)$ 都要求 $\{A\cap V_\lambda:A\in j(\mathcal A)\}=\mathcal A$，取 $\mathcal A$ 为所有在某个 $V_\xi$ 内有界的子集即可反证。$j(\mathcal A)$ 中有 $V_\lambda$，但 $V_\lambda\notin\mathcal A$。
* 在低处若临界点为 $h<\delta$，可数检测阻止一张更低图保存相关的全部超滤。$H$ 规定的参数要求位于先选输入这一侧，尚未使第二张图一定落在 $h$ 以下。

没有发现以上三种误加强之外的直接矛盾，不得据此宣称 $J$ 或 $H$ 相容。
