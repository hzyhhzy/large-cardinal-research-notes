# 35　统一回应与另一张向外图能否共存

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

设 $\mathrm{UR}(h)$，再给任意初等图

$$
e:V_\nu\longrightarrow V_\eta,\qquad \mathrm{crit}(e)=h,\qquad \nu>h+\omega .
$$

记 $W=\{A\subseteq h:h\in e(A)\}$。$W$ 可以不同于统一回应的端点测度 $U$。

1. $A=\{\alpha<h:\mathrm{UR}(\alpha)\}\in W$。因为 $h\in e(A)$。特别地 $V_h\models\mathrm{ZF}+\exists d\,\mathrm{UR}(d)$。
2. $h\setminus A\in U$，见[反证](../obstructions/06-absorption-no.zh-CN.md)。所以 $W\ne U$。
3. 对 $\alpha\in A$，以 $\mathcal T_\alpha$ 记该处所有统一回应表组成的非空集合。**不能在 $W$ 大集上同时给出非空的、分别由某个 $V_{\rho_\alpha}$ 的子集满射覆盖的子族 $a_\alpha\subseteq \mathcal T_\alpha$，其中 $\rho_\alpha<\alpha$。** 不要求这些满射一同给出，甚至不要求同时给出 $\rho_\alpha$。

## 第三条的证明

若有这样一列 $a$，在其余位置补空。$e(a)(h)$ 是 $h$ 处非空的表族，且在目标秩段内由某个 $V_\rho$ 的子集满射覆盖，$\rho<h$。故对每个 $p\subseteq V_h$ 和 $i<h$，所有这些表在 $p$ 处第 $i$ 跳的上确界小于 $h$。记上确界为 $F(p,i)$。

在低处从各 $a_\alpha$ 形成相同的局部上确界函数 $F_\alpha$，空处值为零。对所有 $p,i,\beta$，

$$
F(p,i)=\beta
\quad\Longleftrightarrow\quad
\{\alpha>\max(i,\beta): F_\alpha(p\cap V_\alpha,i)=\beta\}\in W .
$$

这是将右侧集合沿 $e$ 搬运再检验 $h$，用到 $e(p)\cap V_h=p$。故这个上界函数的图本身可局部捕获。由[第 30 篇](30-bounds-no.zh-CN.md)的证明，只要这一份关系可捕获便有矛盾，不需全局 $\mathrm{LCP}(h)$。

还可把小子族条件换成一个更弱的假设，直接要求 $a_\alpha$ 中的表在每个输入每一列都有共同的严格上界小于 $\alpha$。证明完全不变。

## 与选择原理的关系

不能直接从「每个 $\mathcal T_\alpha$ 都非空」跳到「有这样一列小子族」。Goldberg 的 [Wellordered collection lemma](https://arxiv.org/pdf/2106.05916#page=11) 在相应大基数假设下给出用一个有大小界的集合击中整族的结论。这里却需逐坐标严格小于该坐标的界。即便能用一个 $V_h$ 的像击中每项，仍不能把它当成每个 $\alpha$ 只用了某个 $V_\rho$、$\rho<\alpha$ 的像。

所以给 $\mathrm{UR}(h)$ 任意添加一张向外图会产生明显的模型下降和选择失败，但目前这段推导仍没有直接排除二者共存。
