# 93　重复限制与真值正确性

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇把[第 91 篇](91-many-images.zh-CN.md)的外部高度再定位。写 $V_\alpha\prec_n V$ 表示带 $V_\alpha$ 内一切集合参数的 $\Sigma_n$ 公式真值正确。与整个宇宙比较时，只对每个固定的有限复杂度使用其部分真值定义。

## 93.1　整层初等包含

设 $\lambda$ 封闭且有一批初等自图 $j:V_\lambda\to V_\lambda$，同一临界点 $\kappa$ 的各个像在 $\lambda$ 中无界。则

$$
V_\kappa\prec V_\lambda,\qquad V_{j(\kappa)}\prec V_\lambda .
$$

对任意有限公式表，取 $V_\lambda$ 中对这张表正确的反射高度。它们在 $\lambda$ 中含闭无界集，且“对这张表反射”本身在 $V_\lambda$ 中无参数可定义。对于每个 $\xi<\kappa$，其后第一处反射高度被所有这些自图固定，必低于 $\kappa$，否则有某个 $j(\kappa)$ 在它上方。故 $\kappa$ 以下有共尾多个反射高度。把子公式也列入即可证明 $\kappa$ 处反射。再沿 $j$ 搬运为第二式。

若又有一次外图 $e$，如 [88.1](88-crossed-heights.zh-CN.md) 的 $X_1$，则逐公式把这些结论沿 $e\restriction V_\lambda$ 搬运。记 $H=e(\lambda)$，$G=e\restriction V_\lambda$，$\delta=\sup G[\lambda]$。由 [90.1](90-fixed-bounds.zh-CN.md) 的同一反射证明，$V_\delta\prec V_H$ 不需要重复性。于是

$$
V_\lambda\prec V_\delta\prec V_H,\qquad
V_{G(j(\kappa))}\prec V_\delta.
$$

左端第一条箭头是**包含**，同时仍有 $G$ 这张非平凡初等图。不能仅由 $G$ 的初等性推出包含初等。

## 93.2　两步正确性

若固定 $V_\gamma$，它以包含方式初等嵌入无界多个 $V_\zeta$，则

$$
V_\gamma\prec_2 V .
$$

先由存在一个集合见证即可装入足够高的 $V_\zeta$，得 $\Sigma_1$ 正确。对于 $\forall x\exists y\,\varphi$，$\varphi$ 为有界公式，外真内真由前述 $\Sigma_1$ 正确性给出。内真时，每个外部 $x$ 都可放入某个这样的 $V_\zeta$，其中有见证。故外真。

若还知道上述 $V_\zeta$ 都满足 $V_\zeta\prec_n V$，同一论证给出 $V_\gamma\prec_{n+2} V$。先对最外一个存在量词用任意高处容纳见证，再对最外的全称、存在量词依次使用前一步与任意高模型。每个 $V_\zeta$ 给出的内层 $\Pi_n$ 判定都可直接带出。

故 $X_1(\lambda)$ 已经给出 $V_\lambda\prec_2 V$。$Z(\lambda)$ 每个重复限制的 $\delta$ 也有 $V_\delta\prec_2 V$。特别地，

$$
\boxed{Z^\uparrow(\lambda)\quad\Longrightarrow\quad V_\lambda\prec_4 V .}
$$

此处没有假定任意无选择版本的不可达高度天然 $\Sigma_1$ 正确。

## 93.3　外移还可把像送到二阶正确高度

这里“二阶正确”只表示上节的 $\Sigma_2$ 正确性。若 $Z^\uparrow(\lambda)$，则对任意 $\theta>\lambda$ 都有

$$
q:V_\theta\to V_\eta,\qquad
\operatorname{crit}(q)=\lambda,\quad q(\lambda)>\theta,\quad
V_{q(\lambda)}\prec_2 V.
$$

选重复限制使 $\delta>\theta$。取 [91.1](91-many-images.zh-CN.md) 中的图，使其把 $\lambda$ 送到高于 $\theta$ 的 $G(j(\kappa))$，再限制到 $V_\theta$。由 93.1 和 93.2，所需的正确性成立。这类目标在实际的外部宇宙中无界。

同理，任一 $V_\kappa\prec V_\lambda$ 的上述临界点也满足 $V_\kappa\prec_4 V$。它们在 $V_\lambda$ 内一并对任意固定有限复杂度给出类似外移，直接截取把 $\kappa$ 送到足够高的 $j$ 即可。这没有证明 $V_\lambda\prec V$。
