# 87　核对谓词保持与闭无界条件

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[第 80 篇](80-predicate-window.zh-CN.md)中 $R(\lambda)$ 与通常的 totally Reinhardt 要求实际等价。下面补全逆向，尤其是类参数两种写法的差别。闭无界部分的简化由同组 shortprogram 指出。

按照 [R. Cutolo，*Berkeley Cardinals and the search for V*，Definitions 2.1.3、2.1.7、2.1.8](https://www.fedoa.unina.it/11570/1/cutolo_raffaella_29.pdf#page=13)，在无选择的这里，$\lambda$ 的封闭性意味着任一 $\alpha<\lambda$ 都没有从 $V_\alpha$ 到 $\lambda$ 的共尾映射。允许定义域是其子集不改变条件，未定义处填零即可。

## 类保持的两种读法

设 $\lambda$ 封闭，$P\subseteq V_\lambda$，$j:V_\lambda\to V_\lambda$ 初等。按类取并的版本是

$$
j^+(P)=\bigcup_{\alpha<\lambda}j(P\cap V_\alpha)=P.
$$

它推出

$$
j(P\cap V_\alpha)=P\cap V_{j(\alpha)}.
$$

这是因为较大的各截段再限制到 $V_{j(\alpha)}$ 全都得到同一集合。

对任意给定的有限公式表及参数，可以在 $\lambda$ 以下取一处足够高的 $\alpha$，使 $j(\alpha)=\alpha$ 且 $V_\alpha$ 对这张带 $P$ 的公式表反射。反射高度有一个闭无界集，在其中取递增的 $\omega$ 列不断越过 $j$ 的值再取上确界即可。出现的最小秩见证界由 $\lambda$ 的封闭性控制，序列由各步取最小可行序数确定，不用相依选择。于是 $P\cap V_\alpha$ 这个实际集合作为参数被固定，$j$ 在这一段带着谓词仍是初等的。由反射得整个 $(V_\lambda,\in,P)$ 上的初等性。反向只需用截段的定义。

## 把闭无界集放进谓词

若 $\lambda$ totally Reinhardt，把 $P$ 及给定闭无界集 $C\subseteq\lambda$ 一起按两个不同标记编码。取同一个 $\kappa$ 为临界点的一批自图，它们都保持这份谓词，且 $j(\kappa)$ 在 $\lambda$ 中任意高。

对每个 $\xi<\kappa$，$\gamma=\min(C\setminus(\xi+1))$ 由固定参数给出，故被每一张图固定。如果 $\gamma\ge\kappa$，取 $j(\kappa)>\gamma$ 就有矛盾。所以 $C\cap\kappa$ 在 $\kappa$ 中无界，从而 $\kappa\in C$。这给出 $R(\lambda)$。反向的论证已见 [80.1](80-predicate-window.zh-CN.md)。
