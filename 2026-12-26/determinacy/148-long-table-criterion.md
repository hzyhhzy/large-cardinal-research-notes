# 以一张不能同时选出的长表刻画 $\mathrm{AD}_{\mathbb R}$

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

以下 $S=[\mathbb R]^{\le\omega}$，$\Theta$ 是最小的正序数，实数不能满射到它。$h(X)$ 记 Hartogs 数，即第一个不能单射到 $X$ 的序数。序数长的表指一张集合函数，不将逐项存在视为同时存在。

## 1. 纯 Wadge 刻画

在 ZF 加 AD 加 $\mathrm{DC}_{\mathbb R}$ 中，以下条件等价。

1. $\Theta$ 单射到 $\mathcal P(\mathbb R)$。
2. 有一列用某个序数编号的实数集，Wadge 等级在 $\Theta$ 中共尾。
3. 有一张表 $\langle p_\xi:0<\xi<\Theta\rangle$，每个 $p_\xi:\mathbb R\to\xi$ 都是满射。

第 1 项到第 2 项。若单射像的等级有界，则每个像点都是同一个更高实数集的连续逆像。连续映射有实数码，按其逆像在单射像中的编号给出实数到 $\Theta$ 的满射，矛盾。

第 2 项到第 3 项。设上述共尾列为 $\vec B$，用固定配对在实数上编码二元关系。给定 $0<\xi<\Theta$，取首个指标 $i$，使有某个实数码 $c$ 所给的连续映射 $u_c$，令 $u_c^{-1}(B_i)$ 编码长度至少为 $\xi$ 的预良序。这样的 $i$ 存在，先单独取一份长 $\xi$ 的预良序，再取严格更高的 Wadge 等级即可。**不选**相应的 $c$。直接定义

$$
        p_\xi(c,x)=
        \begin{cases}
          x\text{ 在该预良序中的秩},
                   &\text{当 $c$ 合格且该秩小于 $\xi$},\\
          0,&\text{其他情形}.
        \end{cases}
$$

这是满射，一个成功的 $c$ 就已经给出全部值。将两实数配成一个实数即可。如此构造的整张表只用原来给出的 $\vec B$。

第 3 项到第 1 项。用 $p_\xi$ 所诱导的预良序编码，长度各异使码互异。零指标用空关系。

这三个条件任一成立时，$\Theta$ 必正则。若 $q:\rho\to\Theta$ 共尾，$\rho<\Theta$，可将实数满射到 $\rho$，再在每个被指定的编号 $i$ 上用另一实数输入 $p_{q(i)+1}$。这样实数可满射到 $\Theta$，矛盾。注意这里必须已经有同时给出的满射表。

此外，总有

$$
             \Theta\ \le h(\mathcal P(\mathbb R))\ \le\Theta^+ .
$$

左边由单个长度 $<\Theta$ 的预良序的各初段。右边是因为任一良序排列的互异实数集列，属于同一 Wadge 等级的子列都能由实数满射到，故其序型小于 $\Theta$。把每项送到其等级和在相应子列中的位置，就得到到 $\Theta\times\Theta$ 的单射。故上面三个条件成立时 Hartogs 数恰为 $\Theta^+$，否则恰为 $\Theta$。

## 2. 实数确定性的界

**定理。** 在 ZF 加 $\mathrm{AD}^+$ 下，

$$
 \mathrm{AD}_{\mathbb R}
       \quad\Longleftrightarrow\quad
        h(\mathcal P(\mathbb R))=\Theta
       \quad\Longleftrightarrow\quad
       \text{没有第 1 节第 3 项的满射表}.                             \tag{1}
$$

