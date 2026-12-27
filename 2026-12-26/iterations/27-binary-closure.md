# 二元投影在单生成代数闭包内没有新解

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [20](20-rk-root-correspondence.md)、[24](24-ternary-projection.md) 与 [26](26-common-application.md)。令 $j=J|V_\lambda$，$j_1=j\cdot j$。记 $\mathcal P_j$ 为由 $j$ 通过应用与普通复合生成的嵌入集合，这里的字母不表示幂集。下面的闭包指对每个 $\beta<\lambda$ 都能在 $V_\beta$ 上由某一有限项整段吻合。最后还会给出一个更弱的逼近条件。单生成代数的背景和临界列计算可参照 [Dougherty，*Critical points in an algebra of elementary embeddings*，§§1–2](https://arxiv.org/pdf/math/9205202#page=3)。这里直接给出所需有限计算。

**结论。** 设 $f:X^2\to X$ 满足 $f_*(\mu_J^{\otimes2})=\mu_J$。对标准种子组取

$$
       t_0=J_1(j),\qquad t_1=j_1,\qquad
       y=J^{\circ2}(f)(t_0,t_1).
$$

若 $y$ 在 $\mathcal P_j$ 的上述闭包内，则 $y=t_0$ 或 $y=t_1$，故 $f$ 几乎处处为坐标之一。这里 $t_0$ 作为低图就是 $j_1\cdot j$。

特别，不能单用对两个输入作应用、普通复合以及先解出 $(t_1^+)^{-1}(t_0)$ 所得的低图来产生新解。这一限制也适用于有界限制的极限。对任意两个其他项解左除，除非知道所得图仍在该闭包中，不能套用本结论。没有排除所有二元解，见 [21](21-block-powers.md) 的分块反例。

## 1. 低端的间隙

对 $p\in\mathcal P_j$，

$$
 \operatorname{crit}(p),\ p(\kappa_0)
       \in\{\kappa_0,\kappa_1\}\cup[\kappa_2,\lambda),
 \qquad p(\kappa_1)\in\{\kappa_1\}\cup[\kappa_2,\lambda).
 \tag{1}
$$

对项的构造同步归纳。复合时临界点取两者的较小者，另两项由单调性和归纳条件即得。对 $p=a\cdot b$，其临界点是 $a(\operatorname{crit}(b))$，已知符合要求。若它恰为 $\kappa_1$，则 $p(\kappa_1)=a(b(\operatorname{crit}(b)))$，由归纳和严格单调性至少为 $\kappa_2$。若为 $\kappa_0$，则 $a(\kappa_0)=\kappa_0$，$p(\kappa_0)=a(b(\kappa_0))$。此时唯一还需检查的是 $p(\kappa_0)=\kappa_1$，这迫使 $a(\kappa_1)=\kappa_1$ 及 $b(\kappa_0)=\kappa_1$，于是 $p(\kappa_1)=a(b(\kappa_1))\ge\kappa_2$。临界点更高时无所需检查。

每个项是有限多个纯应用项的普通复合。因为应用保持右侧复合，并且左侧的复合可以改写成逐个应用。纯应用项是 $j$ 或形如 $B\cdot j$ 的项，其中 $B\in\mathcal P_j$。为方便把 $j$ 自身写成 $B$ 为恒等的情形。这样的项 $A=B\cdot j$ 的临界列正是 $\langle B(\kappa_n):n<\omega\rangle$。

## 2. 连续移动强制整段形状

允许复合中有空的前段或后段。假定 $p(\kappa_0)=\kappa_1$。取复合表达式中最右边临界点为 $\kappa_0$ 的纯项 $A=B\cdot j$，写 $p=L\circ A\circ R$。则 $B$ 固定 $\kappa_0$，$R$ 固定 $\kappa_0$。由

$$
     p(\kappa_0)\ge A(\kappa_0)=B(\kappa_1)\ge\kappa_1
$$

知 $B,L$ 也固定 $\kappa_1$，等式中的每一个单调性界都是等号。

更一般地，若 $p(\kappa_t)=\kappa_{t+1}$ 对 $0\le t<n$ 成立，则 $B$ 固定 $\kappa_n$，$L$ 固定 $\kappa_n$，$R$ 固定 $\kappa_{n-1}$，且

$$
                     p(\kappa_n)\ge A(\kappa_n)=B(\kappa_{n+1})
                                      \ge\kappa_{n+1}.
                                      \tag{2}
$$

若仍取等号，则 $R$ 固定 $\kappa_n$，$B,L$ 固定 $\kappa_{n+1}$。这就是归纳。由低秩 Kunen 定理，一个非平凡的相应自嵌入若固定不可达 $\kappa_t$，则其临界点严格大于 $\kappa_t$。否则在该点以下的临界列上确界给出 ZFC 的较低秩反例。故在上述 $n$ 步等号下，

$$
                   p|V_{\kappa_{n-1}}=j|V_{\kappa_{n-1}} .
                   \tag{3}
$$

如果 $\operatorname{crit}(p)=\kappa_1$，取最右边临界点为 $\kappa_1$ 的纯项 $A=B\cdot j$。则 $B(\kappa_0)=\kappa_1$。由前一段，若 $p$ 把 $\kappa_1,\ldots,\kappa_n$ 各送到后一项，则 $B$ 把 $\kappa_0,\ldots,\kappa_n$ 各送到后一项。具体地，一旦 $B(\kappa_{t-1})=\kappa_t$，

$$
        \kappa_{t+1}=p(\kappa_t)\ge A(\kappa_t)=B(\kappa_t)\ge\kappa_{t+1}.
$$

末界是 (2)。于是两边剩余复合在相应初段恒等，而 $B$ 由 (3) 逼近 $j$。特别对 $n\ge2$，

$$
              p|V_{\kappa_{n-1}}=j_1|V_{\kappa_{n-1}} .
              \tag{4}
$$

这里可用 $A|V_{B(\kappa_s)}=B(j|V_{\kappa_s})$，对 $s=n-2$ 其参数属于 $V_{\kappa_{n-1}}$。同一计算还给出在前 $n-1$ 步取等号后 $p(\kappa_n)\ge\kappa_{n+1}$。

## 3. 跳过一项

设 $p$ 的临界点是 $\kappa_0$，$p(\kappa_0)=\kappa_2$，且 $p(\kappa_t)=\kappa_{t+1}$ 对 $2\le t\le n$ 成立，$n\ge3$。仍取最右边临界点为 $\kappa_0$ 的纯项，写成 $p=L\circ A\circ R$，$A=B\cdot j$。由 (1)，$A(\kappa_0)$ 为 $\kappa_1$ 或 $\kappa_2$。

第一种情形下 $L(\kappa_1)=\kappa_2$。若 $L$ 临界点为 $\kappa_1$，由第 2 节末句得 $L(\kappa_2)\ge\kappa_3$。若临界点为 $\kappa_0$，由 (1) 和单调性，$L(\kappa_0)=\kappa_1$，再由 (2) 得同样的界。另一方面 $A(\kappa_2)>\kappa_2$，故 $p(\kappa_2)>L(\kappa_2)\ge\kappa_3$，矛盾。

只剩 $A(\kappa_0)=\kappa_2$。于是 $B$ 固定 $\kappa_0$ 且 $B(\kappa_1)=\kappa_2$，由 (1) 它的临界点为 $\kappa_1$。因为

$$
      \kappa_3=p(\kappa_2)\ge A(\kappa_2)=B(\kappa_2)\ge\kappa_3,
$$

全部取等号。依第 2 节末段逐项归纳，$B(\kappa_t)=\kappa_{t+1}$ 对 $1\le t\le n$ 成立。$R$ 固定 $\kappa_n$，$L$ 固定 $\kappa_{n+1}$。由 (4) 和 $A=B\cdot j$，

$$
                 p|V_{\kappa_{n-2}}=(j_1\cdot j)|V_{\kappa_{n-2}} .
                 \tag{5}
$$

所取界有余量。例如取 $s=n-3$，$B(j|V_{\kappa_s})=j_1(j|V_{\kappa_s})$，两边限制域均至少覆盖 $V_{\kappa_{n-2}}$。

## 4. 应用于二元解

由 20 §2 或其因子映射证明，$y$ 的低图应用平方是 $j_2$。所以其临界列为

$$
                 \gamma,\ \kappa_2,\ \kappa_3,\ \ldots
                 \qquad(\gamma<\kappa_2).
$$

对任意大 $n$ 取与 $y$ 在 $V_{\kappa_n+1}$ 上一致的有限项。由 (1) 有 $\gamma=\kappa_0$ 或 $\kappa_1$。分别用 (5) 或 (4)，即得 $y=t_0$ 或 $y=t_1$。最后按种子等价判据回读。

实际上只需对每个有限的序数输入集合存在一个项在这些序数上与 $y$ 一致。把欲检验的一个序数连同临界列的有限初段放入即可，临界点用额外的 $\kappa_0,\kappa_1$ 判定。于是 $y$ 与相应的坐标在全部序数上一致。二者对 $j_2$ 的应用都为 $j_3$，用 26 §1 在 $V_\lambda$ 上也得低图一致。这里如果尚不知道 $\gamma$ 的位置，可先加入 $\gamma,\kappa_0,\kappa_1$，排除 (1) 允许的三个区间以外的可能。
