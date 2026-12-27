# 83　全部自然数严格增映射在同一个稳定模型上作用，值域包含精确反映下标包含

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

从一张 $q:V_d\prec V_d$ 出发，d 封闭，q 非平凡。后面用 [80](80-commuting-internal-families-for-the-same-incoming-map.zh-CN.md) 的特定 q 计算取样测度，本篇不需这些额外假设。与[早期稿 15](../../2026-12-25/main/15-bounded-support.zh-CN.md) 的有界依赖相同，下面每个值只需一个有限前缀。这里能由应用尾图证明这一点，范围限于最终固定的对象。

## 一　作用域

写 $c_i=q^i(\operatorname{crit}(q))$，$\delta=\sup_i c_i<d$。记 $q_i$ 为 q 的第 i 个应用尾图，$q_0=q$，$q_{i+1}=q_i\cdot q_i$。令

$$
 E=\bigcup_i\operatorname{Fix}(q_i),\qquad
 W=\{x\in V_d:\operatorname{tc}(\{x\})\subseteq E\}.
$$

按 [64 第二节](64-first-new-seed-breaks-extensionality.zh-CN.md)，每个序数都在 E，每个 $q_i$ 保持 E 作谓词且对展开初等，W 是同高传递 ZF 模型。各 $q_i$ 都诱导 $(E,\in,W)$ 和 $(W,\in)$ 上的初等自图。前一个结构不必传递。这里用到的不动元集合随 i 递增，因此 E 中每个对象被所有充分晚的尾图固定。

在临界列上 $q_i$ 恰是漏去 i 的增映射。即写

$$
       h_i(n)=
       \begin{cases}n&n<i,\\n+1&n\ge i,\end{cases}
                       \qquad q_i(c_n)=c_{h_i(n)} .
$$

还有严格的复合关系

$$
          q_i\cdot q_j=q_{j+1},\qquad
          q_i\circ q_j=q_{j+1}\circ q_i \qquad(i\le j).
\tag{1}
$$

第一式从 $j=i$ 起按 j 作归纳，用应用的左分配律。第二式随之成立。这些等式在任意高的共同固定段上核对，不要求 q 在自身定义域中作为一个集合存在。

## 二　有限遗漏

若 $f:\omega\to\omega$ 严格递增，值域漏掉的恰是 $d_0<\cdots<d_{r-1}$，则令

$$
                    J_f=q_{d_0}\circ q_{d_1-1}\circ\cdots
                                      \circ q_{d_{r-1}-(r-1)} .
\tag{2}
$$

空复合作恒等。这是一个在整个 $V_d$ 上定义的真图，其下标作用为 f。由 (1)，任意有限复合都有这个规范形式。具体地，把一个新因子 $q_j$ 从右端插入已有下标不降的式子。遇到左邻下标 $i>j$，用 $q_i\circ q_j=q_j\circ q_{i-1}$ 将它向左移动一格。越过的下标都减一，仍按不降排列。最后的不降列 $b_0,\ldots,b_{r-1}$ 在临界列上恰好漏去 $b_\ell+\ell$，所以由下标作用唯一确定。特别地有限遗漏时已有 $J_{f\circ g}=J_f\circ J_g$。

## 三　任意遗漏及复合

若 f 的值域漏去无限多个位置，依序写成 $(d_i:i<\omega)$。因为 f 的值域也无限，$b_i=d_i-i$ 不降且趋于无穷。对 $x\in E$ 令

$$
           J_f(x)=\lim_{r\to\infty}
                      (q_{b_0}\circ\cdots\circ q_{b_{r-1}})(x).
\tag{3}
$$

右侧从某项起恒定，因为新因子从右边加进来，而 $q_j(x)=x$ 对所有充分大 j 成立。属于 W 的输入仍得 W 的输出。任取有限多个参数，用同一个足够长的有限段即验证展开初等性。所以 $J_f$ 在第一节的两个结构上都是实际初等自图。

若 $q_j(x)=x$ 对所有 $j\ge n$ 成立，则 $J_f(x)$ 只取决于 $f|n$。因为 (2)、(3) 中需要的正是 $d_i-i<n$ 的全部遗漏位置。它们是第 n 个已保留位置以前的遗漏，$n=0$ 时一项都不需。由这种有限依赖，对给定 x，把 g、f 分别截到足够长的前缀后用有限遗漏补齐，可同时算出 $J_g(x)$、$J_f(J_g(x))$ 和 $J_{f\circ g}(x)$。故

$$
                    J_{f\circ g}=J_f\circ J_g
\tag{4}
$$

对所有严格增映射成立。若 f 首动 i，则图的临界点为 $c_i$，直接由有限形式及在 $V_{c_i}$ 上的逐点不动性可见。

## 四　全部值域的包含关系

在 W 上有

$$
          \operatorname{ran}(J_f)\subseteq\operatorname{ran}(J_g)
          \quad\Longleftrightarrow\quad
          \operatorname{ran}(f)\subseteq\operatorname{ran}(g).
\tag{5}
$$

从右向左用 $f=g\circ h$ 和 (4)。反向只须证明

$$
                 c_m\in\operatorname{ran}(J_g)
                        \quad\Longleftrightarrow\quad m\in\operatorname{ran}(g).
$$

若 m 被漏去，$g=h_m\circ h$，所以 $J_g$ 的值域包含在 $q_m$ 的值域中，而 $c_m$ 是后者的临界点，不是像。另一向由 $J_g(c_n)=c_{g(n)}$ 立得。相同证明适用于 E 上的值域。

于是 W 的这些初等子结构按包含恰好实现所有无限自然数子集的包含偏序。取每个集合都含全部偶数的那部分，即得到 $\mathcal P(\omega)$ 的一份副本。图与子结构是在外面同时给出的，不声称每张 $J_f$ 的图属于 W。对一般 f，(3) 也没有给出全 $V_d$ 上的初等自图。
