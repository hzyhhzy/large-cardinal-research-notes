# 在序数上延拓高因子给出的外测度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [109](109-external-normal-factor.md)。这里使用 [Goldberg, *Even ordinals and the Kunen inconsistency*, 定理 5.25](https://arxiv.org/pdf/2006.01084#page=46) 对原始 I0 模型 $M$ 的滤子延拓结论。下文补出只用 $J_n$ 在单个幂集上的限制的证明，方便核对所需内部性。保留 $\nu=\lambda^+$ 的记号。

## 1. 局部映射

取 $\eta<\Theta$。要证明 $M$ 中每个 $\eta$ 上的 $\nu$ 完备滤子都延拓为 $\nu$ 完备超滤子。若有反例，按 [同文定义 5.22 和定理 7.12](https://arxiv.org/pdf/2006.01084#page=43) 取滤子 Ketonen 序极小的反例 $F$。这里用的是可数完备滤子而非仅超滤子上的良基性。

在 $M$ 内对每个反例 $C$ 定义一族图 $h:\mathcal P(\eta)\to\mathcal P(\eta)$。要求 $h$ 保布尔运算、保持可数交，且对 $\xi<\eta$，$h(\xi)$ 是一个不小于 $\xi$ 的小于 $\eta$ 的序数。再要求有某个反例 $C_h$ 使

$$
                             h[C_h]\subseteq C .
$$

记这些图组成的集合为 $\mathcal E(C)$，令 $G_C$ 为由至多 $\lambda$ 个

$$
                \{\xi<\eta:h(\xi)=\xi\}\quad(h\in\mathcal E(C))
$$

的交向上生成的族，允许空交。由 $\lambda$ 选择，这是一个对 $\lambda$ 长交封闭的族，暂时允许含空集。

取 $j=J_n$ 固定 $\eta$，$\kappa=\operatorname{crit}j<\lambda$。则 $h=j|\mathcal P(\eta)$ 属 $M$，由编码引理及低图计算。此图属于 $\mathcal E(j(F))$，见证取 $F$，因为 $F$ 与 $j(F)$ 均为反例，$h[F]\subseteq j(F)$。没有要求 $j(F)=F$，也没有要求 $j|V_{\lambda+2}^M\in M$。

## 2. 得到真滤子

若某个 $G_F$ 成员的补集在 $F$ 中，就有 $\lambda$ 长的 $h_i\in\mathcal E(F)$ 列，使

$$
      T=\{\xi<\eta:(\exists i<\lambda)\ h_i(\xi)>\xi\}\in F.
$$

同时取见证 $C_i$。在 $\xi\in T$ 上令

$$
       D_\xi=\bigcap_{i:h_i(\xi)>\xi}
                     \{A\subseteq\eta:\xi\in h_i(A)\}.
$$

这是可数完备滤子，含序数 $\xi$ 本身。因为每个被交项都是可数完备超滤子且含 $\xi$。余处令 $D_\xi$ 为任意主超滤子。若 $A\in\bigcap_i C_i$，则每个 $h_i(A)\in F$，故 $\{\xi:A\in D_\xi\}\in F$。于是

$$
                            \bigcap_i C_i<_k F.
$$

左边仍 $\nu$ 完备，故有 $\nu$ 完备超滤子 $W$ 延拓它。对每个 $i$ 取 $B_i\in C_i$ 不在 $W$，用 $\lambda$ 选择。则 $\bigcup_i B_i$ 属于每个 $C_i$ 却不在 $W$，矛盾。

故 $G_F$ 与 $F$ 联合生成一个真 $\nu$ 完备滤子，记为 $H$。

## 3. 从真滤子取原子

若有 $\kappa$ 个两两不交的 $H$ 正集，扩大为分割 $(S_i:i<\kappa)$，令 $j$ 送它到 $(T_i:i<j(\kappa))$。$T_\kappa$ 对 $j(H)$ 为正，而 $j(H)$ 含第 1 节所取之图 $h$ 的不动点集。若 $\xi$ 属于两者之交，取 $i<\kappa$ 使 $\xi\in S_i$，则 $\xi=j(\xi)\in T_{j(i)}$ 与分割矛盾。

因此 $H$ 有原子。否则递归构造一棵长 $\kappa$ 的二叉分割树，每个正节点分裂成两个正节点，零节点可把其中一个孩子取空。极限节点取祖先交。每层大小小于 $\kappa$，所有节点数为 $\kappa$，构造可用 $\mathrm{DC}_\lambda$，这里用到 $\kappa$ 在 $V_\lambda$ 中强不可达及该层的良序。由 $H$ 对 $\kappa$ 长交封闭，可取一点避开所有零节点。沿其分支取每层另一个孩子，得到 $\kappa$ 个两两不交的正集，矛盾。在原子上限制 $H$ 就是所需超滤子，故反例不存在。

## 4. 应用及尚待检查的部分

由 109 第 3 节，在 $M$ 中分别将 $W_E$、$W$ 向上生成的两个滤子都是真 $\nu$ 完备滤子。对新集合的 $\lambda$ 长列，先用 $\mathrm{AC}_\lambda$ 选出各自包含的旧大集，再用 109 的旧共同下界。又 $\bar\beta\le p(\gamma)\le J(\gamma)<\Theta$。故存在 $M$ 中的 $\nu$ 完备超滤子 $Z_E,Z$ 分别满足

$$
               Z_E\cap\mathcal A=W_E,\qquad Z\cap T=W .
$$

不声称新滤子仍正规，也不声称唯一。

[Goldberg, *Some combinatorial properties of Ultimate L and V*, 定理 3.7 的相关论证](https://arxiv.org/pdf/2007.04812#page=13) 在全选择下可将一个足够完备的超滤子限制到小超幂，得到内在超滤子。此处要把 $Z\cap T$ 内化，不能直接使用 $Z$ 的整个超幂满足 Łoś，因为 107 已经排除非主 $\nu$ 完备超滤子在这个域上的全 Łoś 性质。也不能未经论证就为 $\bar\beta$ 中的每个序数同时选出其 $D$ 超幂代表。
