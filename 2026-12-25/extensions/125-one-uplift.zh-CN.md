# 125　统一的向外图可以换成每个谓词各自向上一次

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[主线第 90 篇](../main/90-club-without-powerset.zh-CN.md)构造了一个去掉幂集、保留完整收集的 club Berkeley 模型。这里给出更低的充分条件。其差别有一条实际的模型箭头作证据。

## 1　单次上延

仍假设 $\lambda$ 封闭，$R(\lambda)$ 表示[第 80 篇](80-predicate-window.zh-CN.md)的低处谓词条件。另记 $U(\lambda)$ 如下：

$$
\forall A\subseteq V_\lambda\ \exists H>\lambda\ \exists A'\subseteq V_H
\qquad (V_\lambda,\in,A)\prec (V_H,\in,A').
\tag{1}
$$

要求的是实际的初等包含。不同谓词可以得到不同高度，不假设目标正则、见证能同时选取，或 $A\mapsto A'$ 保持任何运算。

(1) 的形式可与 [Hamkins 和 Johnstone，Definition 1](https://arxiv.org/pdf/1403.2788#page=2) 的 strongly uplifting 对照。这里只要求一次真扩张，使用 $V_\lambda$ 的任意子集为谓词。在 ZF 中不把它简化成 $\lambda$ 的子集，也不套用含选择的等价定理。

设 $T$ 是以下可递归公理化的理论：ZF 去掉幂集，保留完整收集，并有一个不可数正则 $\delta$ 是 club Berkeley，$V_{\delta+1}$ 存在且没有幂集。下列是条件定理：

$$
\begin{aligned}
R(\lambda)+U(\lambda)
&\ \Longrightarrow\ \text{有传递集合模型 }N\models T\text{，可取 }\delta=\lambda,\\
R(\lambda)+
 \bigl(\exists p:V_{\lambda+1}\prec V_{L+1},\ \operatorname{crit}(p)=\lambda\bigr)
&\ \Longrightarrow\ V_\lambda\models
\mathrm{ZF}+\text{“有无界多个 }h\text{ 满足 }R(h)+U(h)\text{”}.
\end{aligned}
$$

第二行中 $p$ 是初等嵌入，并非初等包含。这里的假设没有已知相容性结论。第二行实际给出外部 $\lambda$ 中的平稳集。

## 2　每张低图各自延长，再统一截到同一世界

假设第一行左边。令 $\theta$ 为首个大于 $\lambda$ 且 $V_\theta\models\mathrm{ZF}$ 的序数。任一 (1) 的目标均合格，故 $\theta$ 存在。取固定世界 $W=V_\theta$。

任给 $X=V_{\lambda+1}$ 的有限多个成员、闭无界 $C\subseteq\lambda$ 以及有限多个小于 $\theta$ 的序数。由 $R(\lambda)$，取 $q:V_\lambda\to V_\lambda$ 临界点在 $C$，将这些低参数与 $C$ 作谓词同时保持。

把 $q$ 的整张图编码成一个 $V_\lambda$ 的子集。对这个谓词用 (1)，得

$$
(V_\lambda,\in,q)\prec(V_H,\in,t).
$$

$t$ 在 $V_\lambda$ 上等于 $q$，并且是 $V_H$ 的初等自图。后一点对每个固定公式使用“参数列与其逐项像给出等价真值”，再用初等包含即可。更重要的是，$(V_H,\in,t)$ 满足给定 $t$ 为谓词的分离、替换，因为封闭高度 $V_\lambda$ 中即使加上任意谓词也满足这些模式。

因而 $H$ 以下有任意高的 $t$ 不动点。确实，在这个带谓词的世界中，从任意 $\gamma_0$ 开始作 $\gamma_{n+1}=t(\gamma_n)+1$，由替换得到 $\gamma=\sup_{n<\omega}\gamma_n<H$。初等性给 $t(\gamma)=\gamma$。这里并没有假定外部 $\operatorname{cf}(H)>\omega$。

将 $t$ 的应用尾列记为 $t_n=t^n\cdot t$，幂表示有限复合，点乘表示搬运有界限制然后取并。可只在高于给定序数的一个不动点 $\gamma$ 上操作。在 $V_H$ 内令 $b=t\restriction V_\gamma$，则

$$
t_n\restriction V_\gamma=t^n(b).
$$

由带谓词替换，右边整列在 $V_H$ 中。$t$ 把该列送到自身去掉首项的尾列。若有 $\gamma$ 以下的序数被无穷多项移动，则首个这样的序数被 $t$ 固定，于是被 $b$ 固定，再逐项搬运便被每张图固定，矛盾。故 $t_n$ 最终同时固定 $\lambda$ 及给定的有限序数。若 $\theta<H$，把 $\theta$ 也列为目标。若 $\theta=H$，则无须添加。

这些 $t_n$ 在 $V_\lambda$ 上等于 $q$ 的同样尾项。确实 $q[\lambda]$ 在 $\lambda$ 中共尾，故有界限制的像足以覆盖全部 $V_\lambda$。低处尾项仍保持给定谓词，临界点仍属 $C$，见[主线第 83 篇](../main/83-synchronous-tails.zh-CN.md)。于是选取充分晚的一项并限制到 $W$，它固定 $\lambda$、指定序数及所有指定的 $X$ 成员。低参数作为集合被固定，是由作为谓词被保持和 $\lambda$ 固定共同得出的。

至此正好得到第 90 篇第一节的结论，其余证明逐字适用。等价地，用[第 124 篇](124-small-collection-model.zh-CN.md)的单个二元关系判准：每个属于 $\operatorname{HOD}(X)^W$ 的 $X$ 上关系都由有限序数和低处参数定义，故可被上述自图固定。

## 3　从原先的整层向外图反射

现有第二行的 $p$。$L=p(\lambda)$ 封闭，$V_\lambda\prec V_L$。在 $V_L$ 内，$R(\lambda)$ 仍成立，因为其涉及的集合、图和满足关系都在这一秩段内。

给任意 $A\subseteq V_\lambda$，则

$$
(V_\lambda,\in,A)\prec (V_L,\in,p(A)).
$$

对左侧的每条公式相对化到 $V_\lambda$，沿 $p$ 搬运即可。$V_L$ 上带谓词 $p(A)$ 的结构有闭无界多个初等截段。这里可在外部对每个 $\xi<L$、每条存在公式及每组 $V_\xi$ 内参数，取有见证时的最小见证秩。封闭性将这些秩统一限在 $L$ 以下，从该函数的极限封闭点得到所需截段。没有选取见证本身。

取一处这样的 $\eta$ 落在 $(\lambda,L)$。由两次包含，

$$
(V_\lambda,\in,A)\prec(V_\eta,\in,p(A)\cap V_\eta).
$$

右边结构、谓词和该初等包含的验证都在 $V_L$ 内。于是

$$
V_L\models R(\lambda)+U(\lambda).
$$

再给任意闭无界 $C\subseteq\lambda$，有 $\lambda\in p(C)$。在 $V_{L+1}$ 说“$V_L$ 中有一个 $p(C)$ 内的高度满足 $R+U$”，沿 $p$ 拉回即得所需平稳反射。

第二行尤其说明，给所有谓词同时指定一张相容的整层向外图，在这个结果中确实是很富余的假设。
