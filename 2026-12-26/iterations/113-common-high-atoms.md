# 两种 club 商及首次极限的共同高共尾度部分

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用 [111](111-internal-high-measures.md)、[112](112-high-regular-index.md) 的记号。$R$ 在 $M$ 中递增枚举大于 $\lambda$ 的所有正则基数，$R^P$ 在 $P$ 中改用大于 $\lambda_*$ 的正则基数，$R(0)=R^P(0)=\nu$。

## 1. 固定共尾度和合并的代价

对任意正则 $\lambda<\eta<\Theta$ 及无限正则 $\tau<\eta$，都有

$$
       \mathcal P(S^\eta_\tau)/\mathrm{NS}_\eta
                  \text{ 是大小小于 }\lambda\text{ 的原子代数} .
                                                                  \tag{1}
$$

事实上取 $J_n$ 固定 $\eta,\tau$ 两个序数。则 $J_n$ 在每个 $S^\eta_\tau$ 的点连续，按共尾序列计算即可。由 $J_n|\eta\in M$，在一个 club 上这些点都被逐点固定，故直接用 111 第 1 节的商论证。

若 $\eta=R(\xi)$ 且 $\xi<\nu$，则整个 $\mathcal P(\eta)/\mathrm{NS}_\eta$ 同构于 $\mathcal P(\lambda)$。这里 $\eta<\Theta$，由 $\Theta$ 是正则的正则基数极限。事实上允许的无限正则共尾度只有 $\lambda$ 多个，低于 $\lambda$ 的部分已给出 $\lambda$ 个。用 $\mathrm{AC}_\lambda$ 对每层同时选原子代表表，全部合并共 $\lambda$ 个。因为 $\eta$ 正则且大于 $\lambda$，$\mathrm{NS}_\eta$ 对这些并封闭，故任一正集在某层为正，而各层原子不再分裂。由代表并给出幂集同构。这里把 $0$ 和后继序数丢掉不影响商。未断言每个原子测度都正规。

合并与 111 不能互相替代。111 使 $\eta<\beta_\infty$ 的**全部**大共尾度层一同受同一张移位控制，给出了该部分原子数严格小于 $\lambda$，且推出这种共尾度的个数严格小于 $\lambda$。

## 2. 首次极限在第一段正则基数上

取 $\xi<\lambda$，$\eta=R(\xi)$。则

$$
               R^P(\xi)=\eta,\qquad
        S=\{\delta<\eta:\operatorname{cf}^M\delta>\lambda\}
              =\{\delta<\eta:\operatorname{cf}^P\delta>\lambda_*\}.
                                                                  \tag{2}
$$

第一式由 [极限模型 20](../limit-models/20-regularity-recovery.md) 得到。$M$ 中大于 $\lambda$ 的正则都在 $P$ 正则且大于 $\lambda_*$，因为 $\lambda_*<\nu$。而 $R^P(\xi)$ 在 $\xi<\lambda$ 时被 $k$ 固定，故仍正则。由归纳或严格递增枚举的唯一性，首段相同。若 $\operatorname{cf}^P\delta>\lambda_*$，这个共尾度在前述共同正则段，故在 $M$ 中不变。若不大于 $\lambda_*$，在 $M$ 中则至多 $\lambda$，这给第二式。

## 3. 大共尾度层的商在各个稀疏模型中相同

保持第 2 节的 $\eta,S$。若 $W=G$ 或 $W=M_A$，其中 $A$ 是任意无限子列下标集，则包含映射给出布尔代数同构

$$
      \mathcal P^P(S)/\mathrm{NS}^P_\eta
         \ \simeq\ \mathcal P^W(S)/\mathrm{NS}^W_\eta
         \ \simeq\ \mathcal P^M(S)/\mathrm{NS}^M_\eta .           \tag{3}
$$

取 $n$ 充分大使 $\xi<\kappa_n$，且 $M$ 中这个商有大小小于 $\kappa_n$ 的全体原子代表表 $(C_i:i<\rho)$，这是 111 和 112 所给。再要求 $\eta<\beta_n$。有 $I_n(\eta)=\eta$，由 (2) 以及 $I_n(\xi)=\xi$。于是 $l_n(\eta)=\eta$ 且 $I_n|\eta=l_n|\eta\in M$，因为 $I_n=q_n l_n$，$\operatorname{crit}q_n=\beta_n$。这张图在 $S$ 的所有点连续，理由同 111，把低参数域的目标换成 $Y$。故对于每个 $A\in M$、$A\subseteq S$，

$$
                     I_n(A)={}_{\mathrm{NS}^M_\eta} A.            \tag{4}
$$

由初等性 $I_n(C_i)$，$i<\rho$，是 $P$ 的全部原子代表。由 (4) 它们在 $M$ 仍是全部原子代表。这就证明了两个端点的包含同构。

对于一般中间模型，**仅由两端点同构不能断言** (3) 中第二个映射是单射。若 $W=G$，因其与 $P$ 对 $\mathcal P(X_*)$ 一致，故 $\mathcal P(\eta)$ 及 club 同一。若 $W=M_A$ 为无限子列模型，则在 $M_A$ 内用相应的首次极限、同一目标 $P$，重复 (4) 及原子表的证明即可。此时 $R,S$ 的一致性由 ad 20 保证。两个端点同构经消去 $P\to M_A$ 的同构，得 $M_A\to M$ 也是同构。

对这些模型中 (2) 的同一个 $S$，任一 $P$ 中的原子测度都相应延拓为 $M_A$ 和 $M$ 的同一原子测度，靠旧代表给出。这里使用的就是包含映射，未对小共尾度和大共尾度以外的其他旧集合声称同样的结论。
