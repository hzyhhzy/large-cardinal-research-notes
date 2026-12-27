# 有向图、强公理与短程序

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

## 历史方案及条件结论

[Glint](glint.zh-CN.md) · [Python](glint.py) · [六点核验](example_glint.py) 是目前更短的一种。每点一支额外箭头，同一张图分别在看得见和看不见箭头时反复着色。沿箭头走一步必须保持后一种颜色。最小图长的第一项恰为 6，总停机等价于带一个 Reinhardt 嵌入的 $\mathsf{ZF}(j)$ 对具体停机断言可靠。

[Prism](prism.zh-CN.md) · [Python](prism.py) · [五点与六点核验](example_prism.py) 将箭头改成二维表，前面有连边的行也必须保留。第一项是 5。读回的 $\mathsf{ZF}(J)$ 有按所有序数索引的自嵌入，每张图保持此前整段图族所定义的谓词。它能对每个给定序数长度证明相应截短理论有传递集合模型，包括真正的 $\omega$ 长度。若 Prism 总停机，就最终严格超过 Glint。

[Weave](weave.zh-CN.md) · [Python](weave.py) · [核验](example_weave.py) 用词作行号。比较图能把哪些点送进指定范围时，只看首个不同位置。至于某行读出哪些旧箭头，必须每一位都相同或有边。这避免直接列出无界高图。第 $k+1$ 层给出第 $k$ 层的传递集合模型，其中第 1 层是 Prism。默认宽度与输入一起增长，若总停机就最终严格超过任意固定宽度的版本。

**全序数之后再加一行的方案已被排除。** 见[统一列举障碍](../extensions/104-no-listed-rows.zh-CN.md)及[各版边界](listed-boundary.zh-CN.md)。只要某张非平凡自图保持一张完整列出无界多个临界点的高图表，就与可数超滤检测冲突。以下各版的无界输入证书因而不可能存在，有限小例子只用于核验机制。

* [Rim](rim.zh-CN.md) · [Python](rim.py) · [核验](example_rim.py) 把最前面的连续满行移到可见顺序的末端。
* [Facet](facet.zh-CN.md) · [Python](facet.py) · [核验](example_facet.py) 用长度 $k$ 的词，按字典序保留较早的图。$k\ge2$ 及随输入增长的版本均受阻。$k=1$ 给 Prism。
* [Scatter](scatter.zh-CN.md) · [Python](scatter.py) · [核验](example_scatter.py) 读出内部任意有限长度的序数词。
* [Canopy](canopy.zh-CN.md) · [Python](canopy.py) · [编码核验](canopy_compare.py) 按分叉递归比较较早行。用有限集合编码有重复子树的项。
* [Glyph](glyph.zh-CN.md) · [Python](glyph.py) · [编码核验](glyph_compare.py) 额外按指定成员分组，标签自己也能是树。中间试验 [Duet](duet.py) 只分两组。
* [Rib](rib.zh-CN.md) · [Python](rib.py) · [编码核验](rib_compare.py) 只从每行的两叉形状读出递归标签和有序列，去掉标记及逐行添元素的检查。

以下是另几种不同的方向，尤其是每次只提供所需图的存在性，没有自动得到同时选取整张无界表的结论。

[Vault 的完整规则与推导](vault.zh-CN.md) · [Python](vault.py) · [前两项核验](example_vault.py)

> 对一张向较小编号连边的图给点对上色。在固定区间里找一个保持旧颜色的映射。选定一列，从像点开始把这一列遮住，要求剩下的格子仍然出现过全部旧颜色。

令 $T=\mathsf{ZF}+$ 存在一个 totally Reinhardt 基数。纸面推导给出 $D(1)=6$、$D(2)=257$，以及

$$
D\text{ 处处有定义}\iff T\text{ 对具体停机断言可靠}.
$$

