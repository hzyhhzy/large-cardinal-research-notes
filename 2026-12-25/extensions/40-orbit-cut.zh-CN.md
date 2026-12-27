# 40　可数共尾上界以下，所有自图共同越不过的第一个截点

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇记录[主线第 53 篇](../main/53-down-to-p2.zh-CN.md)的补充。它可在**没有任何吸收等式**的情形使用。以下是必要条件，尚未排除该篇的两轮 $P_2$。

## 40.1　固定高度的全体自图

取主线第 53 篇的 $h,\Omega$，$\Omega$ 是 $h$ 上正规测度的函数商序型上确界。取某个由 $h$ 确定的

$$
\gamma>\Theta(V_{h+1})+\omega,
$$

例如右侧再加 $\omega$。按该篇的前提，对 $V_\gamma$ 上任意指定的有限多个常元，均有固定 $h$ 及各常元的初等自嵌入，临界点小于 $h$。若原图在更高处，附加常元 $\gamma$ 后限制即可。用到的所有定义均在该篇 $V_L$ 内正确，因 $L$ 封闭且相对高度足够。尤其 $\Omega$ 低于 $\gamma$，由 $h$ 唯一确定。

引进**全部**初等自嵌入 $j:V_\gamma\to V_\gamma$，要求 $j(h)=h$，允许恒等，记此集合为 $\mathcal J$。它对复合封闭。令

$$
F(\xi)=\sup_{j\in\mathcal J}j(\xi)\quad(\xi<\Omega),\qquad
C=\{\xi<\Omega:\forall j\in\mathcal J\ j(\xi)=\xi\}.
$$

这里不要求 $j$ 保持整个 $\mathcal J$。计算 $\mathcal J,F,C$ 的场所严格高于这些图的定义域。$C\subseteq\Omega$ 本身则在每张图的定义域内。

**引理。** $C$ 有界于 $\Omega$，且某个 $\xi<\Omega$ 满足 $F(\xi)=\Omega$。

若 $C$ 无界，由主线第 52、53 篇，低参数定义不可能给出到 $\Omega$ 的短共尾序列，故 $\operatorname{otp}(C)=\Omega$。选一张额外固定 $C$ 的图，临界点小于 $h$。它逐点固定 $C$ 且保持其递增枚举，矛盾。

若处处有 $F(\xi)<\Omega$，从任一 $\xi_0<\Omega$ 开始，递归取 $\xi_{n+1}=F(\xi_n)+1$。这列由 $h,\xi_0$ 定义，故 $\lambda=\sup_n\xi_n<\Omega$，虽然 $\Omega$ 的实际共尾性只有 $\omega$。各图均在该上确界处连续，故 $j(\lambda)=\lambda$。于是 $C$ 无界，矛盾。证毕。

## 40.2　保证一个断点有不可数但小于 $h$ 的共尾性

以 $\rho_0=\Omega$ 开始，在可行时递归取

$$
\rho_{i+1}=\min\{\xi<\rho_i:F(\xi)=\rho_i\}.
$$

第一步必能取到。每个 $\rho_i>h$，因为 $j(h)=h$。严格下降不可能无限长。设 $\rho_m$ 为末项，$m\ge1$。

对每一项，都有 $j[\rho_i]\subseteq\rho_i$ 对所有 $j\in\mathcal J$ 成立。对 $i=0$ 由 $j(\Omega)=\Omega$ 得。已知对 $\rho_i$ 成立，若 $\eta<\rho_{i+1}$ 且某个 $j$ 满足 $j(\eta)\ge\rho_{i+1}$，则对所有 $k\in\mathcal J$，有

$$
k j(\eta)\ge k(\rho_{i+1}).
$$

因此 $F(\eta)\ge\rho_i$。归纳假设给出反向不等式，违反 $\rho_{i+1}$ 的最小性。

对每个 $i>0$，有某张图将 $\rho_i$ 移到严格更高处。否则 $F(\rho_i)=\rho_i$。而所有图都把其严格前段映入其自身，所以 $\rho_i$ 不可能是后继，亦不可能可数共尾。

最后取 $\rho=\rho_m$。按终止条件有 $F(\eta)<\rho$ 对所有 $\eta<\rho$ 成立。重复第 1 节的可数步递归，这次只用 $\operatorname{cf}\rho>\omega$ 就得到 $C\cap\rho$ 无界。若 $\operatorname{otp}(C\cap\rho)\ge h$，选择一张额外固定 $C\cap\rho$ 的图，其临界点低于 $h$。和前面相同，这会违反该图对递增枚举的保持。因此

$$
\boxed{\omega<\operatorname{cf}\rho\le\operatorname{otp}(C\cap\rho)<h<\rho<\Omega.}
$$

## 40.3　可以先规定临界点的下界

若原假设允许临界点取在任意给定 $d<h$ 以上，例如 $h$ 为 club Berkeley，令 $\mathcal J_d$ 只保留逐点固定 $d+1$ 的图。仍对复合封闭。用 $\mathcal J_d$ 重复全部推导，得 $\rho(d)$。选择一张移动它的图 $u$。若其共尾性不大于 $d$，则 $u$ 在该点连续，违背前段封闭与移动性。因此

$$
d<\operatorname{cf}\rho(d)<h.
$$

全部 $\rho_i(d)$ 一起由 $h,d,i$ 定义，故这些严格小于 $\Omega$ 的项在 $\Omega$ 中有共同的严格上界。这一点使用的是[主线第 52 篇](../main/52-countable-cofinality.zh-CN.md)的低描述有界性，不是外部正则性。

若令 $\xi(d)=\rho_1(d)$，则 $\xi(d)$ 对 $d$ 不减。它不能最终恒定且共尾性小于 $h$，因为每个 $d$ 下，第一步的截点都会由某张固定 $d+1$ 的图移动。因此若第一步最终恒定，该截点的共尾性至少为 $h$，并且最后一步必严格低于它。

**余下问题。** 此处 $\mathcal J$ 虽是固定秩段上的全部图，单个成员未必将它作为不变谓词，特别不能用“首个会移动的截点可定义”直接推出它不动。若将 $\mathcal J$ 改成在任意大高度允许延拓的低处图，任意高的可延拓性在较短秩段并不绝对。即使全体检验正确的秩段构成闭无界集，一个指定低处图的可延拓高度也未必与它相交。故这种改法暂时没有消去问题。
