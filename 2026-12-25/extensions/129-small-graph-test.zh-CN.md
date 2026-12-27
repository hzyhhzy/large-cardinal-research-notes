# 129　任意模型中的集合限制判准

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[第 128 篇](128-first-theta-exact.zh-CN.md)用的是一个外部正模型。本篇把正模型内部真正足够的组合条件分离出来。记 $T_{\rm ord}$ 为 ZF 删幂集、保留完整收集、另加每个序数的幂集存在。

固定 $\delta$。为避免把一切初等自图当作一个集合，以下的限制条件都指存在有限张实际表，且任何**包含完整表并固定参数**的传递集初等自图都要满足条件。可把要求固定、要求含有的对象合成一项 $p$。在传递的 $y\ni p$ 上添 $y,\{y,p\}$，唯一顶端项迫使所取自图固定整项 $p$。因此 $\delta$ 是 proto-Berkeley 时，任何单次这样的挑战都能得到临界点低于 $\delta$ 的回应。

## 1　直接判准

对序数 $\eta>\delta$，一份限制资料由参数 $p$ 和集合

$$
 G\subseteq\{u:u\text{ 是 }\mathcal P(\eta)\text{ 的自映射}\}
$$

组成。要求在固定资料的所有上述回应 $t$ 中都有 $t\restriction\mathcal P(\eta)\in G$。不要求 $\mathcal P(\eta)$ 的所有自映射构成集合。

由 $\eta,G$ 计算一个序数 $L(\eta,G)>\eta$。具体算法与第 128 篇第 3 节单轮相同。对 $i\le\eta$ 只收集由 $u\in G$ 和 $\beta<\eta$ 给出的真实超滤

$$
 \{A\subseteq i:\beta\in u(A)\}.
$$

递归令 $\theta_i$ 严格超过这批超滤中所有有定义的 $\operatorname{otp}((\prod_{\xi<i}\theta_\xi)/D)$，取该文的规范公式。令 $L(\eta,G)$ 同时严格大于 $\eta$ 和全部 $\theta_i$。

**定理。** 在 $T_{\rm ord}$ 中，设 $\delta$ 是 proto-Berkeley，$\eta_0>\delta$。若有一列

$$
 (\eta_n,p_n,G_n)_{n<\omega}
$$

每项是上述资料，且 $\eta_{n+1}\ge L(\eta_n,G_n)$，则 $\mathcal P(\delta)$ 的某个子集能满射到 $\eta_0$。

证明沿用第 128 篇第 3–7 节。确认其中只涉及外部模型的地方均可去掉：

1. 相关表已经是给定的集合列，无需先得到覆盖函数。第 3 节的 $\Omega_n$ 换成这里的 $\eta_n$，$\Omega_*=\sup_n\eta_n$。
2. 对所有实际需要的表作传递闭包。移动引理中要保持各个乘积、商长度、比较集、截段、各图不动点集的求值。它们在给定的集合输入上都能取成实际运算表。将这些表、全体 $Q_a,T_a,m_a$ 及给定资料列作为参数即可。对实际回应 $t$ 使用的 $\mathcal U_i^n$ 已覆盖其导出超滤，因为 $t\restriction\mathcal P(\eta_n)\in G_n$。自然数不动，故对每一项资料均适用。
3. 现在 $t$ 本身是当前宇宙内的集合，$t\restriction\Omega_*$ 与实际计算的整列 $w_n$ 都存在。取所需参数时，$a,F$ 或贪心覆盖序列可以直接指定。无需外部可定义性。第 128 篇其余同迹与贪心覆盖步骤照用。证毕。

因此，要使 $\Theta(\mathcal P(\delta))$ 不存在，只须从每个起点都能得到一列资料。

## 2　给每个序数幂集一个覆盖的充分条件

设 $X$ 是固定集合。假设有固定的参数 $p_*$ 和一个集合 $\mathcal A$，使对所有包含完整表并固定指定参数的回应 $t$ 都有

