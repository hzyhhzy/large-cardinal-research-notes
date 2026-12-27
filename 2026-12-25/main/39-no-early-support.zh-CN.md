# 39　共同端点不能由任何有界的早期资料支持

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

[上一份反证](../obstructions/09-tower-point-no.zh-CN.md)可直接作用于最早的吸收塔，不需要新候选的其他条件。在封闭高度 $L$ 工作。设 $B$ 是[第 38 篇](38-tower-point.zh-CN.md)中的塔，$A=A_B$。可额外规定每层都保持某个谓词 $P$。

## 分离引理

任给 $\lambda\in A$。不可能有一个 $\lambda$ 上的正规测度 $W$，使 $A\cap\lambda\in W$，同时满足如下可定义性。

* 存在 $\gamma<\lambda$ 和 $x\in V_\lambda$。
* 在 $(V_L,\in,P,B_{<\gamma})$ 中，从参数 $x,\gamma,\lambda$ 可**唯一指定** $W$。

这里的参数允许包括任意有限个低秩对象。使用了 $B_{<\gamma}$ 这个单一谓词，绝不假设任意整塔被某层保持。

**证明。** 取 $\beta<\lambda$ 高于 $\gamma,\operatorname{rank}(x)$。取 $\nu$ 为 $A$ 中严格大于 $\beta$ 的最小成员。对 $\beta<\xi<\nu$，记

$$
C_\xi=\{\tau>0:\ \tau<L,\ \forall\eta<\min(\xi,\tau)\ K^\eta_\tau(d_\eta)=\tau\}.
$$

在带前 $\xi$ 层谓词的结构中可以陈述以下关于 $z$ 的判断。用给定定义，把末参数 $\lambda$ 改成 $z$，得到唯一一个 $z$ 上正规测度，其中包含 $C_\xi\cap z$。

这在 $\lambda$ 成立。因第 $\xi$ 层固定 $x,\gamma,\xi$，先用第 $\lambda$ 张图拉回到 $d_\xi$，再用第 $\nu$ 张图搬到 $\nu$。由唯一性，得到的是同一个 $W_\nu$。由正规性作对角交，并交上高于 $\beta$ 的非零极限序数。任一交点 $\tau$ 对每个 $\eta<\tau$ 都可用 $\xi=\max(\beta+1,\eta+1)<\tau$，故 $\tau\in A$。这与最小性矛盾。

## 小族也不行

允许公式只指定一个非空的测度族 $\mathcal W$，其中至少一个测度包含 $A\cap\lambda$。若这个族是某个 $V_\rho$ 的子集的满射像，$\rho<\lambda$，仍然矛盾。不需要指定哪一个测度合用。

把 $\rho$ 也放进参数，增大 $\beta$。搬到 $\nu$ 后每个 $C_\xi\cap\nu$ 至少属于一个 $\mathcal W_\nu$ 中的测度。这些可用测度构成随 $\xi$ 递减的非空子族。若其交为空，就给每个测度取它首次失效的下标。这些下标必须在 $\nu$ 内共尾，与 $\mathcal W_\nu$ 的大小界和 $\nu$ 的封闭性矛盾。故至少有一个共同可用的测度，余下同上。

## 对任意测试列的推论

若 $\mathsf T(L,U)$ 成立，事先给定任意关系

$$
(\lambda,x)\longmapsto \mathcal W_{\lambda,x},
\qquad \lambda<L,\quad x\in V_\lambda,
$$

其中每一项均是上述小族，就有一个 $A\in U$ 使

$$
\forall\lambda\in A\ \forall x\in V_\lambda\ \forall W\in\mathcal W_{\lambda,x}
\qquad A\cap\lambda\notin W .
$$

把全部关系编码为 $P$ 后，直接取回应塔的 $A_B$。允许空族。

然而对于 $U$ 几乎每个 $\lambda\in A$，确实存在某个正规测度包含 $A\cap\lambda$。因为可再取保持 $A$ 的一行，其端点集属于 $U$。临界点 $d$ 在 $A$，一张图导出的正规测度含 $A\cap d$，沿该行送到全部端点即可。因此不是所有这些测度都能提前用上述测试列覆盖。

若能事先给出各处正规测度的良序，则对这座塔，几乎处处最早可用的测度在该良序中的下标至少为 $\lambda$。这不与存在良序本身冲突。上界为 $\lambda$ 的逐点枚举，才会被直接排除。

## 与旧塔的关系

若某塔仅有最小的共同端点，定义中并不要求该端点下有任何共同端点。若是[平稳回应塔](../early/stationary-response-tower.zh-CN.md)或有更高一行保存它，则可能有许多反射点，但那些后来的测度不必从早期资料定义。这里已排除给这些见证加过强可定义性的方案，未排除原塔本身。
