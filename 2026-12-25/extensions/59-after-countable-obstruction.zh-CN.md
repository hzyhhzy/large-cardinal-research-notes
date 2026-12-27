# 59　可数超滤反证之后，哪些构造仍需检查

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

截至 2026 年 12 月 26 日 06:34 UTC。采用[主线第 63 篇](../main/63-countable-test.zh-CN.md)的可数检测与[第 64 篇](../main/64-two-berkeley.zh-CN.md)的局部推论。以下全部在 ZF 内工作。

## 59.1　直接排除

以下项目原先的条件推论可单独核查，但它们的前提现在不能继续当作相容候选。

* [第 42 篇](42-high-collapses.zh-CN.md)的 $\mathsf U+\mathsf S$ 推出两轮 Berkeley，故矛盾。凡后续条件把这两项放在同一个真实封闭秩模型中，也已排除。
* [第 47 篇第三节](47-low-union.zh-CN.md)的第一种加强让 $k\circ g_{MN}=g_{MN}$，两图临界点同为 $d_M$。第二种加强直接给出 $\mathsf U+\mathsf S$ 的秩模型。因此两种加强都矛盾。未附加稳定条件的 $R(a,L)$ 不在这两项中。
* [第 56 篇](56-dictionary-separation.zh-CN.md)和[第 58 篇](58-three-inputs.zh-CN.md)的整表要求或对实际输入给出表的要求均含一对吸收图。只要有一张作用表，取两个下标改写 $i\mapsto 1+i$ 和 $i\mapsto\omega+i$ 就够了。第 57 篇对含这类表的分隔定理不再给出非空实例。没有必要把矛盾归因于额外的游戏轮数。

## 59.2　一个可用的单秩判据

假设 $h$ 封闭，存在一张初等自图 $U:V_\theta\to V_\theta$，其中 $\theta>h+\omega$，$U(h)=h$，$\operatorname{crit}(U)<h$。若

$$
e:V_{h+1}\to V_{b+1},\quad\operatorname{crit}(e)=h,\quad e(h)=b,
$$

记 $D=\{A\subseteq h:h\in e(A)\}$，$\beta=\rho_h(D)$，其中 $\rho_h$ 是第 63 篇用 $h\to h$ 的良序函数商定义的局部秩。

**结论。** $\beta$ 不可能在 $V_b$ 中只用 $h$ 一阶唯一定义。

确实，$D$ 可数完备。取 $u_0=U\restriction V_h$，$u_{n+1}=U(u_n)$。若有被全部图移动的最小序数 $\xi<h$，则 $U(\xi)$ 是被尾列全部移动的最小序数，不超过 $\xi$，而 $u_0$ 移动 $\xi$，矛盾。各图均非平凡是由初等性归纳。故至少有一个 $u_n$ 满足 $\operatorname{Fix}(u_n)\in D$。

令

$$
Z=\{t:V_h\to V_h\text{ 非平凡初等}:\operatorname{Fix}(t)\in D\}.
$$

它非空。取临界点最小的 $t\in Z$，则 $p=e(t)$ 延伸 $t$，在 $V_b$ 上初等，且 $p(h)=h$。若 $\beta$ 由 $h$ 唯一定义，则 $p(\beta)=\beta$，由第 63 篇第三节得 $p(D)=D$，故 $p(Z)=Z$。这与 $p$ 移动 $Z$ 的最小临界点矛盾。假设中关于 $U$ 的部分还可直接弱化成 $Z\ne\varnothing$。

## 59.3　应用于 $R$ 的哪个位置

若有 $R(a,L)$，则任选一张 $g$ 可给出临界点为 $c$、首像为 $a$ 的外图。应用 $g*g$ 又给出临界点为 $a$、首像为 $b=g(a)$ 的外图。$g$ 不固定 $a$。在[两图游戏第 52 篇](52-two-images.zh-CN.md)中另一张图固定 $b$，并没有要求固定 $a$ 或 $g$ 送至 $b$ 的全部参数。

在对每个 $P$ 都可求解的版本中，令 $P$ 记录预先给定的非平凡自图 $F:V_L\to V_L$。此时所有覆盖图 $g$ 保持 $F$。先在选定 $a$ 后取一张捕获 $\operatorname{crit}(F)$ 的覆盖图，因该图固定该点，其原像仍是它，故该点小于 $a$。对任一保持谓词且 $g(c)=a$ 的图，再由固定性得该点小于 $c$。数列 $F^n(\operatorname{crit}(F))$ 也全部小于 $c$，因为整列可由 $F$ 定义且能被捕获，每一项都被固定。

给定 $r=c$ 或 $r=a$。取 $\lambda$ 为严格高于 $r+\omega$ 和 $\sup_n F^n(\operatorname{crit}(F))$ 的一个 $F$ 不动点，从共同上界加 $\omega$ 后反复迭代 $F$ 取可数次上确界即可。$L$ 封闭保证 $\lambda+\omega<L$。令 $q_0=F\restriction V_\lambda$、$q_{n+1}=F(q_n)$。若 $r$ 被全部 $q_n$ 移动，对最小反例在 $V_L$ 内用上一节的尾列论证即矛盾。因此有某个 $q_n(r)=r$，其临界点是 $F^n(\operatorname{crit}F)<c$。该 $q_n$ 在足够高的 $V_\lambda$ 上，正给出上一节所需的 $U$。

综上，若 $P$ 中记录先存自图，则这些首像的首超滤秩不能在 $V_a$ 中只由 $c$ 定义。对第二像同样可在 $a$ 处应用本节和上一节。这是禁止可定义性的结论，尚未给出 $R$ 或 $G$ 的矛盾。
