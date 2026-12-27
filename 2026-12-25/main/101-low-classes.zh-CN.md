# 101　若 Berkeley 之下已缺幂集，必有连序数乘一个集合也编不完的低秩真类

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

在去掉幂集但有完整收集的 ZF 中，设 $B(h)$ 成立，即 $h$ 不可数正则且秩低于 $h$ 的集合都不能共尾映到 $h$。按[第 92 篇](92-bounded-witnesses.zh-CN.md)，Berkeley $\lambda$ 之下有无界多个这样的 $h$。

**低秩类引理。** 设由某个公式（可带集合参数）定义的类 $\mathcal C$ 的所有元素有共同的秩界 $\xi<h$。若有一个集合 $D$ 以及一个可定义的部分满射

$$
F:\mathrm{Ord}\times D\rightharpoonup\mathcal C,
$$

则 $\mathcal C$ 是集合。$D$ 的秩没有限制。

**证明。** 对每个 $x\in\mathcal C$ 取最早出现的序数

$$
m(x)=\min\{\alpha:\exists d\in D\ F(\alpha,d)=x\}.
$$

若这些序数无界，则可取最小的 $h$ 个不同值，按顺序记作 $s_\nu$，$\nu<h$。这是对序数作递归，不需要选择原像。由收集存在一个集合 $E\subseteq\mathcal C$ 使每个 $s_\nu$ 至少出现一次。分离后只保留这些值所对应的元素，则

$$
x\longmapsto\text{使 }s_\nu=m(x)\text{ 的 }\nu
$$

将 $E$ 映满 $h$，与 $\operatorname{rank}(E)<h$ 矛盾。因此全部名字都有统一的序数界。由分离和替代得到 $\mathcal C$。证毕。

**推论 1。** 对给定的 Berkeley $\lambda$，每个 $\xi<\lambda$ 上若有任意固定集合 $D$ 及可定义的 $\mathrm{Ord}\times D$ 名字系统涵盖所有 $\xi$ 的子集，那么 $\mathcal P(\xi)$ 存在。这里允许 $D$ 随 $\xi$ 改变，针对每条给定的公式分别使用引理。

**推论 2。** 若 $\epsilon<\lambda$，$\epsilon$ 是 proto-Berkeley 而 $\lambda$ 是 Berkeley，则某个 $\xi<\lambda$ 上有一类序数子集连这样的名字也不可能有。否则每个 $\mathcal P(\xi)$ 都存在，与[第 94 篇第六节](94-ordinal-tests.zh-CN.md)矛盾。精确地，取 $\epsilon$ 以上一个 $B(h)$ 高度，已有某个 $\xi<h$ 使 $\mathcal P(\xi)$ 不存在。其全部子集所成的类便适用本引理的逆否命题。

**推论 3。** 若宇宙有一个可定义的 $\mathrm{Ord}\times D$ 编号，则每个 $\xi<\lambda$ 都有 $V_\xi$。直接把引理用于全部秩小于 $\xi$ 的对象。按替代和并集还得到 $V_\lambda$。因此在这样一种背景中至多有一个 Berkeley。若再给出 $V=L(D,A)$，其中底集 $D$ 传递且每个元素秩低于 $\lambda$，$A\subseteq D$，正则 Berkeley 已不可能。确实 $D\subseteq V_\lambda$ 可作一个谓词，连同 $A$ 一并以有限标签编码成 $P\subseteq V_\lambda$。于是整个 $L(D,A)$ 包含在 $L(V_\lambda,P)$，与[第 100 篇](100-regular-condensation.zh-CN.md)冲突。

**另一种表述。** 对秩有共同严格上界低于 $h$ 的真类 $\mathcal C$，不可能有可定义的类函数 $\mathcal C\to h$ 共尾，仍可用收集在 $h$ 个输入上取出低秩见证。此处“真类”不可自动理解为有任意大序数的可定义满射像。在无幂集背景下二者完全可能分离。
