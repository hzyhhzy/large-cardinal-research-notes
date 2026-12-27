# 两个首次极限基底若可比较

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [主稿 30](../main/30-ordinal-support.md) 的设定。$N=M[J]$，$u\in N$ 是作用在原 $H=L_\theta(X)$ 上的见证，以下用同一字母指其 proper 延拓。设

$$
                     u(X_*)=X_*,\qquad u(k|\theta)=k|\theta .
$$

原迭代有 $I=I_0,\ P=L(X_*),\ G=P[k]$，记 $s=\widehat I_{\omega,\omega+\omega}$。对 $u$ 作同样计算，记

$$
  e=I_0^u,\quad \delta=e(\lambda),\quad B_u=e(X),\quad
  P_u=L(B_u),\quad G_u=P_u[k_u],\qquad s_u=\widehat I^u_{\omega,\omega+\omega}.
$$

两边的 $M,\lambda,\theta$ 相同。$u$ 的 proper 部分在 $H$ 上与给定见证一致。

## 1　包含和高度

有

$$
         G\subseteq G_u\subseteq M,\qquad
         \delta\le\lambda_*,\qquad P\subseteq P_u .
$$

第一项只要下列稳定性检验。由于 $X_*,k|\theta$ 被 $u$ 固定，它们被所有有限移位 $u_n$ 固定。对 $X_*$ 的成员，未由固定集合本身直接推出最终逐点固定。这里还需核对 $X_*$ 在 $G_u$ 中的可用性。以下将 **$G\subseteq G_u$ 作为假设**，与所问的两个基底可比较情形一致。后文的推导都明确使用这一假设。

由 [主稿 30 式 (4)](../main/30-ordinal-support.md) 取所有下标，及 [iterations 14 式 (2)](../iterations/14-shifted-nonreflection.md) 对 $u$ 的版本，得

$$
                     I[\theta]\subseteq\operatorname{Fix}(u)\cap\theta
                                  =e[\theta].
$$

故 $e\le I$ 在 $\theta$ 以下逐点成立，特别有 $\delta\le\lambda_*$。

两个首次极限模型中相应的临界列极限的后继基数都是原来的 $\tau=(\lambda^+)^M$。理由是每个 $\alpha<I(\tau)$ 在 $P$ 中大小至多 $\lambda_*$，而 $M$ 中 $\lambda_*$ 由 $\lambda$ 满射，直接用有限阶段低秩图列；同理用于 $e$。故 $I(\tau)=e(\tau)=\tau$。于是 $G_u$ 计算 $|\lambda_*|=\delta$。在 $G$ 中 $W=V_{\lambda_*}^P$ 可由 $\lambda_*$ 良序，见 [19 §1](19-collapse-tower.md)。将此良序移入 $G_u$，传递集 $W$ 的隶属关系可在 $\delta$ 上编码，故 $W$ 连同到它的一个双射属于 $P_u$。这里用 $P_u,G_u$ 在 $V_{\delta+2}$ 上相同。沿该双射，$X_*\subseteq\mathcal P(W)$ 可由 $\mathcal P(\delta)$ 的子集编码，故 $X_*\in P_u$，即 $P\subseteq P_u$。

## 2　正则表给出的共同参数和序数分解

由 [20](20-regularity-recovery.md)，以同一 $\mathcal R=\operatorname{Reg}^M\cap\theta$ 作参数，得到

$$
                 G=L(X_*,\mathcal R),\qquad
                 G_u=L(B_u,\mathcal R).
$$

故 $G_u$ 由 $G$ 加上 $B_u$ 生成。若 $B_u\in G$，立即 $G_u=G$。反过来相等时 $B_u$ 当然在 $G$。

对每个所涉模型 $T$ 记 $r_T$ 为 $\theta$ 以下无限正则基数的递增枚举，定义域 $\theta$。因 $P,G$ 有相同的表，$P_u,G_u$ 也一样，定义

$$
                       d=r_G^{-1}\circ r_{G_u}\in P_u .
$$

有 $r_{G_u}[\theta]\subseteq r_G[\theta]$，故 $d$ 是严格递增全函数。在 [20 式 (3)](20-regularity-recovery.md) 中，正则表的保留指标恰为 $k$ 的不动点。它们的递增枚举为 $s|\theta$，由 iterations 14 的固定点枚举在 $P$ 上使用即可。于是

$$
               r_M=r_G\circ s=r_{G_u}\circ s_u,\qquad
               s=d\circ s_u\quad\text{在 }\theta\text{ 以下}.
$$

特别

$$
                d(\delta)=\lambda_*,\qquad
                d[\operatorname{Fix}(k_u)\cap\theta]
                          =\operatorname{Fix}(k)\cap\theta .
$$

若 $P_u$ 和 $P$ 对 $\theta$ 以下的正则基数一致，则 $d$ 恒等，$s=s_u$ 在这个初段一致，进而 $\delta=\lambda_*$。此结论本身不保证两者的 $V_{\lambda_*+1}$ 相同。

反过来，假如两模型在 $V_{\delta+1}$ 一致且 $\delta=\lambda_*$，则 $P=P_u$，已经得到 $G=G_u$。因此在相同高度的情形，排除这个秩上的新集合就是一个充分条件。

## 3　向起点取原像

记 $\widehat e:M[u]\to G_u$ 为扩张的首次极限映射。若 $t\in G_u$ 被 $u$ 固定，则 $t\in\operatorname{ran}\widehat e$。事实上所有 $u_n$ 都固定 $t$，故 $e(t)=s_u(t)$。尾迭代 $s_u$ 是 $\widehat e$ 所传递的内部迭代。因为 $t\in G_u$，可在目标内从 $s_u(t)$ 取唯一原像。这个定义只需迭代参数，也可统一限制在足够高的一段。由初等性，$t$ 属于 $\widehat e$ 值域。

用于 $X_*,k|\theta$。由 $X_*\in P_u$ 及 $\widehat e(M)=P_u$，其原像 $B$ 在 $M$ 中。$k|\theta$ 的原像记为 $v|\theta$，则

$$
           \widehat e(L(B))=P,\qquad
           \widehat e(L(B,v|\theta))=G .
$$

这里像是按定义参数解释的类。$v$ 是在 $L(B)$ 上相应的真见证，由 $\widehat e$ 反射有界层上的定义得到。它的临界点等于 $\operatorname{crit}(u)$，因为二者由 $e$ 映到 $\lambda$。临界列极限是 $\lambda'=e^{-1}(\lambda_*)\ge\lambda$。

以上是必要条件。它们还没有排除 $P_u$ 对 $P$ 的严格扩张，也没有把两个模型的正则表认作相同。
