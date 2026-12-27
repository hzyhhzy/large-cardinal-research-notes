# 132　阶段复核与对候选的使用说明

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)
>
> 关于特定内模型中超过后继基数的进展见 [第 138 篇](138-two-exact-thresholds-in-one-transitive-model.zh-CN.md)。

本批为 ZF 条件演绎。没有给出 Q、07 或临界点无界假设的相容性证明。低模型并 $\mathfrak L_d=\bigcup_{\beta<d}L(V_\beta)$ 缺少实际 $V_d$ 这个集合，不能当成另一个完整秩宇宙使用。

## 一　实际候选只需先读三处

* [128](128-the-sharp-predicate-cutoff-for-the-two-equations.zh-CN.md) 说明两式若要求原有的限制图应用完整，就不能用额外高临界点制造一族更强的图。甚至三个不同首跳就已受阻。对任意额外谓词，若首跳仍在 d 上测试，原 07 可提升的层下标准确止于 d 之前。
* [129](129-consistent-completions-versus-the-given-application.zh-CN.md) 说明在下标不足外部 $d^+$ 时，把完整应用弱化成对已定义点的一致补全，只得到原 07 的等价版本。在 $[d,d^+)$ 处这与要求真实应用的结果不同。
* [130](130-an-incoming-map-gives-two-different-targets.zh-CN.md)、[131](131-all-predicates-below-the-first-external-successor.zh-CN.md) 将原 Q 见证限制到低模型并。所有像集中的成员之并严格缩小了目标，并且使原先的完整初等性失败。原 Q 已经能同时支撑全部可由低谓词编号的分解，故单独添加这些分解没有产生严格加强。

本组的高下标结构为 $A_\eta^d=V_{C_\eta^d}\cap\mathfrak L_d$，其中 $C_i^d$ 是从 d 起所有低模型的共同基数的递增枚举。下标 $\eta$ 与结构的秩高度 $C_\eta^d$ 不可混用。首跳在 d 中平稳与在 $C_\eta^d$ 中平稳也绝非同一条件。

## 二　对非选择步骤的逐项检查

1. [114](114-the-finite-support-construction-at-all-external-lengths.zh-CN.md) 不从不良基关系抽可数下降列。树中每一步只选最小有限序数支持，保留该支持的全部合格标签，整棵树用一个低秩域编号。
2. [115](115-the-exact-height-for-every-length-and-a-weaker-hypothesis.zh-CN.md) 比较外部 $L(V_\beta)$ 时，先在任意高的模型中包含指定的构造层，再用 114 式 (1) 的**低秩满射性**退回。仅知一张不同模型之间的图固定低序数并不足够。
3. [116](116-tail-iterations-and-the-next-common-closed-ordinal.zh-CN.md) 的尾段包含只在尾段长度属于起始模型时使用。外部高度正确性另由共同不动点及凝聚得到，没有假设所有长度的模型都嵌套。
4. [118](118-uniform-bi-interpretation-at-every-common-successor.zh-CN.md) 的同义性形式先取最小的有限序数支持，再取该支持下**全部**最低秩的低码。后一步的值是低集合，从来没有良序所有低参数。
5. [119](119-finite-terms-over-the-common-cardinals.zh-CN.md) 的一个项只需有限多个子项。证明全域覆盖用秩归纳。对具体参数组比较仅取一张足够高的起始图，不选一列图。无参数的检验公式则用全部充分大的基数。
6. [125](125-exact-criterion-for-every-internal-graph.zh-CN.md) 使用的是每个集合**在某个确定的** $L(V_\beta)$ 内的有限构造树。先取能表示各对象的最小公式与序数资料，再以所有低参数为可能输入检查实际求值。此法得到满射，不给出从每个对象的低表示集合选一个代表的函数。各步没有假设任意非空的序数可定义集合有序数可定义成员。
7. [126](126-the-exact-domain-of-application.zh-CN.md) 下界中，变动的共同基数常元被放宽成有界的任意序数变量。集合级求值只作合法性和坍缩检验。在构造这张域集合时若先要求变量都是真正的共同基数，就不能保证筛选结果还在同一个低模型中。
8. [129](129-consistent-completions-versus-the-given-application.zh-CN.md)、[131](131-all-predicates-below-the-first-external-successor.zh-CN.md) 每次只固定一个给定下标的一张良序码。对任意谓词都取全部等值表示，未选择一个全局的编码截面。

## 三　几个容易误用的量词

[117](117-common-cardinals-are-simultaneous-indiscernibles.zh-CN.md) 的序不可分性是在各个 $L(V_\beta)$ 中成立。整个并能定义首个缺失集合秩段，并不把所有共同基数看作同型。其间的差别由[120](120-finite-tuples-in-ordinal-intervals.zh-CN.md)、[121](121-exact-product-of-elementary-embedding-spaces.zh-CN.md) 的间隙计算处理。公式归约对每条给定公式分别进行。

[123](123-canonical-maps-on-adjacent-intervals-and-their-local-graphs.zh-CN.md) 的规范图在每个低模型上全初等，在整个并上则有[122](122-first-nonunique-lift-and-the-whole-order-factor.zh-CN.md) 给出的纯序限制。共尾且有界初等只直接保证单层无界存在前缀接有界公式的初等性。不能借通常在强集合公理下成立的前束化，额外加入交替的有界量词。

[124](124-the-first-obstruction-to-an-internal-restriction-graph.zh-CN.md) 的“内部图”指图本身属于所列集合或低模型并。自图作为外部对象当然存在。取消这个内部性要求会改变应用运算。[127](127-the-maximal-family-closed-under-actual-application.zh-CN.md) 第一节是对实际应用的最大封闭族结论。第二节只证明**全体图上**连普通复合的方程都不能总有解，和 129 的具体子族并不冲突。

本批没有排除真正高秩段 $V_\Theta$ 的新加强，也未证明 $\eta\ge d^+$ 时针对所有谓词的相容补全规则。后者不能由低码容量直接推断。
