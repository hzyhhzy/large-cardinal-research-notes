# 3　第一层提升是自动的

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

> 后续进展见[最短反证](../obstructions/06-absorption-no.zh-CN.md)和[总表](Early-guide.zh-CN.md)。第二层末图及依赖它的加强均已被排除。本文保留原始推导，独立引理须按其实际前提使用。

本篇与[被排除的重排规则](02-reindex.zh-CN.md)无关，全程只用 [UR](00-baseline.zh-CN.md)。设 $U$ 是它给出的正规超滤，$S_P=\{i:b_i^P=i\}$。这里的「几乎所有」均按 $U$ 理解。

## 不需要同时选择局部见证

设 $(B_\alpha)_{\alpha<h}$ 是给定族，$B_\alpha\subseteq V_h$，几乎处处非空。将关系 $\langle\alpha,x\rangle$ 满足 $x\in B_\alpha$ 编成单一谓词。其回应行的临界点为 $d$。在 $S$ 与非空位置的交中取一点，沿该行拉回，知 $B_d\ne\varnothing$。只选一个 $y\in B_d$。此后对所有 $\alpha\in S$，有 $k_\alpha(y)\in B_\alpha$。

若 $B_\alpha\subseteq\mathcal P(V_\alpha)$，则上式可以加强为存在单个 $Y\subseteq V_h$，满足

$$
\{\alpha<h:Y\cap V_\alpha\in B_\alpha\}\in U .
$$

把不合类型或为空的位置先处理成 $\{\varnothing\}$ 并记录原有效位置。取 $Y=\bigcup_i k_i(y)$，由同行的相容性知 $Y\cap V_\alpha=k_\alpha(y)$ 对 $\alpha\in S$ 成立。这个结论适用于单值族，也适用于许多局部见证之间没有预设兼容关系的情形。

## 真值转移

对 $X_1,\ldots,X_m\in V_{h+1}$ 和每个一阶公式 $\varphi$，有

$$
V_{h+1}\models\varphi(X_1,\ldots,X_m)
\iff
\{\alpha<h:V_{\alpha+1}\models\varphi(X_1\cap V_\alpha,\ldots,X_m\cap V_\alpha)\}\in U .
$$

等号的判定由出现差异处的秩给出。对 $X\in Y$，若 $\operatorname{rank}(X)<h$ 则在尾段上直接核对。若 $X$ 的秩为 $h$，则 $X$ 中成员的秩在 $h$ 内无界，在一个闭无界集的极限位置 $\alpha$ 仍在 $\alpha$ 内无界，因此 $X\cap V_\alpha$ 的秩为 $\alpha$，不可能属于 $Y\cap V_\alpha$。布尔运算由超滤性质保持。存在量词从全局到局部使用见证的截断，反向使用前节的单个 $Y$。这是直接的公式归纳，无需在 ZF 中无条件套用任意超积的 Łoś 定理。

## 两个结论

对任意指定回应行，定义 $L(X)=\bigcup_i k_i(X)$，$X\in V_{d+1}$。在其 $S$ 上，$L(X)\cap V_\alpha=k_\alpha(X)$，而 $k_\alpha:V_{d+1}\to V_{\alpha+1}$ 的限制初等。代入真值转移即得

$$
\boxed{L:V_{d+1}\prec_{\rm emb} V_{h+1},\qquad L(d)=h.}
$$

符号 $\prec_{\rm emb}$ 在此只表示存在指定的初等嵌入。

其次对行中任一 $i$，设 $k_i^+(X)=\bigcup_{\rho<h}k_i(X\cap V_\rho)$。在 $S$ 中高于 $i$ 的每个 $\alpha$ 都被 $k_i$ 固定，因此

$$
k_i^+(X)\cap V_\alpha=k_i(X\cap V_\alpha).
$$

在这些 $\alpha$ 上把 $k_i$ 限制到 $V_{\alpha+1}$，再用真值转移，得 $k_i^+:V_{h+1}\to V_{h+1}$ 初等。它固定 $P$，且所有同行吸收等式在提升后仍成立，因为可以在两图都固定的共尾多个高度上检验。所用定义唯一、统一，不需要额外选择。

所以若将 UR 的规则改为对每个 $P\in V_{h+1}$ 指定一行固定 $P$ 的 $V_{h+1}$ 初等自嵌入，强度恰好不变。反向只要限制到 $V_h$。下一步再增加一层就完全不同，见[两层反证](04-collapse.zh-CN.md)。

## 第二层的障碍

对任意 $a_\alpha\subseteq\mathcal P(V_\alpha)$，集合

$$
\{X\subseteq V_h:\{\alpha:X\cap V_\alpha\in a_\alpha\}\in U\}
$$

不可能在所有 $X\subseteq h$ 上都给出 $U$ 的答案。取 $D\subseteq h$ 满足 $\alpha\in D\iff D\cap\alpha\notin a_\alpha$ 即得。这排除了沿同一超滤用这种形式恢复整个第二层，未排除[初等末图 $E_2$](01-terminal.zh-CN.md)本身。