若有无界多个输入有解，$D$ 最终严格支配 $T$ 连同全部真 $\Pi^0_1$ 句可证全的每个程序。尚未证明 $T$ 一致或此搜索无条件停机。这个规则只在一个固定的封闭高度内搬运。原先的全高度 Berkeley 目标已有反证。

[Seal](seal.zh-CN.md) · [额外的 Python 检查](seal.py) 把单列条件改为 $l$ 张图之间的有限层吸收。它与 [S₂](../extensions/80-predicate-window.zh-CN.md) 及同一要求的有限长度版本精确对接。每多一张图就得到上一层的传递模型，若总停机便最终严格支配前一版。取图的张数随输入一起增加，又得到一个同时超过每个固定层的条件结论。前两项仍为 6 和 257。

[Strand](strand.zh-CN.md) · [Python](strand.py) 把图列长度参数整个删去。每个旧点有一张映射，每条边约束两张图。读回的长度直接是强不可达高度 $\lambda$，整行作为一个集合存在。它可以在理论内处理以输入为图列长度的有限版。

[Restart](restart.zh-CN.md) · [Python](restart.py) 再让每份回应可以回头作为新出发点，对应[第 81 篇](../extensions/81-returning-rows.zh-CN.md)的 $W$。这使得在理论内部可以统一处理 Strand。它没有把正规共同支持加进来。

[Span](span.zh-CN.md) · [Python](span.py) 是另一条跨高度路线。对两个区间分别算无标记颜色，取一个旧区限制不变、后续目标随时可扩大的映射。它对接[第 89 篇](../extensions/89-cross-rank.zh-CN.md)的 $Z$，并在条件上最终超过单列版。这里没有比较它与 Restart 的高低。

**历史版本的状态已经改变。** 见[单点反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)、[模型与有限公式复核](model-check.zh-CN.md)。按该反证，一套有限规则若能从无界多个输入有解读回一个 ZF 加 Berkeley 模型，就只能在有界多个输入有解。下文所有以 Berkeley、club Berkeley 或更强的多点版为背景的旧结果都保留为失效路线的研究记录。显式小证书依然有效。早期笔记中的未决判断以此处为准。

[最简图规则](arrow.zh-CN.md)、[宇宙与图](worlds.zh-CN.md)、[可固定区间](cuts.zh-CN.md)、[平稳多个局部模型](stationary.zh-CN.md)、[高处挑战反射](shrewd.zh-CN.md) 各自采用局部对象。凡涉及一个完整 ZF 加 Berkeley 模型的部分同样受阻。

## 历史版本的生成步骤

**最简的生成步骤**见 [ink.py](ink.py) 和[完整规则](ink.zh-CN.md)。在一张只向低号连边的有限图上，给每个点一个入场轮。起初点对颜色只看是否同一点和是否有边。以后每轮只更新一张颜色表。

> 对每个中点 $z$，记下从 $z$ 到 $x,y$ 的两种旧颜色，再记下哪些已知点指向 $z$。把这些三元组组成一个集合，就是 $(x,y)$ 的新颜色。

另一种写法见 [agree.py](agree.py) 和[两图比较](agree.zh-CN.md)。初图为原图与恒等图。一轮可以产生多张新图，但只用一种比较。

> 两图是否都有边 $x\to y$？是否有同一个允许点能沿两图分别到 $x,y$？当两问的答案相同时，就在新图中画出 $x\to y$。

配上首见证、对角线写回和局部移动，得到与 **ZF 加 Berkeley 基数** 的算术可靠性精确对应的有限搜索。这些程序不调用 Laver 表、LTY、证明枚举或公理表。规则确实受初等嵌入启发，证明会把从一个点出发的边解释为集合成员。仍需搜索整张有限图，和 Laver 表那样简短的直接数值递推还有距离。

## 历史版本的条件结论

对正整数 $n$，输出满足规定的最小行数 $D(n)$。令 $B=\mathsf{ZF}+\text{存在 Berkeley 基数}$，下面几个程序都给出相同形式的纸面定理

