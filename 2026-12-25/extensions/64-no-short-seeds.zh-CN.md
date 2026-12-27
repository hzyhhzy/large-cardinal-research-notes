# 64　不能用少于 $\delta$ 个序数种子恢复低处全部信息

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这是[第 63 篇](63-residual-jump.zh-CN.md)的加强。取 $\delta$ 为 Berkeley 基数，$\lambda,L$ 封闭，$\delta<\lambda<L$，$e:V_{\lambda+1}\to V_{L+1}$ 初等，$e(\lambda)=L,\ e(\delta)=\delta$。允许给一个被 $e$ 固定的参数 $a\in V_\lambda$。取序数集合 $B\subseteq L$，$\operatorname{otp}(B)<\delta$。

## 64.1　一整套种子同时保护

一次取 $B\cup\{\lambda\}$ 中所有序数为初始种子。对每个种子 $\beta$ 递归取 $\beta\mapsto\rho_\lambda(D_\beta)$ 的全部有限次迭代值，连同相应的超滤 $D_\xi$。令 $\gamma<\delta$ 大于原来种子集的序型和任意一个事先给出的 $\alpha<\delta$。若 $\delta$ 是极限基数或极限序数，有限加大这个界没有问题。

在足够高处用一次 Berkeley，取临界点在 $(\gamma,\delta)$ 的自图，固定 $\lambda,\delta,a$ 和上述按原始下标与自然数编号的整个阵列。下标逐点不动，故每个超滤均不动。由反对角着色，[第 63 篇](63-residual-jump.zh-CN.md)里的 $Z$ 加上“临界点高于 $\gamma$”和“对阵列里每个超滤都满足不动点条件”仍非空。

在新 $Z$ 中取临界点 $k$ 最小的 $t$，置 $p=e(t)$。它固定所有种子及其迭代值，故固定各个超滤。因 $\operatorname{crit}(p)=e(k)>\gamma$，也固定整张阵列及 $Z$。于是

$$
\gamma<k<\delta,\qquad p(k)=k,\qquad p(e(k))>e(k).
$$

所以 $e\restriction\delta$ 不能在 $V_L$ 中由 $\delta,\lambda,a$、$B$ 的保序枚举和保护阵列唯一定义。把 $B$ 换成任何一列长度小于 $\delta$ 的序数也一样，只须一开始用该列的下标直接编号。

尤其，低处的保序映射不属于由上述固定参数和少于 $\delta$ 个序数参数在 $V_L$ 里一阶定义的那些函数。

## 64.2　所有有限元组一起使用也有缺口

定义

$$
S_B=\{e(f)(\vec\beta): n<\omega,\ \vec\beta\in B^n,\
f:\lambda^n\to\delta\}.
$$

每个函数用有限元输入与输出编码为 $V_\lambda$ 的子集，故 $e$ 对它有定义。这里 $\lambda^n$ 表示笛卡尔幂。则

$$
\boxed{S_B\ne\delta.}
$$

取 ZF 中按元组长度、最大坐标、其余坐标等给出的典范有限元组编码。为确保编码值总小于同一无限基数，可先按最大坐标，再按长度和有限字典序排序，取该良序中位置。空元组单列。对无限初始序数 $\lambda$，任何固定最大坐标以下的初段基数都小于 $\lambda$，同样适用于 $L$。这些编码在 $V_\lambda,V_L$ 中用同一个公式给出。把 $B$ 的所有有限元组编码并加入种子表，所需下标仍可用一个小于 $\delta$ 的序数，因为 $\delta$ 是不可数基数，$B$ 可良序。

于是 64.1 的 $p$ 固定每个有限投影超滤

$$
D_{\vec\beta}=\{A\subseteq\lambda^n:\vec\beta\in e(A)\}.
$$

事实上把 $A$ 取编码像，正可在对应序数超滤里判定。$p$ 也固定这些超滤按原下标组成的表。

给 $\alpha<\delta$，在 $V_L$ 内只凭 $\alpha,\lambda$ 和该表能算出

$$
d_B(\alpha)=\operatorname{otp}(S_B\cap e(\alpha)).
$$

做法是用所有形式项 $(\vec\beta,f)$，其中 $f:\lambda^n\to\alpha$。两项的值比较只需把两个坐标元组拼起来，检验两个函数大小比较成立的集合是否属于该拼接元组的投影超滤。所得预良序的商恰对应所要的初段。若一项取值小于 $e(\alpha)$，把原函数在不合格点改填零即可得到值域在 $\alpha$ 内的代表。$\alpha=0$ 时单独取空序。

若 $S_B=\delta$，则 $d_B(\alpha)=e(\alpha)$ 对每个 $\alpha<\delta$ 成立，与 64.1 矛盾。进一步，对任意 $\alpha_0<\delta$，可取 $k>\alpha_0$ 使 $d_B(k)<e(k)$。

## 64.3　为什么没有直接得到矛盾

若允许 $B=\delta$，光用一个坐标和恒等函数已经有 $S_B=\delta$。但此时 64.1 不能找到临界点低于 $\delta$ 又高于所有下标的图。不能把这个临界长度从“小于”改成“不超过”。

在[第 61 篇](61-discontinuity.zh-CN.md)和[第 62 篇](62-free-high-jump.zh-CN.md)下可使用本篇，因为有相应的内外 club Berkeley 和高跳跃图。取得 $a$ 不动只需在低处谓词中加入单点标签。
