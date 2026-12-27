# 把每一步的共尾要求提高到整个反射要求

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

采用[反射规则](shrewd.zh-CN.md)中的 $R(\delta)$。以下只用这个相对较弱的候选。假定 $\delta$ 上面另有宇宙的版本不必用于本篇。

对于基数 $b$，记

$$
S_b=\{d<b:\exists \nu\ (d<\nu<b\land d\Rightarrow\nu)\}.
$$

由 $R(\delta)$ 可知 $\delta\Rightarrow\delta$。确实，先由全局 club Berkeley 取固定 $V_\delta$ 及任意图的初等自图，再限制即可。$\delta$ 的宇宙闭包由其正则性及实际高临界点在它以下共尾推出。每个 $b\in S_\delta$ 也满足 $b\Rightarrow b$。

## 一种更强的“很多”

对 $A\subseteq V_b$，令

$$
E_b(A)=\{d\in S_b:
  (V_{d+\omega},\in,d,A\cap V_d)
  \equiv_{V_d}(V_{b+\omega},\in,b,A)\}.
$$

对 $X\subseteq b$ 写

$$
P_b(X)\quad\Longleftrightarrow\quad
\forall A\subseteq V_b\quad X\cap E_b(A)\ne\varnothing .
$$

若 $b$ 正则不可数，$P_b(X)$ 蕴涵 $X$ 平稳。给定闭无界 $C\subseteq b$，令 $A=C$，便要求 $C\cap d$ 在 $d$ 无界，故 $d\in C$。

由 $R(\delta)$，对每个 $A\subseteq V_\delta$ 都有 $P_\delta(E_\delta(A))$。把任意第二个测试 $B$ 和 $A$ 编成一列二元关系。在更高处要求有一个秩段恰好以指定基数加 $\omega$ 为高度，记录该秩段加上这两组参数后关于所有低参数的真值表，同时对前两组参数作截取。沿反射式子拉回即可。这也给出 $P_\delta(S_\delta)$。

这里的 $P_b(X)$ 不是说 $X$ 包含一个闭无界集，更不预设它属于一张固定的正规测度。它允许每个参数有各自的见证。

## 一个任意良基关系上的推论

给定良基关系 $Q\subseteq V_\delta^2$。对 $b\in S_\delta$ 和 $x\in V_b$，按 $b$ 递归定义 $F_Q(b,x)$。其要求为

$$
\forall y\in V_b\quad
  y\,Q\,x\Rightarrow
  P_b(\{d\in S_b:y\in V_d\land F_Q(d,y)\}).
$$

定义域以外取假。每一步都要让每个前驱在自己的所有反射测试下取得见证。由于每次用到严格更小的 $d$，递归有定义。

**定理。** 有

$$
P_\delta\bigl(\{b\in S_\delta:
              \forall x\in V_b\ F_Q(b,x)\}\bigr).
$$

**真值传递的范围。** 令 $T_x=\{b\in S_\delta:F_Q(b,x)\}$。对任意允许的有限个外部参数 $A\subseteq V_\delta$，可在 $S_\delta$ 找 $b$，使以下条件同时满足。

1. $b\in E_\delta(A)$，并可让 $b$ 超过任意给定的 $\xi<\delta$。
2. 在 $V_{\delta+\omega\cdot2}$ 和 $V_{b+\omega\cdot2}$ 之间，分别以 $\delta,b$ 为标记及 $Q,Q\cap V_b^2$ 为附加关系，对所有低参数真值相同。

这是[反射第 3 节](shrewd.zh-CN.md)的同一个真值表论证。用较大的 $\omega\cdot 2$ 余量，较短的 $\omega$ 处的满足关系本身就在结构内部了。$S_\delta$、$P_\delta$、$F_Q$ 及各个 $T_x$ 的定义都能在该余量内正确完成。计算 $S_\delta$ 只涉及严格低于 $\delta$ 的世界及其所有子集。$F_Q$ 递归的整张关系图也只是 $V_\delta$ 的一个子集。$P_\delta$ 对所有 $A\subseteq V_\delta$ 作量化，涉及的最大结构为 $V_{\delta+\omega}$，其满足关系只须再留有限的秩余量。小结构同理。因此，对 $x\in V_b$，低结构实际计算的是 $T_x\cap b$。这一步使用递归的同一公式及每一步所需对象的绝对性，并不假定任意截取后的高阶真值都绝对。

**证明。** 按 $Q$ 归纳证明对每个 $x$ 有 $P_\delta(T_x)$。假如已知每个 $y\,Q\,x$ 都满足 $P_\delta(T_y)$，在上面两项测试中把 $b$ 取到足够高，使 $x\in V_b$。由第二项，低结构中对每个 $y\in V_b$ 满足 $y\,Q\,x$ 都有 $P_b(T_y\cap b)$。这就是 $F_Q(b,x)$。第一项允许任意 $A$，故 $P_\delta(T_x)$ 成立。

现在上面高结构里所有 $x\in V_\delta$ 都有 $P_\delta(T_x)$。用同一次反射的第二项同时拉回全部 $x$，即知 $\forall x\in V_b\ F_Q(b,x)$。再用第一项，得到定理。

这改进了[平稳多个图障碍第 3 节](stationary.zh-CN.md)的任意良基关系推论。那里每一步只需共尾多个下一级见证。本篇每一步都可同时应对任意一个参数、全低参数的初等真值表和闭无界限制。仍然没有要求为所有外部参数一次选好一张映射表。
