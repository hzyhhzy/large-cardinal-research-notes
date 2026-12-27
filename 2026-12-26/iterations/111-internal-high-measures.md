# 大共尾度上的 club 商与高因子正规测度的内化

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [106](106-high-critical-sequence.md)、[109](109-external-normal-factor.md)。记

$$
   \beta_\infty=\sup_n\beta_n\le\delta_*<\Theta,\qquad
   S_\eta=\{\xi<\eta:\operatorname{cf}\xi>\lambda\}.
$$

在各模型中都用其自身的共尾度。取 $M$ 中正则的 $\eta$，$\nu<\eta<\beta_\infty$。则

$$
       \mathcal P(S_\eta)/\mathrm{NS}_\eta
       \text{ 在 }M\text{ 中可良序，大小严格小于 }\lambda，
       \text{且是原子的。}                                     \tag{1}
$$

这里把 [乙 03](../cross-checks/i0/03-simultaneous-partitions.md) 的固定点论证用于大共尾度。关键差别是要先保证移位在这一段没有不连续点落在所取的共尾度上。

## 1. 何处可以用大共尾度

取 $n$ 使 $\eta<\beta_n$ 且 $J_n(\eta)=\eta$。后者由有限移位对单个序数的最终稳定性。由 $E_n U_n=J_n$，两因子在序数上不降，所以 $U_n(\eta)=\eta$。由 $\operatorname{crit} E_n=\beta_n$，

$$
                          J_n|\eta=U_n|\eta\in M .
$$

若 $\xi\in S_\eta$，则 $U_n(\xi)=\sup U_n[\xi]$。事实上任意 $U_n(\xi)$ 以下的序数都可写为 $U_n(f)(b)$，其中 $f:V_\lambda\to\xi$，$b\in V_\lambda$。$f$ 值域有界，故该序数严格低于某个 $U_n(\zeta)$，$\zeta<\xi$。

因此 $S_\eta$ 与上述序数图极限闭点 club 的交由 $J_n$ 逐点固定。$J_n$ 固定 $\eta,\lambda$ 以及整个商 $Q$，并且对于每个 $A\subseteq S_\eta$ 都有 $J_n(A)={}_{\mathrm{NS}}A$，故 $Q$ 的每个成员也被固定。若有单射 $f:\kappa_n\to Q$，$b=J_n(f)(\kappa_n)$ 被固定，由初等性有 $b=f(\xi)$，$\xi<\kappa_n$，再施 $J_n$ 与单射矛盾。由 $\mathrm{DC}_\lambda$，存在长度小于 $\kappa_n$ 的枚举穷尽 $Q$，否则可取长度 $\kappa_n$ 的无重复列。

取每个类的一个代表。它们按成员关系分成的格子数小于 $\kappa_n$，由 $\kappa_n$ 强不可达。因为 $\lambda$ 选择和 $\eta$ 正则，每个 $\lambda$ 长零集族的并仍为零，故每个正代表包含某个正格子。这样的格子已决定所有代表，所以给出原子。事实上全部零格子的并为零，故商就是原子集的幂集。这证得 (1)，且所给大小界对每个满足本节开头条件的 $n$ 都成立。

## 2. 两个外测度已经在各自的旧模型中

取 109 的 $E=E_0$，$\mathcal A=\mathcal A_0$，$\beta=\beta_0$，以及 $r:T\to\mathcal A$，$r(\bar\beta)=\beta$。由 106，

$$
              \beta<E(\beta)\le\beta_1<\beta_\infty.
$$

而 $E(\beta)$ 在 $M$ 正则，因为 $\beta$ 在 $\mathcal A$ 正则。因此 (1) 适用于 $E(\beta)$。沿 $E$ 反映，$\mathcal A$ 中的 $\beta$ 也有 (1) 的性质。再沿 $r$ 反映，$T$ 中的 $\bar\beta$ 有同一性质。两张图都固定 $\lambda$。

由 109 的定义，

$$
     W_E=\{A\in\mathcal P^{\mathcal A}(\beta):\beta\in E(A)\},
     \qquad W=\{A\in\mathcal P^T(\bar\beta):\beta\in E r(A)\}.
$$

$W_E$ 包含所有旧 club，因为 $E$ 逐点固定 $\beta$ 以下的序数。又 $\operatorname{cf}^M\beta>\lambda$，所以 $S_\beta^{\mathcal A}\in W_E$。对于 $W$，109 的正规性保证它含所有 $T$ 中的 club。具体地，若某个 club 的补集大，则在补集上取以下 club 点的上确界，是回落且在每个尾段上最终超过任何给定常值的旧函数，矛盾。$S_{\bar\beta}^T\in W$ 也由同一个共尾度检验。

两个滤子对各自模型中 $\lambda$ 长的大集列封闭。因而在上述各自的商上必取一个原子。旧的原子代表与旧 club 滤子已经完全决定该滤子，从而

$$
                    W_E\in\mathcal A,\qquad W\in T .              \tag{2}
$$

特别它们是真正的内部正规测度。还有 $r(W)=W_E$。确实取 $W$ 集中于的 $T$ 中原子代表 $C$，则 $r(C)\in W_E$ 由定义，且 $r(C)$ 仍是相应商的原子代表。两测度都由这个代表唯一决定。

这没有用 [110](110-filter-extension.md) 中的延拓，也不需要为 $\bar\beta$ 个序数同时选取小超幂代表。

## 3. 从小超幂取回积分

取 $b:\rho\to\gamma+1$ 使 $[b]_D=\bar\beta$，取 $(W_i:i<\rho)$ 使 $[i\mapsto W_i]_D=W$。在 $D$ 几乎处处，$b(i)$ 是大于 $\nu$ 的正则基数，且 $W_i$ 是在 $b(i)$ 上由大共尾度 club 商的一个原子给出的正规测度。余处可将 $b(i)$ 改为 $1$ 且配主超滤子。此处使用的 Łoś 只限于 $D$ 的小域。

记 $z=(a,\beta)$，$c=J(\sigma)(z)$，如 109。则在 $\rho\times\gamma$ 上有

$$
             \mu_{(c,\beta)}=\sum_{i<\rho}^{D} W_i .                \tag{3}
$$

右边先把 $W_i$ 视为集中于 $b(i)$ 的 $\gamma$ 上超滤子。确实给定 $A\subseteq\rho\times\gamma$，以 $A_i$ 表截面，

$$
  \beta\in J(A)_c\iff
      [i\mapsto A_i\cap b(i)]_D\in W\iff
                      \{i:A_i\cap b(i)\in W_i\}\in D.
$$

首个等价使用 $E r(\bar\beta)=E(\beta)>\beta$。又 $a$ 在 $H_c$ 内，故 $a=J(g)(c)$，$g:\rho\to\eta$ 可按原域补值。于是 (3) 沿 $(i,x)\mapsto(g(i),x)$ 推到 $\mu_z$，反向由 $(u,x)\mapsto(\sigma(u,x),x)$ 给出。两个函数相继作用在相应大集上互逆，得到 109 所取原测度的明确分解。
