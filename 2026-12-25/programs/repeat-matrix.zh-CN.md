# 有限积测度的提升律有相干序列模型

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这一篇核查[混合元数的线程法](root-arrays.zh-CN.md)用到的**抽象滤子表**。结论是单独这条纯组合提升律不足以反证高处自图。下文的模型使用 ZFC 与一条长相干正规测度序列，并未构造任何原来的自图。

## 1. 背景

取 $\kappa$，给定各个 $b\le\kappa$ 上的相干正规测度序列

$$
\vec U=\langle U_{b,\alpha}:b\le\kappa,\ \alpha<o(b)\rangle
$$

且 $o(\kappa)>2^\kappa$。具体可以取 GCH 与 $o(\kappa)=\kappa^{++}$。空测度列允许出现。相干性的意思是沿 $U_{b,\alpha}$ 的规范超幂 $j$ 搬运 $\vec U$，再取 $b$ 这一行，得到原来 $b$ 行在 $\alpha$ 前的初段。

这与 [Jech 与 Witzany，Full Reflection at a Measurable Cardinal，第 3–4 页](https://arxiv.org/pdf/math/9302202#page=3) 的定义一致。其命题 1.3 与其后的讨论说明如何在高 Mitchell 阶的背景下取得所需的相干序列。该文还介绍了通常的一阶重复点。这里对所有有限积同时使用同一个计数论证。

## 2. 多层有限积重复点

令 $R^1_b=o(b)$。递归地，$\alpha\in R^{m+1}_b$ 当且仅当 $\alpha\in R^m_b$ 且对所有正整数 $k$ 满足

$$
A\in U_{b,\alpha}^{\otimes k}
\ \Longrightarrow\
\exists\beta\in R^m_b\cap\alpha\quad A\in U_{b,\beta}^{\otimes k}.
$$

$\otimes$ 的方向采用[第 1 节定义](root-arrays.zh-CN.md)，元组严格递增。

在 $\kappa$ 行，从 $R^m_\kappa$ 到 $R^{m+1}_\kappa$ 删除的每个 $\alpha$ 都是某一对 $(k,A)$ 的首次出现。不同 $\alpha$ 对应的首次出现集合不交，而所有这样的对一共只有 $2^\kappa$ 个。合并所有有限步，仍至多删去 $2^\kappa$ 个指标。所以

$$
\bigcap_{1\le m<\omega}R^m_\kappa\ne\varnothing.
$$

若再假设 $\operatorname{cf}(o(\kappa))>2^\kappa$，该交集含一个尾部。

## 3. 与自图所得表相同的提升律

定义

$$
\mathcal H_{b,m,k}
=\bigcap_{\alpha\in R^m_b}U_{b,\alpha}^{\otimes k}.
$$

照旧约定空交为全幂集。对上一节交集内任意 $\alpha_*$，单一正规测度 $U_{\kappa,\alpha_*}$ 的所有有限次积分别包含顶行的全部相应滤子。

给每个 $b<c\le\kappa$ 一个 $A_b\in\mathcal H_{b,m,k}$。置

$$
A'=\{(u,b):b<c,\ u\in A_b\}.
$$

则

$$
\boxed{A'\in\mathcal H_{c,m+1,k+1}.}
$$

取 $\alpha\in R^{m+1}_c$，沿 $D=U_{c,\alpha}$ 的规范超幂 $j:V\to M$ 搬运。相干性给出 $j(\vec U)$ 的 $c$ 行，正是原行截至 $\alpha$ 的初段。$M$ 对 $[c]^k$ 的幂集正确，因为 $j(A)\cap[c]^k=A$。因而有限步的 $R^m$ 在该初段内计算正确。每个指标的保留条件只查其前段，所以

$$
j(\vec A)(c)\in\bigcap_{\beta\in R^m_c\cap\alpha}U_{c,\beta}^{\otimes k}.
$$

右端包含于 $D^{\otimes k}$。否则取那个未进入 $D^{\otimes k}$ 的集合的补集，用第 2 节定义找到相应 $\beta$，就会与原交集中的成员资格矛盾。

由于 $D$ 正规，超幂里的恒等函数类正是 $c$，故对 $u\in[c]^k$ 有

$$
u\in j(\vec A)(c)\iff\{b<c:u\in A_b\}\in D.
$$

因此 $A'\in D^{\otimes(k+1)}$，对所有 $\alpha$ 如此。

## 4. 哪一步必须调用真自图

这里已经有顶行共同正规测度、每行测度候选随标记数递减、任意有限积、任意集合列的逐层提升。候选处要求超幂目标上整个 $c$ 行与外部滤子表的定义相符，仍能满足。若只调用这些事实，加上初始共同测度给出的任意 Ramsey 齐次化，就必须同样适用于这套相干序列。

真自图还给出更强的事实。沿候选 $s$ 搬运**完整的测度家族**时，若所用标记都固定，则在 $c=\operatorname{crit}(s)$ 处得到的家族本身含有 $U_s$。相干序列超幂在 $c$ 处只含先前的测度，$U_{c,\alpha}$ 并不在该初段里。所有有限积交都无法读出这一区别。后续要使用这一层的额外信息，或直接保留原图。
