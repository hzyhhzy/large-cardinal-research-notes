# 17　预测不能绕回原点，也不能只靠少数固定判准

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这里进一步检验[第 16 篇](16-double-graph.zh-CN.md)。甚至不需要第二条有向图规则。把一族称为可继续的，指它是满足[第 14 篇](14-just-a-chain.zh-CN.md)第一条的非空平稳集族。记

$$
\operatorname{Pos}(\mathscr B)=
\{S\subseteq L:\exists B\in\mathscr B\ (B\subseteq S)\}.
$$

若 $\mathscr C$ 有一张局部表 $w=\langle w_d:d<L\rangle$，对每个 $S\subseteq L$，都能在 $\mathscr C$ 大集上正确预测 $S$ 是否属于 $\mathscr B$，写作 $\mathscr C\succ_w\mathscr B$。表也可改为预测 $\operatorname{Pos}(\mathscr B)$，后文相同。

## 17.1　一个严格不等式

给 $p\subseteq V_L$，令 $m_{\mathscr B}(p)$ 为如下链的最小首标号。链用一批平稳位置 $D$ 编号，$D\in\operatorname{Pos}(\mathscr B)$，链的各图是 $(V_L,\in,p)$ 的初等自图，同行吸收并把首标号送到对应位置。存在性来自第一条。最小值只选一个序数，并没有选择整行。

若 $\mathscr C\succ_w\mathscr B$，并且 $p$ 的代码足以让每条保持 $p$ 的链也保持 $w$ 这张表的记录，则

$$
\boxed{m_{\mathscr B}(p)<m_{\mathscr C}(p).}
$$

取一条达到右侧最小值的链。每个 $k_i$ 固定一个 $\mathscr C$ 正集的尾段，而且在那些位置固定 $w_d$。按[第 16 篇](16-double-graph.zh-CN.md)的真值反射，$k_i^+$ 对 $(V_{L+1},\in,\mathscr B)$ 初等，且保持 $p$。左侧最小值在该结构中由 $p$ 唯一确定，因而被全部 $k_i$ 固定。右侧首标号被送到无界高处，故左侧必严格小于它。

若 $\operatorname{Pos}(\mathscr B)\subseteq\operatorname{Pos}(\mathscr C)$，则任意 $p$ 都有 $m_{\mathscr C}(p)\le m_{\mathscr B}(p)$，所以这种预测不可能。特别地，一个族不能预测另一个具有相同正集的族。

## 17.2　逆链的精确限制

若有已给出的

$$
\mathscr B_0\succ_{w_0}\mathscr B_1
\succ_{w_1}\mathscr B_2\succ_{w_2}\cdots ,
$$

则把全部 $w_n$ 编入一个 $p\subseteq V_L$，只用自然数标记即可。上一节给出一条严格递减的序数列。因此不存在这样的带表逆链，特别不存在有限环。

这并未声称裸关系 $\exists w\ (\mathscr C\succ_w\mathscr B)$ 已经在 ZF 中良基。仅从每个点还有前驱，未必能实际逐次挑出一列族及其见证表。

## 17.3　不用假设有一张表同时回答所有问题

任给一列 $\langle\mathscr B_i:i<L\rangle$ 的候选族，把所有成员关系合并到一个 $Z\subseteq\mathcal P(L)$。例如取一个规范的序数配对，将 $S$ 编成 $\{\langle 0,\xi\rangle:\xi\in S\}$，再放入不同标签的 $\langle 1,i\rangle$。可用先按最大分量再按字典序排列的配对，它在每个封闭高度 $d$ 满足两分量均小于 $d$ 当且仅当配对码小于 $d$。

若第 16 篇的 $J_{\rm pred}(L)$ 成立，对这个单个 $Z$ 取一份回答族 $\mathscr C$ 及预测表。对每个 $i<L$，只在 $d>i$ 的封闭位置解码，就得到 $\mathscr C\succ_{w_i}\mathscr B_i$。故新族的正集判准不与名单中任一个相同，且任何旧族的全部正集都不可能被新族包含。这里没有对多个 $Z$ 同时作选择。

若把预测输入扩大为任意 $Z\subseteq V_{L+1}$，结论还可把下标 $i<L$ 扩大为 $X\subseteq V_L$。把 $X$ 和 $S$ 用有限标记并成一个 $V_L$ 子集，提取 $w_X$ 时在 $d$ 处用 $X\cap V_d$ 作下标即可。于是所有候选族的正集判准甚至不能由 $V_{L+1}$ 的一个子集满射列尽。

这些结论说的是一批彼此有别的判断方式，不是给不同输入挑出了一张同时存在的选择函数。尤其第 1 节的 $m_{\mathscr B}(p)$ 不给一条链的序数轨迹。给出最小首标号和逐点选好整条轨迹之间有实质区别。
