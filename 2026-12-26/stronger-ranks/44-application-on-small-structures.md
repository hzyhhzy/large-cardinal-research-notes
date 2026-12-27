# 44　应用等式在任意小结构上的完整形式

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

把 [07](07-stationary-equations.md) 的两条等式搬到不一定是秩段的集合结构时，不能直接在那里套用“对有界秩段取像后并起”的公式。本篇用各个图作为谓词时满足关系怎样变化来表述。结论在 [28](28-bounded-sequences.md) 的 $W'$ 中成立，不使用强迫。

## 一　正式表述

给定小的传递结构 $\mathfrak M=(M,\in,P)$，要求 $M\in H$、$V_{d+1}\subseteq M$ 且 $d\in M$，可带有限个关系。更小的传递论域可在扩大后的结构中列为一个标记再限制。令 $X=V_{d+1}$。

存在 $d$ 上一张非主正规 $d$ 完备超滤 $B$，使得对每个 $Y\subseteq V_d$，有一个 [07](07-stationary-equations.md) 的低处族 $K$，满足 $S_K\in B$，并有下列全体数据。

从 $i\in K$ 出发作所有有限的应用项 $\sigma\cdot\tau$ 和普通复合项 $\sigma\circ\tau$。记这些项在 $V_d$ 上的实际求值为 $t_\sigma$。在 $M$ 上有以同一批项为下标的自图 $J_\sigma$，满足

1. 各图固定 $d,Y$，在 $X$ 上等于 $t_\sigma^+$，且

$$
                   J_{\sigma\circ\tau}=J_\sigma\circ J_\tau .
$$

2. 对每个 $\sigma$ 和每组有限的 $\tau_1,\ldots,\tau_n$，有

$$
   J_\sigma:
      (\mathfrak M,J_{\tau_1},\ldots,J_{\tau_n})
          \prec
      (\mathfrak M,J_{\sigma\cdot\tau_1},\ldots,J_{\sigma\cdot\tau_n}).
                     \tag{1}
$$

   每张图用其图关系作二元谓词，允许 $n=0$。特别地

$$
           J_{\sigma\cdot\tau}\circ J_\sigma=J_\sigma\circ J_\tau.
$$

3. 左分配律及应用与普通复合的通常等式均成立，并有

$$
                  J_{(j\cdot k)\cdot i}=J_i
                             \qquad(i<j<k,\ i,j,k\in K).
                   \tag{2}
$$

   因而 $J_{j\cdot k}$ 保持每个较早的 $J_i$ 作谓词。
4. 若 $t_\sigma=t_\tau$，则 $J_\sigma=J_\tau$。所以在这里的提升可按实际低图取值，不产生重名歧义。

## 二　证明

在 $W'$ 取一张满射 $\pi:X\to M$。固定 $\mathfrak M,\pi,H,E,\Pi$ 等参数，用 [24 第三节](24-finite-ordinal-parameters.md) 固定它们的定义资料。所需的 $X$ 参数可并入每次的 $Y$，而序数参数事前固定。由是可得同一张 $B$，使每次输入都有 $V_L$ 中高处封闭高度上的整族 $\mathcal K$，保持这些集合和 $Y$，满足两条原等式，首跳集属于 $B$。选高度超过所有相关数据及真值计算即可。各图固定 $d$，限制到 $V_d$ 得所需 $K$。低族及其全部图的存在在 $W'$ 内，理由见 [09](09-external-coding.md) 与 [26 第二节](26-inner-feedback-model.md)。

各高图的应用项和复合项仍固定所列的全部参数，在 $X$ 上的限制由相应的低处求值决定。若某个高项 $r$ 的低处求值为 $t$，则

$$
                         r(\pi(x))=\pi(t^+(x)).
                    \tag{3}
$$

此式唯一确定 $r\restriction M$，且在 $W'$ 中可由 $\pi,t$ 读出。对有限多个项只需为所出现的有限多个低图各取一张高延伸，有限次选择足够。由 (3)，任意这样的选择给出同一限制。因此所有 $J_\sigma$ 可在 $W'$ 中一次定义，第四项成立。

在高处，若两个项求得 $r,s$，则

$$
                  r(s\restriction M)=(r\cdot s)\restriction M ,
$$

因为 $r$ 固定 $M$，且一张有界秩段的限制就足以读出右边。对带这些图谓词的集合结构用 $r$ 的初等性，即得 (1)。其余等式均由在高处计算后限制得出，特别是 (2) 直接来自 [07](07-stationary-equations.md)。这些判断仅涉及 $W'$ 中的集合结构及其满足关系，故真值无误。

## 三　适用边界

用于读取所有图的同一张 $\pi$ 是第四项的关键。$M=H$ 时，$H$ 本身不可由 $X$ 满射，故本篇不能直接给出整张 $H$ 上的唯一提升。即使对每个 $H_b$ 分别应用此篇，所用的支撑测度和图族也可能随 $b$ 改变。
