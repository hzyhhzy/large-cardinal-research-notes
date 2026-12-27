# 86　整个序数作用按下标逐点单调

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [83](83-all-increasing-maps-act-on-the-stable-model.zh-CN.md)、[85](85-exact-finite-support-and-all-range-intersections.zh-CN.md)。本篇给出一个序数比较。论证采用可数迭代良基性的最小反例方法，相关的完整迭代结果见 [Schlutzenberg，Reinhardt cardinals and iterates of V，引理 3.3](https://arxiv.org/pdf/2002.01215#page=6)。这里只用下述直接的有界证明。

## 一　相邻两个尾图

对任意 $\alpha<d$ 及 $i<\omega$，

$$
                    q_i(\alpha)\ \ge\ q_{i+1}(\alpha).
\tag{1}
$$

若反向严格，令 $\alpha_n=q_i^n(\alpha)$。由 83 式 (1)，

$$
       q_{i+n+1}(\alpha_n)=q_i^n(q_{i+1}(\alpha))>
                                      q_i^n(q_i(\alpha))=\alpha_{n+1}.
\tag{2}
$$

在所有这些序数之上取 q 固定的极限高度 $\Gamma<d$，所有尾图都固定它。在 $V_d$ 内，用参数 $\Gamma$ 和序列

$$
                  \big(q_{i+n+1}|V_\Gamma:n<\omega\big)
$$

定义能够开始某条满足 (2) 的序数列的最小序数 $\beta$，各项要求低于 $\Gamma$。取一条以 $\beta$ 开始的见证列。沿 $q_{i+1}$ 搬运时，图序列恰去掉首项，仍由 83 式 (1)。故对去掉首张图的检验，最小起点为 $q_{i+1}(\beta)$。但刚才见证列去掉首项后，起点严格更小，矛盾。

由 85 式 (1)，这里等号成立当且仅当 $\alpha\in\operatorname{ran}q_i$。所以一次漏位在序数上产生的严格差异正好识别那个值域的全部遗漏。

## 二　同时比较所有下标

若两张严格增映射 $f,g:\omega\to\omega$ 满足 $f(j)\le g(j)$ 对所有 j 成立，则对每个 $\alpha<d$ 有

$$
                J_f(\alpha)\le J_g(\alpha),
       \qquad J_f(\alpha)=J_g(\alpha)
            \iff f|I(\alpha)=g|I(\alpha).
\tag{3}
$$

先在一个位置 i 把值加一，且保持严格递增。加前、加后两图可分别写成 $H\circ h_{i+1},H\circ h_i$，方法同 85 第二节。现在用 (1) 和 $J_H$ 严格保序即可。对一般的两图，取决定所需序数值的有限前缀，在前缀之后接同一个足够高的尾巴。由右向左逐个增加各坐标到指定值，得到不等式。等号判据已在 85 证明。

## 三　单一序数的全部可能像

记 $f_r(n)=n+r$，则 $J_{f_r}=q^r$。给定任意 f，在决定某个 $\alpha$ 的有限前缀上，总有一个 $f_r$ 逐点不小于 f。将两前缀共用同一条足够高的尾巴，(3) 给出

$$
             \sup_f J_f(\alpha)=\sup_{r<\omega}q^r(\alpha).
\tag{4}
$$

右侧正是首个不小于 $\alpha$ 的 q 固定序数。若 q 已固定 $\alpha$ 则显然，否则由 q 在可数共尾点的连续性和最小性即知。对固定前缀后的自由移动同样成立。具体地，若 $g$ 是把长度 i 的前缀用最小递增尾巴补齐的映射，则任意延续可写成 $g\circ f$，其中 f 逐点固定 i 以下各项。其允许的像上确界是

$$
                           \sup_{r<\omega} J_g(q_i^r(\alpha)).
$$

因此一个早期的选择会不会限制后续像的上界，取决于这些尾图在哪些位置还有不动点。
