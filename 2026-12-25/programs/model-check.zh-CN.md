# 单个 proto-Berkeley 反证的一阶入口复核

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

审计对象为 [berkeley/lean](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/lean/README.md) 下的 `Axioms`、`Models`、`Compilation`、`FirstOrder`、`Embeddings`、`Fragment`、`Sentence`、`Single` 及其直接归约。独立检查见 [FiniteNames.lean](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/lean/FiniteNames.lean)（初稿名为 ModelAudit.lean）。本文记录接口意义与验证边界，供同行排错。

## 一　ZF 的强度

`Formula α` 的五个构造子只有等号、成员、否定、合取和全称。每个全称把参数名从 $\alpha$ 扩到 $\operatorname{Option}(\alpha)$，新变量为 `none`。这使重命名 `Formula.ren` 在通过量词时自动避开捕获。蕴含、双条件、析取和存在是从这些构造子导出的经典逻辑缩写。语义 `Formula.holds` 量化给定类型的全部对象，只把二元关系和真实等号解释为原子。

`ZFAxiom` 按语法列出外延、空集、配对、并集、幂集、无穷、正则、分离模式、替代模式。替代只要求对原集合 $a$ 的每个成员 $x$ 有唯一 $y$ 满足 $\varphi(x,y)$，得到恰好由所有这种 $y$ 组成的像集。参数有任意赋值。这里没有选择函数、集合外的全部子族或外部良基性条件。空集公理可以在零个名字下使用，排除了空论域。

`ModelsZFAxioms` 对名字类型允许任意 $\alpha$。为复核这没有带来无穷逻辑，检查脚本定义 `FinZF`，只用有限名字集 $\operatorname{Fin}(n)$。定理 `finite_iff_ZF` 证明它与 `ModelsZFAxioms` 等价。实际使用的名字从每个有限语法树递归收集，遇到量词投掉新绑定的名字。把它们重命名为有限表中的下标即可。多加一格可填任意默认值，未出现在公式中的名字都映到这一格。没有从无限命名关系中选代表的步骤。

`ModelsZF.interface` 把普通模式送入工作接口 `ZF V`。工作接口的 `DT`、`DP` 允许带参数的一阶项和公式，其中唯一描述为派生项。`DT.compile`、`DP.compile` 消去这些项。`T₁.pure`、`D₁.pure` 各给出一条纯成员语言的公式，所以用到的分离、替代只需已列模式。后续的 `definable` 是生成证明项的策略，不能凭策略为任意外部谓词申请分离。

## 二　四个固定公式

把一个传递集 $M$ 当作论域。测试要求 $j$ 是模型里的集合，按 Kuratowski 有序对编码从 $M$ 到 $M$ 的函数。检查的四式可写为

$$
x\in y,\quad x=y,\quad
\forall y\ (x\notin y),\quad
\forall w\,(w\in z\leftrightarrow(w=x\lor w=y)).
$$

判断第三式、第四式时，量词论域均为 $M$。前两式保真且反映，后两式只用正向保持。最后一式保证当 $\{x,y\}\in M$ 时有 $j(\{x,y\})=\{j(x),j(y)\}$。这是因为 $M$ 传递，原二元集与像集的所有成员都在 $M$，在 $M$ 内比较成员等价于在整个给定模型里比较成员。没有要求 $M$ 对配对封闭，也没有要求 $j\in M$。

检查脚本把有限名字的初等性记作 `FinElementary`。定理 `finite_iff_elementary` 表明，只用有限名的普通初等性与仓库的 `Elementary` 一致。其前提是 $M$ 非空，此处由 $\delta\in M$ 直接得到。`four_of_elementary`、`fragment_of_four` 把只用上述四个固定公式的中间步骤单独取出。再用 `relativize` 把每条公式的全称改写为对模型中任意对象 $w$ 判断 $w\in M\to\cdots$，定理 `holds_relativize` 对语法作普通有限归纳，给出它和原语义一致。因而这四项检查都可写在整个模型的一阶成员语言里，无需类真值谓词。

`criticalF` 要求 $c$ 是序数、$j(c)\ne c$ 且 $c$ 以下每个序数固定。在前件 $\delta\in M$、$c\in\delta$ 下，传递性保证这些输入都在函数定义域。`Test.holds_proto` 直接把语句转为 `WeakProto`，`Test.singleSentence` 写成对每个 $\delta$ 否定该条件。

## 三　参数与模型边界

`Responses.obtain_control` 允许先确定一个参数 $p$，再要求某张响应图固定它。具体做法是取一个传递集 $A$ 包含 $\delta,p,\{p\}$，令 $B=A\setminus\{p\}$，$N=A\cup\{B\}$。正则性保证 $B\ne p$ 和 $B\notin A$。$B$ 是 $N$ 中唯一不属于其他成员的元素，故被固定。$p$ 是 $N$ 中除去 $B$ 之后唯一不属于 $B$ 的元素，由成员关系反映和单射性被固定。所有这些对象都是模型里的集合。

`Control.and` 用有序对打包有限多个参数。受控函数的图在请求嵌入之前由模型内部替代构成，关系可由空集与单元素集标志编码。`LocalRows` 只对前序行作要求。一张上图和另一张上图可以各有不同的域，且在它们确定之后才构造可数超滤表。下图的参数请求允许包含这张表。没有要求一张映射提前固定自己推导出来的参数。

一个外部看起来有无穷降链的模型仍在量化范围内。证明里的 $\omega$ 来自模型内部，`WFOn` 在模型自己的集合上要求极小元，归纳谓词有可定义性证明。这里的 `Elementary` 量化外部标准语法树。若模型把某张内部图认作保持内部全部公式的初等图，它特别保持四个固定标准公式。只沿这些固定表达式展开有限次真值递归，就给出上述传递。对于非标准模型，无需反过来把所有外部标准检验升级到内部非标准公式。

按这一边界，检查脚本得到以下结果。

* `finiteZF_no_relFour` 给出每个只按有限名字检验 ZF 公理的任意二元关系模型都不存在通过四个相对化公式的 proto 响应。
* `finiteZF_no_proto` 把测试换为普通有限名字的初等性。它只经前一条和有限变量的转换推出。
* 仓库内 `ZFProves` 是对否定式有一棵有限闭合 tableau 的归纳命题。其规则只有等号路径闭合、成员冲突、添加 ZF 公理、逻辑分解和有新鲜性条件的见证。这里元语言中的存在性证明经可靠性与完备性桥接成立，没有把模型有效性增列为推理规则。

## 四　核验记录

在独立空的构建目录中按依赖次序重编该版本的所有 Lean 模块，包含 `Verify`，再用同一构建目录检查 `ModelAudit.lean`。Lean 4.33.1，开启 `-DwarningAsError=true`。打印的公理列表只有 `propext`、`Classical.choice`、`Quot.sound`。这里有经典元逻辑。模型内部没有选择公理，也没有给定外部良基性。

审计范围内未见含义上的额外假设。该脚本与仓库的编译都没有形式化一个从任意既有哥德尔编码的集合论真值谓词到所有内部公式的通用等价。反证只使用固定有限公式，依赖的桥是上面逐式的、具名的相对化。
