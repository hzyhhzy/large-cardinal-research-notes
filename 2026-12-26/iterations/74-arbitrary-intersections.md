# 任意对角子模型族的交与选择阈值

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [71](71-diagonal-prikry.md)–[73](73-minimal-height-functions.md)。对非空 $\mathcal F\subseteq\omega^\omega$ 记

$$
       W(\mathcal F)=\bigcap_{d\in\mathcal F}W_d,\qquad
       \mathcal I=\{h\in\omega^\omega:(\forall d\in\mathcal F)\ h\le^* d\}.
$$

若 $\mathcal I$ 无最大元，记 $\mu$ 为它在 $\le^*$ 下的最小无界子族大小，即最小的 $|\mathcal H|$，其中 $\mathcal H\subseteq\mathcal I$ 且在 $\mathcal I$ 中没有共同上界。所有这些实数族与序关系都在共同 $V_\lambda$，所以 $\mu$ 绝对且 $\mu<\kappa_0$。

**定理。** $W(\mathcal F)\models\mathrm{ZF}$。若 $\mathcal I$ 有最大元 $h$，则 $W(\mathcal F)=W_h$。若没有，则

$$
             W(\mathcal F)\models\mathrm{AC}_\theta
                                 \iff \theta<\mu .
                                                                    \tag{1}
$$

若 $\mu>\omega$，还成立可数依赖选择。这里的最大元及上界均按最终支配预序，不要求在具体代表上逐处支配。

## 1. 从任一对角扩张计算同一交

固定 $d_0\in\mathcal F$。由 72，先将 $\mathcal F$ 换成全部有限非空逐点最小值再与 $d_0$ 取最小值，不变更交模型和 $\mathcal I$。以下假定每个 $d\in\mathcal F$ 都逐点满足 $d\le d_0$，且 $\mathcal F$ 对逐点最小值封闭。