$$
 t(X)=X,\qquad t\restriction X\in\mathcal A .
$$

以下两个例子均不含选择。

* 若 $V_{\delta+1}$ 存在，可取 $X=V_{\delta+1}$。图 $t\restriction V_\delta$ 可编码成 $X$ 的一个元素。固定 $\delta$ 后，对 $z\in X$，$t(z)$ 可由 $t(z\cap V_\xi)$（$\xi<\delta$）取并恢复。用替代取得全部有效编码产生的自映射。此处 $\delta$ 为极限序数，可固定所有所需截段运算。
* 对无限极限序数 $\gamma$，若 $Y=\bigcup_{\xi<\gamma}\mathcal P(\xi)$ 的幂集存在，可取 $X=\mathcal P(\gamma)$。用 $\mathcal P(Y)$ 编码 $Y$ 的自映射图。两份有界子集的有序对可以编码成有界子集，例如 $\gamma$ 是初始序数时使用 Gödel 配对，$\gamma$ 为一般极限序数时使用按有限余数交织的两份副本。固定 $\gamma$ 后，$t(A)$ 由 $t(A\cap\xi)$（$\xi<\gamma$）取并恢复。

若某个序数 $\eta$ 有一份部分满射

$$
 g:X\times\tau\rightharpoonup\mathcal P(\eta)
 \qquad(\tau\text{ 是序数}),
\tag{1}
$$

则 $\eta$ 有一份限制资料。令回应固定 $g,\eta,\tau$ 及前述参数。对于 $s\in\mathcal A$ 和 $e:\tau\to\tau$，至多有一个 $u$ 满足

$$
 u(g(x,\alpha))=g(s(x),e(\alpha))
 \qquad((x,\alpha)\in\operatorname{dom}(g)),
$$

且所有右端都要求有定义。所有 $e$ 组成集合，故分离和替代给出所有这样的 $u$ 所成的集合。实际回应取 $s=t\restriction X,\ e=t\restriction\tau$ 就满足。

也允许统一给定一批非空的覆盖集合 $\mathcal B_\eta$，其中不同覆盖的序数因子可以不同，且不需从中选一张。固定 $\mathcal B_\eta$ 后，按两张覆盖 $g,g'\in\mathcal B_\eta$ 和它们的两个序数因子之间的一张函数 $e$，改用

$$
 u(g(x,\alpha))=g'(s(x),e(\alpha)).
$$

所有候选仍有集合界，实际回应取 $g'=t(g)$ 即可。

## 3　哪些情况下能同时得到整列资料

若 $\eta\mapsto(p_\eta,G_\eta)$ 能用一个公式和固定参数给出，直接递归即可。上一节给出的覆盖如有统一定义，尤其适用。

另一个充分条件只用**可数选择**，不需要依赖选择。假设每个 $\eta>\delta$ 至少有一份限制资料。在选任何资料之前，先取

$$
 L_*(\eta)=\min\{L(\eta,G):(p,G)\text{ 是 }\eta\text{ 的限制资料}\}.
$$

这是序数最小化。按 $\eta_{n+1}=L_*(\eta_n)$ 先定下全部高度，再按收集取得一批使每个最小值实现的带标号见证。对其可数多项非空截面用一次可数选择即可。这里可数选择是明确的附加前提，并没有从 $T_{\rm ord}$ 推出它。

因此，假设还有可数选择，则 (1) 对所有序数 $\eta$ 的逐个存在性已使得 $\mathcal P(\delta)$ 部分满射到每个序数。若所有集合都可由 $V_{\delta+1}$ 乘某个序数部分覆盖且 $V_{\delta+1}$ 存在，这给出一条特别直接的推论。

**尚未解决。** 在任意 $T_{\rm ord}$ 模型中，即使每张限制图分别是集合，也未说明所有必要限制都能同时放入一张表。即使逐高度有表，也不能在不加证明的情形下逐项选择。第 128 篇的正模型通过外部统一取最小名字来处理这两点。
