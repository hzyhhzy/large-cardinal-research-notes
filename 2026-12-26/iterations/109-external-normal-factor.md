# 小超幂中的外部正规测度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用 [108](108-ordinal-hull-intersection.md) 的 $J=E U$、$\mathcal A,\beta,\gamma$。下面把 $E$ 在 $\beta$ 导出的外部正规测度转送到一个只需单个小超滤子形成的模型。讨论的外部是相对这两个源模型而言，滤子作为集合在 $M$ 中。

## 1. 先给种子加一个小坐标

由有界表示选 $\eta<\lambda$、$a<J(\eta)$ 和 $t:\eta\to\gamma+1$，使

$$
                 U(t)(a)=\beta,\qquad J(t)(a)=E(\beta).
$$

确实 $\beta<U(\gamma)$ 时直接将表示函数限制到有界的 $V_\xi$ 并编号，$\beta=U(\gamma)$ 时不能要求 $t$ 取值严格小于 $\gamma$。为两种情形统一，以下一律允许 $t:\eta\to\gamma+1$，等号情形取常值 $\gamma$ 即可。

对 $z=(a,\beta)\in J(\eta\times\gamma)$ 取 108 的 $\sigma:\eta\times\gamma\to\rho$ 和 $c=J(\sigma)(z)$。令 $D=\sigma_*\mu_z$，则 $D$ 也由种子 $c$ 在 $\rho$ 上导出。$D\in V_\lambda$，取传递超幂

$$
           p:M\to T=\operatorname{Ult}(M,D),\qquad
           r:T\to\mathcal A,\qquad r([f]_D)=U(f)(c).
$$

由小域选择和按 $c$ 求值，$r$ 初等，$r p=U$。令 $k'=E r$，则 $k'[T]=H_c$。因 $a\in H_z\cap E[\mathcal A]$，有 $a\in H_c$。故 $E(\beta)=J(t)(a)\in H_c$，即有唯一 $\bar\beta\in T$ 使 $r(\bar\beta)=\beta$。$\bar\beta$ 在 $T$ 中正则，且

$$
               \nu<\bar\beta\le p(\gamma),\qquad
            r[\bar\beta]=H_z\cap\beta=k'[\bar\beta] .             \tag{1}
$$

这里 $p(\nu)=r(\nu)=\nu$ 由 $r p(\nu)=\nu$。上界由 $r p(\gamma)\ge\beta$。中间等式用 $E$ 固定 $\beta$ 以下各点及 108 式 (1)。

## 2. 正规性

取

$$
             W=\{A\in\mathcal P^T(\bar\beta):\beta\in k'(A)\}.
$$

这是一个测量 $T$ 的全部 $\bar\beta$ 子集的非主超滤子，包含所有尾段。若 $f\in T$ 在一个 $W$ 大集上回落，则

$$
            k'(f)(\beta)\in H_z\cap\beta .
$$

关键是 $k'(f)\in H_c\subseteq H_z$，后者虽不初等，仍对在其中的函数和自变量求值封闭。由 (1)，该值为 $k'(\xi)$，$\xi<\bar\beta$。因此 $f$ 模 $W$ 等于常值 $\xi$，即 $W$ 对 $T$ 的函数正规。

$W$ 对 $T$ 中长度小于 $\bar\beta$ 的大集列封闭。若其交不大，最早失败项给出一个取值于较小序数的函数，在某个尾段上回落，违反正规性。这里不要求 $k'$ 逐点固定所有 $\bar\beta$ 以下的序数。

## 3. 外部完备性及小列的成员表

$W\in M$。一种直接的构造是把 $k'$ 在 $T$ 中给定输入的值写成 $J(f)(c)$。求 $A\subseteq\bar\beta$ 的成员判定时，取 $A=[f]_D$，$\bar\beta=[b]_D$，可令 $b$ 值域在 $\gamma+1$ 且 $f(i)\subseteq b(i)$，因为 $\bar\beta\le p(\gamma)$。于是 $J(f)(c)$ 含 $\beta$ 可以在 $M$ 中用 $J$ 对 $\mathcal P(\rho\times\gamma)$ 的限制来检验。这样 $W$ 的定义与代表无关，并只用一个属于 $M$ 的有界参数。

若 $(A_i:i<\lambda)\in T$ 是一列 $\bar\beta$ 的子集，则

$$
                    \{i<\lambda:A_i\in W\}\in T .                  \tag{2}
$$

事实上右边要计算的集合是以下函数的 $W$ 几乎处处常值，

$$
            x\longmapsto\{i<\lambda:x\in A_i\}\quad(x<\bar\beta).
$$

此函数在 $T$，且在 $T$ 中像大小至多 $\lambda$，因为 $p(\lambda)=\lambda$，$p(\nu)=\nu$，可在 $T$ 中用 107 第 1 节的无单射论证。由第 2 节，$W$ 对这份 $T$ 中至多 $\lambda$ 个格子的划分必取一个格子。该格子的常值就是 (2)。同一结论适用于 $\mathcal A$ 上直接由 $E,\beta$ 导出的测度 $W_E$，此时按 $E$ 作用于 $\mathcal P^{\mathcal A}(\beta)$ 计算。这个限制属于 $M$，由 [102 §1](102-high-factor-prefix.md) 及编码引理在 $\mathcal A$ 中给出的满射。

在 $M$ 中任意长 $\lambda$ 的 $T$ 成员列都被 $T$ 中一个大小至多 $\lambda$ 的集合覆盖。用 $\mathrm{AC}_\lambda$ 同时取 $D$ 超幂代表，再对整列施 $p$，在 $p(\lambda)=\lambda$ 个位置、$p(\rho)<\lambda$ 个参数上全部求值即可。对 $\mathcal A$ 用 $U$ 作同一计算，参数域改为 $V_\lambda$。

于是 $M$ 中任意长 $\lambda$ 的 $W$ 成员列都有非空交，$W_E$ 同样如此。先用旧小集合覆盖，筛去非相应序数子集者。由 (2) 在旧模型中留下恰好所有属于滤子的候选者，它们有非空交，甚至交集还是一个旧大集。这里得到了外部对小列的共同下界。

没有证明 $W\in T$、$W_E\in\mathcal A$，也没有给出它们在 $M$ 中测量全部新子集的可数完备延拓。
