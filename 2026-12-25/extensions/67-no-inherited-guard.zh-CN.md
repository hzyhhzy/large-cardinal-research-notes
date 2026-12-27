# 67　自由延拓的低处附加谓词不能任意省掉

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这是[第 66 篇](66-exact-and-lift.zh-CN.md)的一条严格限制。保留精确移动、同一个 $T$ 和承接自由延拓的 $\theta$。在第二条选择

$$
A=(P\cap V_\theta)\oplus(T\cap\theta).
$$

取这一输入给出的 $\lambda,R$。每张允许的延拓 $j$ 把 $\lambda$ 送到 $\nu\in T\cap\theta$，同时保持高谓词 $P$ 的限制。

## 67.1　不能只沿用由外层一致给定的低处谓词

设一个公式 $\varphi(x,\xi,a)$ 和某个 $a\in V_\lambda$ 在 $(V_L,\in,P)$ 中分别对 $\xi\in T$、$\xi\ge\lambda$ 唯一指定 $R_\xi\subseteq V_\xi$。假设

$$
R_\lambda=R
$$

且某个低处临界点最小的适用 $u:V_\lambda(R)\to V_\lambda(R)$ 固定 $a$。那么这张 $u$ **不能**按第 66 篇的规则延拓。

事实上写 $c(\xi)$ 为 $V_\xi(R_\xi)$ 适用自图的最小临界点。这些值在 $V_L$ 里由 $\xi,a$ 和高谓词定义。由精确移动，$c(\xi)<\delta$。对 $\lambda<\nu$ 取精确移动图时，令低处谓词同时标记单点 $a,c(\lambda)$，得到

$$
c(\nu)=c(\lambda).
$$

而 $(V_\theta,\in,P\cap V_\theta)\prec(V_L,\in,P)$。所以一旦 $u$ 能延拓成 $j$ 并将 $\lambda$ 送到 $\nu\in T\cap\theta$，因 $j(a)=a$，就有

$$
u(c(\lambda))=j(c(\lambda))=c(\nu)=c(\lambda).
$$

这与 $c(\lambda)=\operatorname{crit}(u)$ 冲突。

特别地，$R$ 不能是空谓词，不能只取 $P\cap V_\lambda$，也不能只取从高谓词和 $\delta,\lambda$ 统一定义的一个谓词。$a=\delta$ 时适用自图按定义固定它。

## 67.2　更一般的限制

对任意允许的延拓图 $j$，若适用 $u$ 固定 $a\in V_\lambda$，则 $u$ 必须固定所有在 $(V_L,\in,P)$ 中用 $a,\lambda,\delta$ 唯一定义的 $V_\lambda$ 中元素。

若 $x$ 是这样的元素，令 $\nu=j(\lambda)$。用精确移动的低处谓词同时标记 $a,x$，则在 $(V_L,\in,P)$ 中把公式里的 $\lambda$ 换成 $\nu$ 后仍唯一得到 $x$。再用 $V_\theta$ 的正确性及 $j$ 的初等性得 $u(x)=x$。

这不是对第 66 篇本身的反证。$R$ 是 $\lambda$ 高度的整个谓词，可以携带外层公式及所有低参数的真值，还可以携带 $T\cap\lambda$ 等新的信息。这些信息未必能按第一节的条件在 $(V_L,\in,P)$ 中统一辨认。
