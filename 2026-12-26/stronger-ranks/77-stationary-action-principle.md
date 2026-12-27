# 77　从平稳多座作用模型到一个更强的传递模型下界

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇从 [75](75-one-well-founded-target.md)、[76](76-stationary-diagram-of-normal-actions.md) 抽出不提外图、种子、超积或比较秩的一条原则。下界的两个原则在同一座传递模型里成立。下一篇再要求能用这一套相容作用覆盖任意高的目标。

## 一　原则 $\mathsf{StatAct}(d)$

在 ZF 中，$d$ 为封闭高度。写 $X=V_{d+1}$、$K=\Theta(X)$，$H$ 为传递闭包小的对象，定义如 [69](69-condensation-with-a-single-action.md)。要求 $K>d$ 正则，并有以下一套资料。

* 一座传递 ZF 模型 $A$，含 $d,X,K,H$，计算 $V_{d+1},\Theta(X)$ 及 $H$ 分别为 $X,K,H$。有一张外部满射 $g:K\times X\to A$。
* 有平稳集 $S\subseteq K$，各点都是大于 $d$ 的正则基数。对 $\gamma\in S$，$A[\gamma]=g[\gamma\times X]\prec A$，包含 $d,X,K,H$。写 $M_\gamma$ 为其传递坍缩，$\mu_\gamma:M_\gamma\prec A$ 为回嵌，$H_\gamma=H^{M_\gamma}$，$g_\gamma(\beta,x)=\mu_\gamma^{-1}(g(\beta,x))$ 对 $\beta<\gamma,x\in X$ 成立。要求

$$
 V_{d+1}^{M_\gamma}=X,\qquad \Theta^{M_\gamma}(X)=\gamma,\qquad
 \mu_\gamma\restriction H_\gamma=\mathrm{id},\qquad \mu_\gamma(\gamma)=K.
                                                               \tag{1}
$$

这里 $X\subseteq A[\gamma]$ 由前几项推出，故 $g_\gamma$ 是满射。
* 一张长度 $K$ 的表 $P$，在 $S$ 以外取空集。在 $\gamma\in S$ 处，$P(\gamma)$ 是非空的一批记录

$$
                    (C,\rho,M_\gamma,g_\gamma)
$$

满足 $\operatorname{Act}(d,M_\gamma,C,\rho)$。对每个 $\eta<\gamma$ 要有 $P(\eta)\in H_\gamma$。
* 取 $\gamma\in S$ 任一记录和 $a\in I_C$。$u=\rho(a)$ 对

$$
        (M_\gamma,\in,d,\gamma,H_\gamma,P\restriction\gamma,g_\gamma)
$$

初等，末两项为图谓词。若 $\eta\in S\cap\gamma$ 且 $u(\eta)=\eta$，则 $u$ 固定 $P(\eta)$ 中的每份记录。对其中每一份 $(B,\sigma,M_\eta,g_\eta)$，有

$$
                         a\in I_B,\qquad u\restriction M_\eta=\sigma(a).
                                                               \tag{2}
$$

在 $u$ 移动 $\eta$ 时，谓词的保持已经规定如何搬运较低记录。

这些要求只用集合结构的一阶满足关系。$M_\eta\in M_\gamma$ 由第三项直接得到。另有初等图

$$
                 l_{\eta\gamma}=\mu_\gamma^{-1}\mu_\eta,
          \qquad l_{\eta\gamma}(g_\eta(\beta,x))=g_\gamma(\beta,x)
                                                          \quad(\beta<\eta).
$$

因此 (2) 给出和实际包含相容的作用，且对固定 $\eta$ 的 $u$，利用保持两张编号又有 $u l_{\eta\gamma}=l_{\eta\gamma}\sigma(a)$。这些初等转移的直极限恰为 $A$。

对任意固定的少于 $d$ 个下标可在更高一层固定这些下标，使同一批 07 图满足 (2)。具体取其递增枚举 $f$，它在 $H$ 中。因为 $\bigcup_{\gamma\in S}\operatorname{ran}\mu_\gamma=A$ 且 $\mu_\gamma(H_\gamma)=H$，由 (1) 得 $\bigcup_{\gamma\in S}H_\gamma=H$，这些集合递增。取足够高的 $\gamma\in S$，在其作用条件中同时标记 $f,\operatorname{dom}f$ 及任意 $x\in X$。共同首跳共尾迫使共同临界点高过枚举长度。所得整族固定所列下标，因而也固定全部低层记录。它的首跳集属于这一个较高层的正规支撑。

