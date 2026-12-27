# 不连续投影的支撑障碍

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [01](01-continuous-projections.md) 中的 $Z=X^\omega,D_X,U,Q,V_a$ 及 $P$ 的记号。本文的主要结论在 **ZF + DC** 中，不涉及完美集定理。仅要求 $Z$ 不是实数的满射像。对 $X=W$ 这由 $\mathcal P(\mathbb R)\subseteq W\hookrightarrow Z$ 及 Cantor 对角化保证。

## 1　局部支撑不能有最大者

给 $f:Z\to Z$，置 $Y_a=f[a^\omega]$，按 $b\mapsto f[b]$ 推前 $Q$。若得到正规细超滤子，则对每个统一给出的非空多值关系

$$
                     R:Z^n\to\mathcal P(Z)\setminus\{\varnothing\}
$$

必有

$$
             U\text{-几乎所有 }a\quad
             \forall \vec y\in Y_a^n\quad R(\vec y)\cap Y_a\ne\varnothing. \tag{1}
$$

证明与 [01 §2](01-continuous-projections.md) 类似。对每个固定有限元组，遇到其应答集的事件均大，只需为这个元组单独取一个应答。逐坐标对角交后，几乎所有 $c=f[b]$ 都为 $c$ 内每个元组同时提供某个应答。于是几乎每个 $a$ 在局部的几乎所有 $b$ 上也如此。给定任意 $\vec y\in Y_a^n$，用局部细性及有限交找一个 $b$ 使其在 $c$ 中出现即可。不曾统一选择应答。取单值时得到封闭性。对任何模型内给定的可数族可再用 $U$ 的可数完备性，同时得到这些结论。特别是对固定可数语言结构，几乎所有 $Y_a$ 是初等子结构，由 Tarski–Vaught 判据逐式应用 (1)。

**推论。** 对每个统一给定的 $T:Z^n\to\mathcal P(X)$，在 $U$-几乎所有 $a$ 上，不存在 $\vec y\in Y_a^n$ 满足

$$
                a\subseteq T(\vec y),\qquad f[T(\vec y)^\omega]\ne Z.     \tag{2}
$$

因为若像非全，就取应答集为它的补，其他情形取整个 $Z$。满足 (2) 的元组使得 $Y_a\subseteq f[T(\vec y)^\omega]$，违反 (1)。

对 $T$ 的值只要空或可由 $\mathbb R$ 满射，右侧条件自动成立。固定一个满射 $\mathbb R\to T(\vec y)$，逐项取值并用可数选择，即得 $\mathbb R\to T(\vec y)^\omega$ 的满射。这里没有要求对元组同时选满射。

## 2　小纤维及连续选择的排除

**定理。** 假设 $U$ 细且可数完备。以下任一情形均排除正规细推前。

1. 对每个 $y$，$f^{-1}(\{y\})$ 为空或可由实数满射。
2. 更一般地，存在 $E\subseteq Z$ 使 $\{\operatorname{ran}(x):x\in E\}\in U$，且对 $f\restriction E$ 有第 1 条的纤维条件。
3. $U$ 还正规，存在有限个连续预处理 $p_0,\dots,p_{n-1}$，及任意函数 $d:Z^n\to Z$，对每个 $x$ 有

$$
       x=d(f(p_0(x)),\ldots,f(p_{n-1}(x))).
$$

特别是这适用于拥有连续右逆的任意满射，映射本身可以不连续。

第 1 条是第 2 条的特例，取 $E=Z$。对第 2 条令

$$
                  T(y)=\bigcup\{\operatorname{ran}(x):x\in E,\ f(x)=y\}.
$$

它的非空值都可由实数满射。对每个好 $a=\operatorname{ran}(x)$ 有 $x\in a^\omega$，故 $y=f(x)\in Y_a$，且 $a\subseteq T(y)$。这正违反 (2)。

第 3 条用 $T(\vec y)=\operatorname{ran}(d(\vec y))$。连续性和正规性使每个 $p_i[a^\omega]\subseteq a^\omega$ 几乎处处，见 [01 §2](01-continuous-projections.md)。取一条 $x$ 枚举 $a$ 则 $\vec y=(f(p_i(x)))_{i<n}$ 正是禁止的元组。这里若 $U$ 为外部 club 的限制，则 $p_i$ 甚至可取外部连续函数，只要 $d$ 仍在模型内。因为闭包的所有操作都在外部，故内部断言“存在这样的元组”包含外部 club。外部的 $d$ 一般不能代替内部的 $d$。

也可只要求某个 $T$ 的禁止元组在 $U$-正集上出现。本节没有假定 $f$ 属于特定的描述集合论点类，代价是需要有相应可解码性。

## 3　对所有投影的必要条件

仍设推前正规细。由 (2)，几乎每个 $a$ 的每个枚举 $x$ 都满足

$$
 f\left[\left(\bigcup_{z\,:\,f(z)=f(x)}\operatorname{ran}(z)\right)^\omega\right]=Z.
$$

即同一输出的全部原像符号必须足够多，足以再次覆盖整个目标。这个条件对很多冗余编码也不是空的。例如若 $f$ 忽略所有奇坐标，原像符号可以遍历 $X$，但第 2 节第 3 条的预处理仍能排除偶坐标投影。另一方面若 $f$ 在每个纤维都任意加上大量无关的冗余符号，第 2 节第 2 条有时可只在一部分原像上测试。

真正有用的候选必须同时逃过 [01](01-continuous-projections.md) 的拓扑障碍与本稿的支撑障碍。尚未得到任意满射都失败的结论。