$$
D\text{ 处处停机}\iff B\text{ 证明的所有具体停机断言为真}.
$$

若处处停机，它最终严格超过 $B$ 可证全的每一个确定性数值程序，允许另外加入全部真 $\Pi^0_1$ 算术句。存在 $B$ 的传递集合模型是充分条件。若 $B$ 对具体停机断言可靠，程序就确实完全停机，而 $B$ 本身无法证明这一点，否则上述增长结论用在程序自身便矛盾。这些结论在标准自然数上比较，不预设已经知道 $B$ 一致。

| 程序 | 生成机制 | 已核验 |
| --- | --- | --- |
| [ink](ink.py) | [一张颜色表](ink.zh-CN.md) | [首两项恰为 5 和 64](example_ink.py) |
| [agree](agree.py) | [两问比较](agree.zh-CN.md) | [首项 5，第二项至多 27](example_agree.py) |
| [flip](flip.py) | [二图翻边](flip.zh-CN.md) | [首项 5，第二项至多 28](example_flip.py) |
| [sprout](sprout.py) | [三图](sprout.zh-CN.md) | [首项 5，第二项至多 24](example_sprout.py) |
| [fan](fan.py) | [四图](fan.zh-CN.md) | [首项 5，第二项至多 20](example_fan.py) |
| [mesh](mesh.py) | [布尔矩阵](mesh.zh-CN.md) | [首项 3](example_mesh.py) |
| [dart](dart.py) | [元组染色](dart.zh-CN.md) · [逐项复核](dart-audit.zh-CN.md) | [首项 20](example_dart.py) |

首项小不表示增长率低。Ink 从第二轮起每轮至少再套一层指数。若 $e_0(x)=x,\ e_{i+1}(x)=2^{e_i(x)}$，则在有解的正整数输入上 $D(n)\ge e_{n-1}(n+4)$。

## 已受阻的单个 club Berkeley 版本

[club.py](club.py) 保持 Ink 的颜色递推。每个未被界住的旧行都要能逼近某个移动的首个变化位置，允许逐行选择不同移动。[纸面证明](club.zh-CN.md)给出与 **ZF 加存在一个 club Berkeley 基数** 的算术 $\Sigma^0_1$ 可靠性的等价，以及相应的程序增长下界。未断言它能推出前述 $B$ 的传递模型，也不要求另一个 Berkeley 基数。

[前两项](example_club.py)恰为 $6,256$。从 $n=2$ 起有 $D_c(n)\ge e_{n-1}(n+6)$。

## 共同证明与增长尺度

* [布尔矩阵第 3 至 6 节](mesh.zh-CN.md)给出从有限图恢复关系运算、ZF、初等自图和停机记录的主要证明。
* [对角子列回读](zf-readback.zh-CN.md)说明在 ZF 内怎样用可枚举的算术测试取代部分文稿中作为简写的外部非主超积，并解释列方向和固定输入的真图模板。
* [同一输入上的整批下界](depth.zh-CN.md)同时覆盖程序号、输入和闭项深度都可随 $n$ 线性增长的一批证得停机的清单。反向参数转换的总性在 ZF 内已经可证。这里衡量的是 Herbrand 展开深度，普通证明的符号长度另作处理。

## 暂停作为正面候选的旧增强

[第 63 篇的可数检测论证](../main/63-countable-test.zh-CN.md)和[第 64 篇的后果](../main/64-two-berkeley.zh-CN.md)正在交叉审计。按该论证，一张足够高的向外图临界点为 $h$ 时，不能同时在该高度接受任意参数且临界点更低的自图。由此连两个不同 Berkeley 基数都受阻。两图吸收、$P_2$ 等也受同一障碍。所以下列版本只保留为机制和反例的研究记录。不同输入有显式小证书并不保证总停机。