## 二　上界

若 $10(d)$，则 [28](28-bounded-sequences.md) 的 $W'$ 满足 $\mathsf{StatAct}(d)$，且同一处没有短外图。用 75、76 的 $A,g,S$，把 76 的每份记录投影为 $(C,\widehat\rho_C,M_\gamma,g_\gamma)$。新的表在任一较高层中可由旧表作为谓词逐值定义。各值是旧记录的投影族，仍遗传小。76 第四节给出所需的全部作用和 (2)。

这里的 $A$ 与 $P$ 都是环境 $W'$ 中的集合。不能把第一节的 $P$ 再要求为 $A$ 的成员，见 76 第六节。只要保留记录中的 $M_\gamma,g_\gamma$，那里用直极限作出的反证仍有效。

## 三　下界

**定理。** 仅在 ZF 加 $\mathsf{StatAct}(d)$ 下，直极限本身满足

$$
                 A\models\mathrm{ZF}+\mathsf{SegAct}(d)
                                        +\mathsf{CondAct}(d).
                                                               \tag{3}
$$

每个 $M_\gamma$ 也满足 (3) 右边的理论。对两项原则的每个输入，在 $A$ 中合格见证的 $\Theta(X)$ 取值甚至形成 $K$ 的平稳子集。

先看任一记录。由于上面有更高的层，记录本身、$M_\gamma,g_\gamma,C,\rho$ 均属于 $H$，因而在 $A$ 中。$A$ 也验证 $\operatorname{Act}(d,M_\gamma,C,\rho)$。确实，$\gamma<K=\Theta^A(X)$，$A$ 由 $g_\gamma$ 判断模型小。两边的 $V_{d+1}$ 相同，故低图、$I_C$ 和相应的固定点检验一致。正规性和完备性向下成立。每个低响应族是 $X$ 的子集，故在 $H\subseteq A$ 中。集合模型的初等性和作用等式绝对。$A$ 也判断 $\gamma$ 正则。

对 $\mathsf{SegAct}$，给 $z\in H^A=H$，充分高的 $\gamma\in S$ 都满足 $z\in H_\gamma$。初等图 $\mu_\gamma$ 固定 $z,d$ 且把 $\gamma$ 送到 $K$。所以

$$
     (V_{\gamma+\omega}^{M_\gamma},\in,d,\gamma,z)
                   \equiv (V_{K+\omega}^A,\in,d,K,z).
$$

两个秩段的同理论性在 $A$ 中仍成立。这正是 [70 第一节](70-iterated-model-lower-bound.md) 的要求。

对 $\mathsf{CondAct}$，给 $A$ 中任一目标 $\mathfrak B$，充分高的 $\gamma\in S$ 都有 $\mathfrak B\in\operatorname{ran}\mu_\gamma$。取单个对象的原像 $\overline{\mathfrak B}\in M_\gamma$。限制 $\mu_\gamma$ 得到从这座原像结构到 $\mathfrak B$ 的真初等图，固定 $X\cup\gamma$，把 $\gamma$ 送到 $K$。其每个有限限制都在 $A$ 里，由 [64 第一节](64-virtual-targets-and-actual-bounded-maps.md) 的删除法，$A$ 中有可延长的部分初等图族。这里没有声称该真图本身属于 $A$。

两项检验在 $A$ 中定义的相应合格点集均包含外部 $S$ 的尾段，$A$ 内的闭无界集在外面仍是闭无界集。这就证明平稳性。最后 $\mu_\gamma(d)=d$，故由初等性得每个 $M_\gamma$ 的同一结论。

这给出同一参数 $d$ 上的传递模型推导。若把原则写成存在某个 $d$ 的递归理论，则也有相应的一致性强度下界。没有从这种单向推导主张两理论等价，或断言上界的 10 一致。
