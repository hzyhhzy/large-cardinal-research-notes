# 大基数研究笔记与草稿

[English](README.md) · [仓库首页](../README.zh-CN.md) · [主证明](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md) · [Lean 核验](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/lean/README.md)

主结论是 **ZF 排除单个 proto-Berkeley 基数，因而也排除 Berkeley 和 club Berkeley 基数**。下面的工作分别改动了两处条件。一处只要求特定结构有嵌入，另一处削弱背景集合论的幂集公理。这两个问题都还没有得到反证。

## 1　只检验秩段会怎样

普通 Berkeley 要求每个以该基数为元素的传递集都允许相应的初等自嵌入。rank Berkeley 只检验累积层级 $V_\beta$。主证明需要构造带特定参数的传递集，因此不能直接套用。

**若存在 rank Berkeley 基数，则有任意高的弱 Mahlo 基数。** 给定任意高度，都能在它上方找到一个不可数正则基数 $\kappa$，使其下方的正则基数构成平稳集。这里的“任意高”指在整个序数类中无界。[英文稿第 4 节](Rank-Berkeley-Mahlo.md#4-the-diagonal-iteration)还给出了更强的迭代反射结论。这份推导针对 [Goldberg 的问题 5.2](https://arxiv.org/pdf/2106.05916#page=26)。

- [英文完整证明](Rank-Berkeley-Mahlo.md)在两张嵌入的分歧中最小化较大的像。由此得到 $d(\kappa)=\kappa<e(\kappa)$，且两张图在 $\kappa$ 以下的序数上逐点相同。把任意闭无界集沿 $e$ 搬运，就能在像中找到正则点 $\kappa$。
- [第 105 篇](main/105-exact-od-cut.zh-CN.md)固定一个允许的极限高度 $\nu$，要求两图在 $V_\nu$ 上相同。在文中规定的高度和参数条件下，各次最小化所得上目标的上确界，恰好是不能由序数可定义的部分函数从 $V_{\nu+1}$ 映满的首个序数 $\theta$。外部有一条可数共尾列到达 $\theta$，但用序数和一个 $V_{\nu+1}$ 参数定义不出这样的列。证明依赖[低标签树](programs/low-tag-tree.zh-CN.md)及[同时固定引理](main/85-unselected-tails.zh-CN.md)。
- [反证系列第 45 篇](obstructions/45-ordinal-laver-prediction.zh-CN.md)在最小 rank Berkeley 假设下，对任意给定的序数界，一条固定的序列在同一临界点处可以预言界内任意有限序数元组。不同目标可以用不同的嵌入。
- [带权树秩](obstructions/47-shifted-tree-rank.zh-CN.md)在端点还差一个等号。[第 107 篇](main/107-history-gap.zh-CN.md)说明为什么每一段都有见证，仍无法推出存在同一张图通过所有检验。四份错误推导已[单独撤回](withdrawn/README.md)。

## 2　只削弱幂集公理会怎样

在 ZF 中撤去完整幂集公理，保留分离、替代和强收集。下面两种补回方式都与原 ZF **一阶算术等价**，也都能证明完全相同的递归序为良序。

| 补回的公理 | 目前的结论 |
| --- | --- |
| 只要求可构造宇宙 $L$ 内成立幂集公理 | [内模型证明](main/91-power-in-L.zh-CN.md)。在这套理论中尚未排除 club Berkeley。 |
| 对每个序数，收集它的全部子集为一个集合 | 等价于对每个可良序集合保留幂集。[第 99 篇](main/99-powers-of-ordinals.zh-CN.md)证明它仍与 ZF 一阶算术等价。下述条件模型也满足这个更强的要求。 |

按可证递归良序的序型上确界定义 PTO，两种基础理论与 ZF 的 PTO 相同。**单凭 PTO 相同推不出算术等价。** 这里算术等价来自 $L$ 中可以解释 ZF，而且内外自然数及其运算相同。另加大基数存在公理之后，这一比较就不再适用。详见[英文说明](Power-Set.md)。

[条件模型](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/Restricted-Power-Set.md)的一个充分前提是存在 totally Reinhardt 基数 $\lambda$，另有初等嵌入 $p:V_{\lambda+1}\to V_{H+1}$，满足 $\operatorname{crit}(p)=\lambda$ 和 $p(\lambda)=H$。由此得到一个传递集合模型，其中恰有一个 Berkeley 基数 $\lambda$，并且它是 club Berkeley。起始假设是否相容尚未解决。

这个模型在幂集方面有一个精确分界。

1. [第 95 篇](main/95-ordinal-powers.zh-CN.md)证明，每个序数 $\alpha$ 的内部幂集都存在。
2. [扩展系列第 128 篇](extensions/128-first-theta-exact.zh-CN.md)证明，在这个模型中，首次出现 $\mathcal P(\alpha)$ 能部分满射到每个序数的地方恰好是 $\alpha=\lambda$。这里允许对每个目标各用一个函数。
3. [第 94 篇](main/94-ordinal-tests.zh-CN.md)则从反面证明，只要每个序数的幂集都存在，并且每个这样的幂集都有一个无法部分满射到的序数，就足以排除 proto-Berkeley。这一步不需要完整幂集公理。

## 3　查阅原稿

编号在各系列内独立。早期文中的“尚未排除”反映当时的进度。若与后来的反证冲突，以后者为准。这里的副结果属于纸面推导，Lean 核验范围见[形式化说明](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/lean/README.md)。

| 目录 | 内容 |
| --- | --- |
| [主线编号目录](main/README.md) | 从统一回应到可数超滤检验、弱化幂集与首次分歧。 |
| [早期定义](early/README.md) | 自下标、交叉、吸收、对称塔及统一回应。 |
| [扩展系列](extensions/README.zh-CN.md) | 较强候选、条件模型、赋值与商序。 |
| [独立反证](obstructions/README.md) | 各项假设的局部反证、预言性质和未决等号。 |
| [短程序](programs/README.zh-CN.md) | 有限图、着色规则和小规模证书。直接搜索可能不终止。 |
| [主证明旧稿](proof-drafts/README.md) | 英文早期版本、形式化计划和审计记录。 |
| [撤回稿](withdrawn/README.md) | 误用左分配律的四份草稿和具体反例。 |

一种公理被反证，仍可以留下有用的条件推导。证明本身用了错误等式，则不能再把该推导作为依据。两类材料分开存放。