从左到右不需 $\mathrm{AD}^+$，直接用 [145 第 3 节](145-rank-without-dc.md)。这里逆向使用 Woodin 的定理，见 [Larson，Theorem 11.1 及其前段](https://paulblarson.github.io/Tutorial_AD_plus.pdf#page=26) 和 [Caicedo 等，Remark 2.5](https://paulblarson.github.io/AIM-Pmax-revised.pdf#page=8)。$\mathrm{AD}^+$ 时 Solovay 序列有非零极限长度即给出实数确定性。因此若实数确定性失败，就有 $\Theta=\theta_0$，或 $\Theta=\theta_{\alpha+1}$ 是后继项。前者有共尾于 $\Theta$ 的序数接受 OD 实数满射，后者有某个固定 $A\subseteq\mathbb R$，使共尾多序数接受 $\mathrm{OD}(A)$ 实数满射。按序数定义码的规范良序，为每个 $\xi$ 取首份能满到某个 $\ge\xi$ 的证明函数，再把超出 $\xi$ 的值截到零即可。故第 1 节第 3 项成立。

## 3. 等价的商点表述

若 $S$ 上有正规细可数完备超滤 $\mu$，在 $\omega_1$ 值函数模 $\mu$ 的线序商中，对每个 $\xi<\Theta$ 有唯一一个点使其严格初段序型为 $\xi$。记作 $a^\mu_\xi$。这是 [141 第 1 节](141-real-rank-game.md) 的正规性计算，对任何这样的 $\mu$ 适用。具体地，对单个 $\xi>0$ 取一份实数满射 $p$ 到 $\xi$，则

$$
                         a^\mu_\xi=[s\mapsto\operatorname{otp}(p[s])]_\mu .
$$

零指标用常值零。这里没有假设后面的整个商良基。

若有第 1 节第 3 项的一张表，则上述等式也同时给出一张表

$$
                f:\Theta\times S\to\omega_1,\qquad
                        [f(\xi,\cdot)]_\mu=a^\mu_\xi.              \tag{2}
$$

反过来，只要有 $\Theta$ 行函数，各行在模 $\mu$ 意义下两两不同，就可把其图用实数到 $S,\omega_1$ 的固定满射拉回，得到 $\Theta$ 到 $\mathcal P(\mathbb R)$ 的单射。于是第 1 节的三个条件又与 (2) 等价。这里甚至不要求一开始拿到的各行按序排列。

因此在 ZF 加 $\mathrm{AD}^+$ 下，下列断言恰好等价于 $\mathrm{AD}_{\mathbb R}$。

$$
 \boxed{\quad \exists\mu\text{ 为 $S$ 上正规细可数完备超滤，且不存在表 (2)}.\quad}
$$

前向用 Solovay 测度。反向只用第 1、2 节，无须先证明该假设下所有超滤都相同。在第 1 节条件不成立时，对每一个这样的 $\mu$ 都不存在表 (2)。若要求“对每个 $\mu$ 都不存在表”而不另加存在性，会在没有任何 $\mu$ 的模型里空真，故应保留存在性。下一稿另给不需要假设这类超滤存在的版本。

## 4. 不同索引集合的作用

设 $\mathrm{AD}_{\mathbb R}$，使用 $m$。对任意集合 $Y$ 令 $L(Y)$ 表示“每个 $g:Y\to\Theta$ 都有表 $f:Y\times S\to\omega_1$，使 $[f(y,\cdot)]_m=g(y)$ 对每个 $y$ 成立”。由 [145 第 3 节](145-rank-without-dc.md)，只要 $Y$ 是某个 $\tau\times\mathbb R$ 的满射像，则

$$
                L(Y)\iff\text{不存在 $Y\to\Theta$ 的共尾函数}.
$$

因此下表中的每一行都是在同一个商上作出的检验。

| 要求 | 准确条件 |
|---|---|
| $L(\alpha)$，$\alpha$ 为序数 | $\alpha<\operatorname{cf}\Theta$ |
| $L(\omega)$ | $\operatorname{cf}\Theta>\omega$ |
| $L(\mathbb R)$ | $\Theta$ 正则 |
| $L(\tau\times\mathbb R)$，$\tau>0$ | $\Theta$ 正则且 $\tau<\Theta$ |
| [145](145-rank-without-dc.md) 的二重商截面映射满射 | $\operatorname{cf}\Theta=\omega$ 或 $\Theta$ 正则 |

第四行在正则时对每一行实数输入先取界，再对 $\tau$ 取界。反向只要 $\tau\ge\Theta$ 或 $\Theta$ 奇异就有共尾函数。若另有 $V=L(\mathcal P(\mathbb R))$，则实数确定性下 Solovay 的结果还将第二行与 DC 认同，见 [Larson，§11 末段](https://paulblarson.github.io/Tutorial_AD_plus.pdf#page=26)。

对于一般的 $Y$，不能将一次给定的表的值域有界性随意外推。比如令 $Y$ 为所有 $S\to\omega_1$ 的函数，取 $g(f)=[f]_m$。由 (1) 对应的实数确定性和 145 的首个商定理，它是到 $\Theta$ 的满射，且求值本身就是一份齐全的代表表。