在 $W_d$ 中可用 $r_d$ 计算全部 $r_e$，其中 $e\in\mathcal F$ 且 $e\le d$。所有相关强迫、秩段与投影的参数都在 $B_\omega$。在 I1 或 I0 的系统里 $B_\omega=L(R)$ 可由一个集合参数定义。在 I2 全宇宙系统里 $B_\omega$ 和 $W_d$ 满足 ZFC，且 71 给出集合强迫扩张，所以可用 [Fuchs–Hamkins–Reitz，定理 5](https://arxiv.org/pdf/1107.4776#page=2) 的基模型可定义性。因而 $W_d$ 中可定义所有上述 $W_e$，它们的交恰是 $W(\mathcal F)$。同 62 §1 逐个相对化公式，得这个交满足 ZF。最大元情形见 73 式 (3)。

## 2. 无界子族给出选择失败

以下假设无最大元。取在 $\mathcal I$ 中无界的 $\mu$ 长列 $h_\xi$，可令 $h_\xi\le d_0$ 逐点成立，因为每个 $h_\xi$ 只改动有限处。则

$$
                 \langle [r_{h_\xi}]_{=^*}:\xi<\mu\rangle
                                \in W(\mathcal F).
$$

所有有限改动只允许使用 $Y'$ 的成员。事实上在每个 $W_d$ 中，从 $r_d$ 截取每个 $r_{h_\xi}$ 的充分晚部分即可得到整张表，因为 $h_\xi\le^*d$。

若有交中的选择表 $c$，在外部取门槛 $N(\xi)$ 使 $c(\xi)(m)=r_{h_\xi}(m)$ 对 $m\ge N(\xi)$ 成立。$N$ 在共同的 $V_\lambda$ 中。令

$$
            h(m)=\max\big(\{0\}\cup\{h_\xi(m):N(\xi)\le m\}\big).
$$

最大值存在，由 $d_0(m)$ 作界。$r_h$ 可在交内用 $c,N$ 算出，在 $h(m)>0$ 时取达到最大值的第一项的第 $m$ 个值，否则取共同序列 $r_0$ 的该项。由 71，$r_h\in W(\mathcal F)$ 蕴含 $h\in\mathcal I$，但它最终支配每个 $h_\xi$，矛盾。

## 3. 较短的外部列有统一的可良序候选

设 $\theta<\mu$，$B_0$ 中给定一列 $z_\xi\in V_\beta^{W(\mathcal F)}$，$\xi<\theta$。下面证明有一张 $W(\mathcal F)$ 内的表

$$
            a:\theta\times\lambda'\to W(\mathcal F),\qquad
            (\forall\xi<\theta)\ z_\xi\in\operatorname{ran}a(\xi,\cdot).
                                                                    \tag{2}
$$

不要求输入列自身属于交模型。

在 $B_0$ 中为各 $z_\xi$ 取一张 $d_0$ 强迫的旧名 $\tau_\xi$。用 $B_0$ 的 $\lambda$ 选择，旧底模 $B_\omega$ 是 $B_0$ 中可定义的直极限。所有选出的名字同时被 $B_\omega$ 中一个大小至多 $\lambda'$ 的族覆盖。正如 [64 §2](64-intersection-cover.md)，逐个写 $\tau_\xi=i_{0,\omega}(f_\xi)(c_\xi)$，$c_\xi\in Y'$，在 $B_0$ 中同时取这些表示。把函数表整列送到直极限后对全部种子求值即可。因 $\theta<\kappa_0$，表的下标不变。对旧族只保留合法的旧名。

对每个实际 $\tau_\xi$ 用 73 的必要性得到 $h_\xi\in\mathcal I$。故有单个 $h\in\mathcal I$ 最终支配它们，可令 $h\le d_0$。整列 $r_h$ 在交内。

为上述旧族中的每个名字同时作 73 的等价类和转移表。所需选择总数仍至多 $\lambda'$，在 $B_\omega$ 中可行。在交内枚举如下候选。

* 一个旧族中的名字 $\tau$，一个有限起始位置 $m_0$，一个该位置的前缀等价类。
* 从给定位置和类出发，以 $r_h$ 逐步转移。若第 $m$ 步当前类所需高度为 $j\le h(m)$，就把 $r_h(m)$ 限于 $Y_j$ 后代入 73 式 (5)。若超过此界就判为失败。

候选的全部编号可由 $\lambda'$ 枚举。对每个实际 $\tau_\xi$，取充分晚的起点和真正的起始类，则 73 式 (6) 保证以后的类序列全部正确。虽然没有同时选定这些实际下标，候选族已经在交内。

## 4. 在有向尾部稳定地解码

给定一个未失败的候选 $c$，对每个 $d\in\mathcal F$，按 72 §4 在 $W_d$ 里解出一个集合 $z_c^d$。具体地，取旧的 $d$ 强迫名字集，足以枚举 $V_\beta^{W_d}$。用实际 $r_d$ 的前缀和候选给出的类序列，在 $d_0$ 的尾强迫中检验成员关系是否有纯条件支持，收集所有回答最终为肯定的名字值。此检验用的是 $d_0$ 到 $d$ 的逐点投影。71 对坏输入的补值不影响对实际列的求值。72 的论证保证，对每个真正的候选，

$$
                      (\forall d\in\mathcal F)\quad z_c^d=z_\xi ,
$$

因为 $z_\xi$ 的所有成员都在每个 $W_d$ 里。

一般候选给出的结果未必一致。若存在 $d\in\mathcal F$ 使 $z_c^e$ 对一切 $e\in\mathcal F$、$e\le d$ 同值，就取此稳定值。否则填空集，失败候选也填空集。这个规则得到的整张表属于每个 $W_f$。事实上 $W_f$ 能统一计算 $e\le f$ 的所有 $z_c^e$，并在这一尾部上检查是否最终同值。全局稳定时，用 $d$ 与 $f$ 的逐点最小值即知限制后也稳定。反向，一个限制尾部已经是全局的一个尾部。各模型得到同一张表。

于是 (2) 成立，甚至各行可用同一个候选集合。注意本段没有把整个 $z_c^d$ 的多参数表放进交内，只把稳定值表放进交内。

## 5. 选择与可数依赖选择

给定交内 $\theta$ 长非空集合列，在 $B_0$ 选成员，再用 (2) 逐行取第一个成功者。得到 (1)。若 $\mu>\omega$，对任一交内处处可延续的二元关系，先在 $B_0$ 取一条给定起点的可数链。用 (2) 得到交内候选表，沿 [69 §3](69-choice-threshold.md) 的良序树论证从表中取出一条内部链，即得可数依赖选择。
