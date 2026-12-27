# 89　较弱的 rank Berkeley 问题中，两张几乎相同的图如何识别域高

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

下面只记录已核过的条件推论，**没有得到 rank Berkeley 矛盾**。[第 37 篇](../obstructions/37-second-prediction.zh-CN.md)的 $\delta,\rho,b,\lambda,\theta$ 和预测函数 $f$ 作为前提。也可以忘掉来源，只要求 $\delta<\lambda<\theta$，有一类位置 $\beta\in B\subseteq(\lambda,\theta)$，每个位置都可以从 $f$ 的前史和 $b,\lambda,\rho$ 判定，满足以下条件。

* $B$ 中每个位置的共尾性为 $\rho>\delta$，故两点之间有任意多固定有限个 $\omega$ 的秩余量。若 $\rho$ 在外部 $\lambda$ 以下，取 $\lambda$ 大于 $\rho+\omega$。
* 合格图 $t$ 是 $V_{\beta+\omega}$ 的初等自图，临界点 $b$，固定 $\lambda,\beta,\rho,\delta,f\restriction\beta$，并有 $f(\beta)=b$。各点存在合格图，且所用图的临界列共尾于 $\delta$。所有定义在含有必要秩余量的截段里绝对。

标签 $T=t\restriction V_\rho$。每个位置可以有不止一种标签。标签出现的次数以位置集合的序型计，在同一位置多次实现只算一次。写

$$
\pi_T(\beta)=\operatorname{otp}\{\alpha\in B\cap\beta:T\text{ 在 }\alpha\text{ 出现}\}.
$$

位置条件还须对保留 $b,\lambda,\rho,\delta$ 及前史的图保持。实际取 $B=F_b^\rho\cap(\lambda,\theta)$，判断任何所用初段都无需 $\theta$。

## 1　重复判别

若 $\beta<\gamma$ 处有相同标签 $T$ 的合格图 $t,e$，记

$$
a=t(b)=e(b),\qquad r=e(t),\qquad s=t\cdot t.
$$

这里 $s$ 是应用，定义在 $V_{\beta+\omega}$ 上。它在 $\beta$ 上的取值也可直接用 $t(t\restriction V_{\beta+1})$ 计算。于是 $s$ 初等且固定 $\beta,\lambda,\rho,\delta,f\restriction\beta$，$r$ 初等且固定 $e(\beta),\lambda,\rho,\delta,f\restriction e(\beta)$。二者临界点均为 $a$，都固定 $b$。又 $e(\beta)>\beta$，因为 $f(e(\beta))=a>b$。
二者在 $V_\rho$ 上的限制同为 $T\cdot T$。若 $A\subseteq V_\rho$，则

$$
r(A)=\bigcup_{\xi<\rho}r(A\cap V_\xi)
=\bigcup_{\xi<\rho}s(A\cap V_\xi)=s(A),
$$

这里用两边都固定 $\rho$。特别是 $r(T)=s(T)=T'$，用标准有序对将函数图编码。同理 $s\cdot t$ 在 $\beta$ 处合格，且标签正是 $T'$。关于应用的初等性可用[第 83 篇](83-synchronous-tails.zh-CN.md)的逐式证明。

前史里的全部合格性判断均在 $\beta$ 以下完成，故

$$
s(\pi_T(\beta))=\pi_{T'}(\beta),\qquad
r(\pi_T(\beta))=\pi_{T'}(r(\beta)).
$$

在第二式里先有 $r(\beta)<e(\beta)$。由于 $\beta$ 本身出现 $T'$，得到

$$
\boxed{r(\beta)>\beta\quad\Longleftrightarrow\quad
 r(\pi_T(\beta))>s(\pi_T(\beta)).}
$$

因此只要此前出现次数是 $r,s$ 一致作用的序数，$r$ 就固定 $\beta$。这不仅包括所有小于 $\rho$ 的次数，也包括任何在两边都正确且由同一公式从 $\lambda,\rho,\delta,b$ 和同样的低参数像唯一读出的序数。比如有预先选定的序数刻度列 $\langle \kappa_i:i<\rho\rangle$，其定义在两段都绝对且所用项低于两段高度，则第 $\kappa_i$ 次（从零开始）仍可用该结论，**无需 $i$ 本身被固定**。

## 2　直接后果

记 $m(\beta)$ 为 $\beta$ 处所有合格图的 $b$ 像的最小值。若 $r(\beta)=\beta$，则 $\beta+\omega$ 仍低于 $e(\beta)$，故 $r$ 必固定 $m(\beta)$，从而

$$
m(\beta)<a.
$$

特别是凡以最小值作标签，且标签将再现，此前次数必须落在 $r,s$ 的分歧之中。只有一个后继位置且不指定前史次数，还不能从此得到矛盾。

## 3　大批次给出的限制

对序数计数门槛 $\kappa$，可在 $\beta$ 以下按是否已经出现至少 $\kappa$ 次筛选标签。从所有通过者取 $T(b)$ 的最小值 $v_\beta(\kappa)$，空时置 $\delta$。此处只用较早的位置。任一合格 $t$ 在 $\beta$ 已足够推出

$$
s(v_\beta(\kappa))=v_\beta(s(\kappa)).
$$

若 $\pi_T(\beta)\ge\kappa$ 且 $s(\kappa)=\kappa$，则 $v_\beta(\kappa)<t(b)$。无须 $T$ 以后再出现。

若改为只统计当前就在 $\beta$ 处出现的标签，在这个步骤需要 $r(\beta)=\beta$，因为 $s$ 的定义域看不见自身完整高度上的全部初等图。此时可让每个标签 $T$ 自己按 $T(b)$ 决定阈值，仍保留可定义性。若 $T$ 达标，则所有当前达标标签的最小像仍须严格低于 $a$。但这个较小者有可能恰在 $\beta$ 最后一次出现。不可将“到此已有足够多次”和“此后还有至少一次”混用。
