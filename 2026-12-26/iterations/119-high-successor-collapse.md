# 高临界点是两边同一基数的不同后继

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [117](117-regular-break-index.md)。对 $\theta$ 取该文的小超幂界

$$
    b_\theta=\sup\{R^{T_D}(\theta): D\in V_\lambda
          \text{ 是小域可数完备超滤子},\ p_D(\theta)>\theta\},
               \qquad c_\theta=|b_\theta|^M.
$$

按 117，$\theta$ 只由 $M,\lambda,\kappa$ 决定，这里的两个序数也一样。用 112 的 $\beta=\operatorname{crit} E$，$R(\theta)=E(\beta)=r_\theta$。

**定理。**

$$
   \sup_{\xi<\theta}r_\xi < b_\theta<\beta,\qquad
      c_\theta=|\beta|^M,\qquad
      \beta=(c_\theta^+)^{\mathcal A}
                 <(c_\theta^+)^M=r_\theta .                    \tag{1}
$$

特别 $\beta$ 在 $M$ 中不是基数。首个正则表分歧也是首个基数分歧。这里“不是基数”比 112 的不正则更强。

## 1. 每个小超幂都受同一严格上界控制

由 117，对每个涉及的 $D$，两边给出相同的 $R^{T_D}(\theta)<\beta$，并且对 $p_D(\theta)>\theta$ 的检验也相同。因 $V_\lambda$ 一致，

$$
                         b_\theta^{\mathcal A}=b_\theta .
$$

小超滤子的全体可用 $\lambda$ 枚举，$\operatorname{cf}^M\beta>\lambda$，故 $b_\theta<\beta$。下界由 [115 式 (1)](115-one-fine-ultrapower.md)。特别 $b_\theta$ 无限且大于 $\lambda$。又 $\mathcal A$ 与 $M$ 在 $\beta$ 以下对序数是否为基数完全一致，由 $E$ 逐点固定这段。因此 $c_\theta^{\mathcal A}=c_\theta$。

## 2. 只用序数商，不同时选择代表

固定 $a=J[\theta]\in V_\lambda$。对每个 $z\in V_\lambda$，在包含 $(a,z)$ 的合适小秩段的原像上用种子 $(a,z)$ 由 $J$ 导出 $D_z$，例如用最小的 $\eta<\lambda$ 使 $(a,z)\in V_{J(\eta)}$，取域 $V_\eta$。有

$$
             p_z:M\to T_z,\qquad h_z:T_z\to\mathcal A,\qquad
                   h_z([f])=U(f)(a,z),\quad h_zp_z=U .
$$

$D_z$ 可只由 $i_0$ 在低端算出。由 [115 §1](115-one-fine-ultrapower.md)，$h_z$ 的值域含 $a$ 与每个 $J(\xi)$，$\xi<\theta$，故 $h_z$ 固定至 $\theta$，并有 $p_z(\kappa)>\theta$。因此

$$
   h_z(R^{T_z}(\theta))=a_\theta=\beta,\qquad
                 R^{T_z}(\theta)\le b_\theta .
$$

每个 $y<\beta$ 有表示 $y=U(f)(z)$，这同样可以写成 $h_z$ 在某个序数上的值，用投影忽略第一个坐标即可。其原像当然小于 $R^{T_z}(\theta)$。故

$$
               \beta=\bigcup_{z\in V_\lambda}
                      h_z[R^{T_z}(\theta)] .                     \tag{2}
$$

这些限制在 $M$ 中统一定义。小超幂的传递坍缩、$U$ 以及按代表求值均可由 $i_0$ 和所列种子统一计算。对单个商序数取任意代表，求值结果唯一，无须给整个商选择一列代表。必要时，可只取由 $R|\theta$ 和代表 $[\xi\mapsto u(\xi)]=\theta$ 给出的积以下的函数，后者的定义域有界，求值公式有统一集合界。

由 (2) 得 $\beta$ 是 $V_\lambda\times b_\theta$ 的部分满射像。后者可良序，基数为 $c_\theta$，故 $|\beta|^M\le c_\theta$。反向由 $b_\theta<\beta$。

## 3. 后继

由第 2 节，$c_\theta$ 是 $M$ 中在 $\beta$ 以下的最大基数。第 1 节的一致性使它在 $\mathcal A$ 中也是如此。$\beta$ 在 $\mathcal A$ 正则，遂有 $\beta=(c_\theta^+)^{\mathcal A}$。沿 $E$ 取像，$E(c_\theta)=c_\theta$，得 $r_\theta=(c_\theta^+)^M$。这证明 (1)。

特别 $M$ 在 $r_\theta$ 有正规测度 $E(W_E)$，由 [111](111-internal-high-measures.md)，且 $r_\theta$ 是后继基数。整个计算在无全选择的模型中，未用“可测基数必为极限基数”。
