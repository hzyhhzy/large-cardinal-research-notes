# 95　旧上界以下，每个允许阶段各有共尾多的首次延长秩

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用[93](93-a-long-chain-with-one-external-cardinality.zh-CN.md) 的 $W_\gamma=N_{\omega\cdot\gamma}$，$L_\gamma=K_a^{W_\gamma}$，$K=L_0$。另采用[94](94-a-second-comparison-and-exact-traces-through-limits.zh-CN.md) 的比较 T，写

$$
              S_{\xi\eta}=T_{\omega\cdot\xi,\,\omega\cdot\eta}.
$$

固定任意 $\tau<a$，最后观察的模型为 $W_\tau$。对其中 a 上的正规测度 E，令

$$
    h(E)=\min\{\xi\le\tau:E\text{ 是 }W_\xi\text{ 内某张正规测度的限制}\}.
$$

由 94，能延长到的下标恰为 $[h(E),\tau]$ 中的全部下标，且在每个可行阶段延长唯一。

**定理。** 对每个 $\xi\le\tau$，

$$
\boxed{\quad \sup\{\rho^{W_\tau}(E):\rho^{W_\tau}(E)<K,\ h(E)=\xi\}=K .\quad}
\tag{1}
$$

并且这些秩在 K 内各有序型 K。尤其在同一个旧上界以下，任意多层的区别都能在单张正规测度的秩上读出。

## 一　固定上界下的比较

若 $\mu>a$ 在 $N_\xi$ 中不可数正则，则

$$
                        T_{\xi\eta}(\mu)=\mu\qquad(\eta<a).
\tag{2}
$$

这里 $\eta\ge\xi$。对极限层 $\lambda$ 证明即可。在 $N_\xi$ 中，取充分晚的 $\gamma<\lambda$，使 $\mu$ 在 $\gamma$ 起至 $\lambda$ 以前的搬运中一直固定。存在性由 94 第三节对单个序数的论证，对 $\mu$ 本身不需低于 a。此后 $\mu$ 在每个较晚模型仍正则。若 $\beta<\mu$，它在余下各层的像都小于 $\mu$，而且在 $N_\xi$ 中有共同的严格上界，因为 $\lambda<a<\mu$。于是同 93 式 (2) 的前驱编号，$i_{\gamma\lambda}(\mu)=\mu$。按 94 式 (1) 得 (2)。

由[早期稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)，K 是外部不可数正则基数的极限。这些基数在所有模型中仍正则。因此

$$
              S_{\xi\eta}[K]\subseteq K,\qquad
              \sup S_{\xi\eta}[K]=K .
\tag{3}
$$

第二式只用严格递增映射不降低任何序数。同理 $S_{\xi\eta}[L_\xi]$ 在 $L_\xi$ 内共尾，后面不把它当成在 $L_\eta$ 共尾。

## 二　每个新的极限层都有共同遗漏的序数

若 $\lambda<a$ 为非零极限，则

$$
                  c_\lambda\notin
                  \bigcup_{\gamma<\lambda}\operatorname{ran}T_{\gamma\lambda}.
\tag{4}
$$

否则写 $c_\lambda=T_{\gamma\lambda}(\beta)$。令 $\beta_\pi=T_{\gamma\pi}(\beta)$。充分靠近 $\lambda$ 时，

$$
                  i_{\pi\lambda}(\beta_\pi)=c_\lambda
                                               =i_{\pi\lambda}(c_\pi),
$$

所以 $\beta_\pi=c_\pi$。但相邻两层中左边的原像 $\beta_{\pi+1}=\beta_\pi$，而 $c_{\pi+1}>c_\pi$。矛盾。这项论证对极限下标的极限也成立。

对任意 $0<\xi\le\tau$，写 $\lambda=\omega\cdot\xi$。若 $\beta<K$，记

$$
                    b_\xi(\beta)=S_{0\xi}(\beta)+c_\lambda<K .
$$

由 94 的复合性，$S_{0\xi}(\beta)$ 在每个 $S_{\gamma\xi}$ 的值域中。若 $b_\xi(\beta)$ 也在某一此前值域中，唯一的左减法和 94 式 (4) 将给出 $c_\lambda$ 在该值域中。这违反 (4)。下标为零时令 $b_0(\beta)=\beta$。

故对所有 $\xi\le\tau$，

$$
          S_{\xi\tau}(b_\xi(\beta))\in S_{\xi\tau}[K],\qquad
          S_{\xi\tau}(b_\xi(\beta))\notin
               \bigcup_{\gamma<\xi} S_{\gamma\tau}[L_\gamma].
\tag{5}
$$

第二式用单射性及复合性，包括此前上界已经提高后的全部允许输入。

## 三　换成真实正规测度的秩

和[92 第四节](92-exact-extension-ranks-and-their-gaps.zh-CN.md) 相同，取 $r_\xi:L_\xi\to R_\xi$ 为 $W_\xi$ 内正规测度秩集的递增枚举。可以统一再要求各测度集中在相应模型的不可数正则基数上。采用 92 中的取样范围，$R_0$ 的序型为 K，其余各层由初等性得到。由 94 式 (4) 的带参可定义性，

$$
        S_{\xi\eta}(r_\xi(\alpha))=r_\eta(S_{\xi\eta}(\alpha)).
\tag{6}
$$

这里仅对序数应用 S，因为 $r_\xi$ 的定义只需 a。另有 $r_\eta[K]\subseteq K$，用 (6) 的 $\xi=0$ 情形及 (3) 即知。

于是

$$
                   r_\tau(S_{\xi\tau}(b_\xi(\beta)))<K
\tag{7}
$$

是 $W_\tau$ 中某张正规测度的秩。它属于 $S_{\xi\tau}[L_\xi]$，且不属于任何更早的 $S_{\gamma\tau}[L_\gamma]$。否则用 $r_\tau$ 的可定义逆映射和 94 式 (4)，违反 (5)。由 94 第四节，具有该秩的任意一张正规测度都满足 $h(E)=\xi$。

式 (7) 的值在 K 内共尾。为保证严格递增，须防止右加同一序数使不同项合并。取 $\beta=(a\cdot2)\cdot\gamma$，$\gamma<K$。它们仍在 K 内，且 $S_{0\xi}$ 保持 a 与序数乘法，而 $c_\lambda<a$。因此加法不致合并不同项。这给出 K 长的严格递增序列，证明 (1) 及序型断言。此处只同时列举不同秩，不选择一串实现各秩的测度。
