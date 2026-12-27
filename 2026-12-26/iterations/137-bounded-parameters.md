# 允许任意有界关系，并把满射界降为严格界

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

延续 [136](136-all-base-common-trace.md) 的 $T\subseteq X$，假设 $I_0(T)=B(T)$。记 $Z$ 为 $V_\lambda$、$T$ 和各成员组成的传递底集，可加有限标记。

## 1. 有界关系参数

给 $\xi<\gamma$ 和任一在 $M$ 中的关系

$$
                         F\subseteq \xi^{<\omega}\times Z^{<\omega},
$$

则 [136 式 (1)、(2)](136-all-base-common-trace.md) 对 $L(Z,F)$ 仍然成立。这里 $F$ 也可带 $\xi$ 为标记，多张关系可用下标合并。特别允许任意 $A\subseteq\xi$ 在 $M$ 中作为附加参数。

事实上 $B(\xi)=I_0(\xi)<\gamma$，等号因 $\xi<\operatorname{crit}d$，严格上界因 $\gamma$ 是 $\kappa$ 个由 $B$ 固定的 $e_i$ 的上确界。又 $B(Z)=I_0(Z)$，而 $q_0$ 逐点固定这个共同底集及 $B(\xi)$ 以下所有序数。因此

$$
                              B(F)=I_0(F).
$$

[104 §3](104-common-constructible-actions.md) 同一反读给出 $L(Z,F)$ 上的 $d$，固定所需整个传递底集及其各成员。另一方面每个 $E_j$ 固定 $I_0(F)$，因 $U_j B=B$ 且 $J_j$ 固定 $I_0$ 的值域。它也逐点固定 $I_0(F)$ 的内容。于是 136 的首次极限正规性、回到原层后的唯一性证明原样成立。

例如不论取多大的 $\xi<\gamma$，均有

$$
           S\cap\gamma\notin L(V_\lambda,T,S\cap\xi).
$$

这比只允许低码参数更强。若 $F$ 是任意外加关系，不能忽略所要求的 $F\in M$。

## 2. 每个底集在原模型中的严格界

在 $M$ 中令 $\theta_Z$ 表示不是 $Z^{<\omega}$ 部分满射像的最小序数，沿用 104 对有限元组的约定。则

$$
                   \theta_T\le\theta_Z<\gamma,\qquad
                       \operatorname{cf}^M\theta_Z>\lambda .      \tag{1}
$$

事实上 104 式 (2) 已有非严格上界。若有 $\lambda$ 个或更少的 $\alpha_i<\theta_Z$ 在 $\theta_Z$ 共尾，在 $M$ 中用 $\mathrm{AC}_\lambda$ 同时选部分满射 $f_i:Z^{<\omega}\rightharpoonup\alpha_i$。下标可放在 $V_\lambda\subseteq Z$ 中，用第一项作下标、其余项作输入便给出到 $\theta_Z$ 的部分满射，矛盾。现在 $\operatorname{cf}^M\gamma=\kappa$，得严格界。

同样地，若 $(T_i:i<\rho)$ 属于 $M$，$\rho<\kappa$，各 $T_i$ 都满足 136 的假设，则它们的并也满足，因为 $J,U$ 逐点固定 $\rho$。所以

$$
             \sup_{i<\rho}\theta_{T_i}<\gamma\qquad(\rho<\kappa).
$$

若 $\rho=\kappa$，必须另检验 $J((T_i))$ 在非原像下标上的各项。逐项可用本身没有给出此检验。
