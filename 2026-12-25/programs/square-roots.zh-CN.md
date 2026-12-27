# 自应用的根可以精确落在一张给定图上

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本文只给必要条件。证明不使用选择公理。输入条件可以是 [Glint](glint.zh-CN.md) 的一张真类自图，也可以是 [Prism](prism.zh-CN.md) 或 [Weave](weave.zh-CN.md) 中保持某个固定局部谓词的任一行。

## 1. 一次自应用与精确秩

在 $\mathsf{ZF}(q)$ 下，令 $q:V\to V$ 初等，$\mu=\operatorname{crit}(q)$。给定 $q$ 固定的极限高度 $\gamma>\mu$，写 $Q=q\restriction V_\gamma$。在 $V_\gamma$ 的非平凡初等自图集合上，令

$$
\operatorname{Sq}(t)=\bigcup_{\alpha<\gamma}t(t\restriction V_\alpha).
$$

这里仅对 $\operatorname{Sq}(t)$ 确为所需自图的情形连边 $t\to\operatorname{Sq}(t)$。因为 $t$ 在序数上不减，定义中的各段覆盖 $V_\gamma$ 而且相容。凡 $\operatorname{Sq}(t)=s$，有

$$
\operatorname{crit}(s)=t(\operatorname{crit}(t))>\operatorname{crit}(t).
$$

只需把每个足够高的限制上关于第一移动点的断言沿 $t$ 搬运。因此这条关系有良基秩 $r(s)\le\operatorname{crit}(s)$。

$q(Q)=\operatorname{Sq}(Q)$。事实上 $q$ 将给定限制图的截段送往在 $q(\alpha)$ 处的截段，且 $q[\gamma]$ 在 $\gamma$ 中共尾。$\gamma$ 固定，故

$$
q(r(Q))=r(q(Q))>r(Q).
$$

于是

$$
\boxed{r(Q)=\mu.}
$$

若 $q$ 同时保持某一个给定的类谓词 $A$，则 $Q$ 对集合 $A\restriction V_\gamma$ 完全初等。理由是对这个限制谓词的描述用一个固定公式，因而限制作为集合固定。再沿 $q$ 搬运集合结构的满足关系，公式码均固定。因此可将上面的关系也限制在保持该谓词的自图上，仍有相同的秩等式。可再加任意有限个 $q$ 固定的集合参数。

## 2. 一整批根与任意高延长

令

$$
U=\{X\subseteq\mu:\mu\in q(X)\}.
$$

考虑在高度 $\gamma$ 上恰有 $\operatorname{Sq}(t)=Q$ 的所有根的临界点集 $C_\gamma$。$q(C_\gamma)$ 是以 $q(Q)$ 为目标的临界点集。$Q$ 自己就是候选根，所以

$$
C_\gamma\in U.
$$

特别地任意闭无界 $C\subseteq\mu$ 里都可取到一个这样的临界点。

还可把 $\gamma$ 取到任意高。$q$ 固定的极限高度无界，对每个序数 $\theta$，令

$$
S_\theta=\bigcup\{C_\gamma:\gamma>\theta,\ \gamma\text{ 为 }q\text{ 固定的极限高度}\}.
$$

这里按条件从 $\mu$ 分离即可。每个 $S_\theta$ 都在 $U$ 中，且随 $\theta$ 递减。这个递减族最终恒定，因为每个会被排除的点有唯一第一排除时刻，把这些时刻用替代收在一个集合里即可。所以有 $U$ 大量的临界点，每一个都能在无界多个高度实现精确根。

更强的是，先固定一个 $q$ 不动的低极限高度 $\gamma>\mu$。记 $\mathcal E_\gamma$ 为相关自图集，考虑其上的超滤

$$
D_\gamma=\{X\subseteq\mathcal E_\gamma:Q\in q(X)\}.
$$

给任何更高的 $q$ 固定极限高度 $\delta$，令 $\mathcal R_{\gamma,\delta}$ 收集所有 $t\in\mathcal E_\gamma$，满足 $\operatorname{Sq}(t)=Q$，且存在 $\delta$ 上的自图 $s$ 使

$$
s(\gamma)=\gamma,\quad s\restriction V_\gamma=t,\quad
\operatorname{Sq}(s)=q\restriction V_\delta.
$$

则 $\mathcal R_{\gamma,\delta}\in D_\gamma$。因为沿 $q$ 传递后，$Q$ 是所需的低图，而 $q\restriction V_\delta$ 是所需的高图。对任意高处分段取并后再使用最终恒定，便得

$$
\boxed{\text{对 }D_\gamma\text{ 几乎所有低图 }t,\quad
t\text{ 是 }Q\text{ 的根，且在任意高处可延长成相应高图的根。}}
$$

这一步保留整张低图。若给定 $q$ 保持的谓词，仍能要求所有限制图都保持其相应限制。

## 3. 高处的任意有限组标记

在 [Prism](prism.zh-CN.md) 等情况下，先给定低图 $q$ 与任意有限批额外序数。若它们未被 $q$ 固定，可先换为充分靠后的应用尾项，见 [第 104 篇](../extensions/104-no-listed-rows.zh-CN.md)。对换后的图重新应用前两节，可同时要求所取的低图与高图固定所需标记。这里会改变 $\mu$，不能声称仍能在原来的临界点以下完成。

另一个变形不改变 $\mu$。给定多个 $q$ 固定的参数，凡能同时编码在一个 $q$ 固定的集合或类谓词中，都可要求精确根保持该编码。如果只给出了每个参数分别被固定，而且其索引长度超过临界点，则仍须验算整个编码的固定性。

## 4. 一个尚不能消去的量词差异

上节得到的是同一张低图有任意高的相容延长。没有证明各个高度的延长之间也可以相容。特别没有从 $Q$ 得到一个真类 $r$ 使 $r\cdot r=q$。如果这最后一步可以无限重复，临界点会无限下降。因而试图借共同低图构造全域根时，这恰恰是需要新论证的地方。

## 5. 相关工作以及一个不能采用的捷径

Marwan Salam Mohammd 的 [Reinhardt Cardinals and Eventually Dominating Functions，第 3 节](https://arxiv.org/pdf/2505.00637#page=4) 已经定义相同的平方与根。其引理 3.6 和定理 3.8、3.10 尤其相关。这里的根秩和同时在任意高处延长是据上述定义直接推论，本文不主张优先权。

设 $\gamma>\sup_{n<\omega}q^n(\mu)$ 是被 $q$ 固定的正则基数。由该文定理 3.10，若 $\mathcal A\in D_\gamma$，则

$$
\exists\xi<\gamma\quad \sup_{t\in\mathcal A}t(\xi)=\gamma.
$$

理由是若处处有界，把每点的上确界组成 $f:\gamma\to\gamma$，则 $q(f)$ 在每点控制 $Q$，而该文定理 2.2 排除此事。特别地，第 2 节的大量可延长根无法同时限制到每一层像都有统一界的小树中。这里只针对 $D_\gamma$ 大子集与正则高度。
