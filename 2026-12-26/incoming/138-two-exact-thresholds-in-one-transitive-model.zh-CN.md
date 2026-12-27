# 138　同一传递模型内的两条精确界线

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

仍假定真正 $V_\Lambda$ 上有一族[07](../stronger-ranks/07-stationary-equations.md) 平稳两式图，共同临界点 d，首跳集 S，共同正规测度 U。取

$$
            X=V_{d+1},\qquad W_0=(\operatorname{HOD}_X)^{V_\Lambda},
               \qquad K=\Theta^{W_0}(X).
$$

本批结果可在同一个传递 ZF 模型 W₀ 中合并。所有谓词和图族均在所述模型内量化。

| 对每个额外谓词要求的结论 | 在 W₀ 中成立的层下标 $\eta$ |
| --- | --- |
| $A_\eta^d$ 上的低临界点两式族，两次实际限制图应用都完整 | 恰好 $\eta<d$ |
| 同样的族，允许[129](129-consistent-completions-versus-the-given-application.zh-CN.md) 的相容补全 | 恰好 $\eta<K$ |
| 仅要求一张低临界点的非平凡初等自图 | 恰好 $\eta<K$ |

前两行的共同临界点及全部首跳可要求属于任意指定的 $Y\in U$，每张图的低处不动点集在 U 中。首跳集采用[133](133-a-transitive-model-for-arbitrary-predicates-one-rank-higher.zh-CN.md) 的全部导数无界条件。若起始 S 在某个自己的首跳处反射为平稳集，这两行还可统一升级为首跳平稳。特别地，[10](../stronger-ranks/10-outer-measure.md) 给出带平稳性的整个表的传递模型。

## 一　W₀ 保留哪些对象

外层两式族给出[固定方程路线 119 第一节](../stronger-ranks/119-the-model-pattern-from-one-stationary-family.md) 的逐张支撑。对任一个 $b=h(d)$，可取一张 $V_d$ 的非平凡自图 t 使 $F_t\in U$，于是 $h(t):V_b\prec V_b$ 固定 d 且临界点低于 d。外图则由 h 在 $V_{d+\omega\cdot2}$ 上的限制给出。故适用[旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)。

记 $\mathscr U_d$ 为外部全部 d 完备超滤。25 第一节给出每个 $B\in\mathscr U_d$ 都能在其超滤秩层中用一个 $Z\subseteq d$ 隔离。因而 B 可由 Z、d 及其序数秩定义，且所有成员均在 X 中。故 $B\in W_0$。这里对每个 B 分别使用某个隔离集，未选择一张以全部 B 为域的隔离表。特别地 $U\in W_0$。反向，d 上的全部子集和长度小于 d 的子集列都能用 X 的单个元素编码，所以 W₀ 对 d 完备性计算正确。

[133](133-a-transitive-model-for-arbitrary-predicates-one-rank-higher.zh-CN.md) 及[135](135-restoring-stationarity-from-one-reflection-point.zh-CN.md) 的证明对 W₀ 仍适用。给定 W₀ 内的额外谓词，只用 X 参数及序数参数即可固定其高像。低族的整个外码始终在 X 内，不会因删去其他超滤参数而丢失。因此 W₀ 内取得了这些规则。

## 二　界的数值和两边的共尾度

有

$$
 \boxed{\quad K=\sup_{B\in\mathscr U_d}\operatorname{otp}({}^dd/B),
       \qquad W_0\models\operatorname{cf}K=K,\qquad
                  V_\Lambda\models\operatorname{cf}K=\omega .\quad}
\tag{1}
$$

写右边上确界为 $K_d$。由第一节及 W₀ 含完整的 $d\to d$ 函数空间，每个商及其序型可在 W₀ 中正确读取。对每个 $\xi<K_d$，取一张商序型超过它的超滤，用相应商序号在 X 的子集上满射到 $\xi$。故 $K\ge K_d$。

若 $K>K_d$，W₀ 中有从 X 的子集共尾到 $K_d$ 的函数 G。按定义，它在 $V_\Lambda$ 中由有限 X 参数及序数参数定义。取首跳 b 足够高容纳全部这些参数、G 和 $K_d$。此处 $V_b\prec V_\Lambda$，因为若 $b=h(d)<c=k(d)$，则 $h\cdot k$ 的临界点为 b 且把它送到 c，故 $V_b\prec V_c$ 为普通包含。各首跳无界，取并即可。于是 G 在 $V_b$ 中由同一公式和参数定义，与 25 第六节的不可定义共尾性矛盾。故 $K=K_d$。两个共尾度分别由[136](136-theta-bounds-all-parameter-families-in-the-hod-model.zh-CN.md) 和 25 得到。特别地 $K>d^+$，见[134](134-arbitrary-ordinal-sorts-through-theta-of-the-successor-rank.zh-CN.md)。

## 三　界线的正反两面

[128 第三节](128-the-sharp-predicate-cutoff-for-the-two-equations.zh-CN.md) 的正向证明对导数无界版本同样适用。指定 Y 时，直接在 133 的高一层规则中再把 Y 与所需的临界点尾集相交。低分量作用不变，所以全部首跳和各个不动点集的要求保留。128 第一、二、四节给出下标从 d 起的反例。

允许补全时，134 给出所有 $\eta<K$ 的正向结果，当然也给出单图。到达 K 后，[137 第三节](137-a-stationary-obstruction-exactly-at-theta.zh-CN.md) 的一个谓词已经排除单张低临界点图。该反例用 W₀ 的正则性和 HOD 的平稳分割，在外部 K 的共尾度实际为 $\omega$ 时不应直接照搬。

这两条界说明单纯扩大底集和谓词量词的效果取决于应用的定义。模型结论没有证明原 07 的相容性，也没有给出真秩段上严格更强原则的相容性结论。