| 程序与文稿 | 别处待审计的额外原则 | 小输入 |
| --- | --- | --- |
| [bands](bands.py) · [每个区间可首动](bands.zh-CN.md) | ZF 加真类多个 Berkeley | [5，第二项至多 28](example_bands.py) |
| [ladder](ladder.py) · [递归层级](ladder.zh-CN.md) | ZF 加 $\exists h>\omega\,P_h(h)$ | [6，第二项至多 59](example_ladder.py) |
| [pack](pack.py) · [同一临界点的有限列](pack.zh-CN.md) | ZF 加任意固定有限长的吸收列，按公理模式 | [6，第二项至多 73](example_pack.py) |
| [rail](rail.py) · [一整行](rail.zh-CN.md) | ZF 加 $\exists h>0\,A_h(h)$，一行按自己长度编号 | [6，第二项至多 77](example_rail.py) |
| [crest](crest.py) · [平稳端点](crest.zh-CN.md) | ZF 加 $\exists h>0\,A^s(h)$，每次各取一行 | [6，第二项至多 88](example_crest.py) |

### 早期高处表版本

| 程序与文稿 | 理论 | 首项 |
| --- | --- | --- |
| [slab](slab.py) · [场地法](dart.zh-CN.md) · [平稳性与支配](arc.zh-CN.md) | ZF 加分离平稳高表 $\mathsf R_{\rm high}$ | [至多 35](example_slab.py) |
| [arc](arc.py) · [文稿](arc.zh-CN.md) | 与 slab 同一理论，用秩截断 | [至多 39](example_arc.py) |
| [surge](surge.py) · [文稿](rise.zh-CN.md) | ZF 加自下标严格跳跃高表 | [至多 17](example_surge.py) |
| [rays](rays.py) · [rise](rise.py) · [文稿](rise.zh-CN.md) | ZF 加严格跳跃高表 | [至多 35](example_rays.py) 和 [17](example_rise.py) |

以上高处表涉及吸收及相关临界点条件，依[第 64 篇](../main/64-two-berkeley.zh-CN.md)暂停作为正面候选。

## 早期可对照的方案

| 程序 | 论文笔记 | 对应假设 |
| --- | --- | --- |
| [rows](rows.py) | [两点染色](rows.zh-CN.md) | ZFC 加 I3 |
| [triangle](triangle.py) | [单箭头](triangle.zh-CN.md) | ZF 的 Reinhardt 谓词版 |
| [levels](levels.py) · [gaps](gaps.py) | [分层](levels.zh-CN.md) · [缺口](gaps.zh-CN.md) | 自下标 club Berkeley |
| [absorb](absorb.py) | [单行](absorb.zh-CN.md) | 一行有共同临界点的类嵌入，同行吸收 |

单箭头版和分层版复用了两点染色的关系表达式读值法。Dart 和 Slab 用点列直接读出各个固定公式，另见 [Dart 的逐项复核](dart-audit.zh-CN.md)。同一 Berkeley 假设下还有 [Twig](twig.zh-CN.md)、[Mesh](mesh.zh-CN.md) 和 [Hem](hem.zh-CN.md) 等不同的有限证书。

## 已排除的旧版本

[tower](tower.zh-CN.md)、[short](short.zh-CN.md)、[family](family.zh-CN.md)、[high](high.zh-CN.md) 以及 branch、trail、loom 等等价或更强分支保留作失败记录。它们要求后行临界点落在先前所保行的指定端点上，或另外要求统一、相交的端点。因[第 47 篇的反证](../main/47-no-tower.zh-CN.md)，这类证书不能在任意大输入上存在。小证书通过不代表相应函数完全停机。

## 核验

在此目录运行下面几个命令，只调用各自的有限检查器。每项见证都已明确给出，脚本不搜索整张表。

~~~text
python -B example_vault.py
python -B example_strand.py
python -B example_span.py
python -B example_ink.py
python -B example_club.py
python -B example_agree.py
python -B example_flip.py
python -B example_dart.py
~~~

需要无界整数、任意栈和容器的穷举代码是理想化算法定义，普通 CPython 不适于直接运行主搜索。
