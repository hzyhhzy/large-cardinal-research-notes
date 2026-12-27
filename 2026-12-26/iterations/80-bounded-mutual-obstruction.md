# 有界种子生成的两个子结构不能互含相应低图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [53](53-mutual-range-obstruction.md)、[57](57-i1-bounded-ultrapower.md)。用首次极限 $P=L(X_*)$，$Y=V_{\lambda_*}^P$。取 $a,b\in X_*$ 是 $Y$ 上两张 I1 低图，临界列共尾于 $\lambda_*$。以 $B(a)$ 记 $[a^+[X_*]]_Y$，相应的内部可定义映射是 $b_a:P\to L(B(a))$。以下定理不要求这两张低图在 $H_*$ 上有任何真提升。

**定理。** 若 $\operatorname{crit}a\ne\operatorname{crit}b$，或 $a\cdot a=b\cdot b$，则

$$
                       a\in B(b)\implies b\notin B(a).
                                                                    \tag{1}
$$

对平方相同的 $a,b$ 还有

$$
                           B(a)=B(b)\iff a=b .
                                                                    \tag{2}
$$

## 1. 同一目标的序数唯一性

凡有 $B(u)=B(v)$，则 $b_u$ 和 $b_v$ 在 $\Theta$ 以下的序数上一致。先说明 $b_u(\Theta)=\Theta$。它是 $L(B(u))$ 中以 $B(u)$ 为底集的满射界。由于 $L(B(u))\subseteq P$ 且 $B(u)\subseteq X_*$，这个界至多为 $\Theta$；反向由初等映射不降低序数。

在 $P$ 中取其 $\mathrm{HOD}$ 对 $\Theta$ 上可数共尾度的规范平稳分割。该分割在 $P$ 中仍各块平稳，由 [极限模型 30 §1](../limit-models/30-stationary-generation.md) 的 club 覆盖论证，应用迭代初等性即可搬到 $P$。$b_u$ 的像是 $L(B(u))$ 的相应规范分割。在 $P$ 中考虑 $b_u|\Theta$ 的极限闭点 club。属于任一分割底集的闭点都在 $P$ 内有可数共尾列，故被 $b_u$ 固定。因此目标分割在 $P$ 中平稳的指标恰是 $b_u[\Theta]$，如 [55 §4](55-bounded-seed-factors.md)。这些指标只由目标模型决定，故有 $b_u[\Theta]=b_v[\Theta]$。取严格递增枚举，得所需的序数唯一性。

当 $u=a,v=b$ 且 $a\cdot a=b\cdot b=k$ 时，有 $a\cdot k=b\cdot k=k\cdot k$，用 [26 §1](26-common-application.md) 的共同应用引理从序数一致得到 $a=b$，得 (2)。

## 2. 互含会导致交换

若 $a\in B(b)$，则

$$
                     B(a)\cap B(b)= B(a\circ b).
                                                                    \tag{3}
$$

由 57 式 (3)，左侧就是 $[a^+[B(b)]]_Y$。后者包含 $(a\circ b)^+[X_*]$，反向把 $z\in B(b)$ 写成 $b^+(f)(c)$，则 $a^+(z)=(a\circ b)^+(f)(a(c))$，故 (3) 成立。

若还同时有 $b\in B(a)$，便得 $B(a\circ b)=B(b\circ a)$。故在 $\lambda_*$ 以下序数上有 $ab=ba$，这里用并列表示普通复合。若 $\operatorname{crit}a<\operatorname{crit}b$，则 $b$ 固定 $a$ 临界列全部成员，与 $b$ 的临界列共尾矛盾。另一严格不等式同理。

若 $a\cdot a=b\cdot b=k$，则 $aa=ka$、$bb=kb$，从而在序数上

$$
                         aba=aab=kab=kba=bba=abb.
$$

消去 $ab$ 得 $a=b$ 在序数上成立。再用共同应用引理得到低图相等。由 57，$a\notin B(a)$，与互含假设矛盾。这证明 (1)。

这些结论尚未排除 $B(a)\subsetneq B(b)$。若 $B(a)\subseteq B(b)$，则 $b\notin B(a)$ 显然，而且 $a\notin B(b)$。后一点因为若 $a\in B(b)$，则由 $a^+[X_*]\subseteq B(b)$ 逐个求唯一原像会得 $B(b)=X_*$，违背 57。
