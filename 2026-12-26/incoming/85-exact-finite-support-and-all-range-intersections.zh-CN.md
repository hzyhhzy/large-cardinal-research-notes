# 85　有限依赖位置的精确公式与任意多个值域的交

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

保留 [83](83-all-increasing-maps-act-on-the-stable-model.zh-CN.md) 的 $q_i,h_i,E,W,J_f$。下面的证明对 $(E,\in,W)$ 和 W 同时成立。写 X 表示所取的那个域。

## 一　两个相邻作用的相等部分

对于任意 $x\in V_d$，

$$
             q_i(x)=q_{i+1}(x)
                         \quad\Longleftrightarrow\quad
                             x\in\operatorname{ran}q_i .
\tag{1}
$$

从右往左是应用恒等式。反向取充分高的共同固定极限段 $V_\Gamma$，包含 x。记 $u=q_i|V_\Gamma$，则 $q_i(u)=q_{i+1}|V_\Gamma$。若左式成立，$q_i(x)$ 属于 $q_i(u)$ 的值域，由初等性 x 属于 u 的值域。若 $x\in X$，这个原像也在 X 内，因为 $q_i$ 保持并反映 X 的成员关系。

对 $x\in X$ 令

$$
              I(x)=\{i:q_i(x)\ne q_{i+1}(x)\}
                                  =\{i:x\notin\operatorname{ran}q_i\}.
$$

这是有限集。对任意严格增 $f:\omega\to\omega$，有精确的变换公式

$$
                              I(J_f(x))=f[I(x)] .
\tag{2}
$$

若 $k\notin\operatorname{ran}f$，由 $f=h_k\circ g$ 和 (1) 知 $k\notin I(J_f(x))$。若 $k=f(i)$，定义 H 为在 f 的第 i 个位置之后插入 $k+1$ 并把其后的原像值都加一所得的增映射，亦即

$$
 H(j)=f(j)\quad(j\le i),\qquad H(i+1)=k+1,\qquad
 H(j+1)=f(j)+1\quad(j>i).
$$

于是 $h_k\circ f=H\circ h_i$，$h_{k+1}\circ f=H\circ h_{i+1}$。由 83 的复合和 $J_H$ 单射，立得 (2)。

## 二　依赖恰为这些位置

对任意 f、g，

$$
              J_f(x)=J_g(x)
                     \quad\Longleftrightarrow\quad f|I(x)=g|I(x).
\tag{3}
$$

必要性来自 (2)，因为两张严格增映射在同一个有限集上的像集相同就逐项相同。充分性先看两图仅在一个 $i\notin I(x)$ 处差一格的情形。它们可写成 $H\circ h_i,H\circ h_{i+1}$，即把两个可能的相邻值全插入同一个严格增 H。由 (1) 像相同。

一般情形取 n 足够大，使 x 的值只依赖前 n 项，且 $I(x)\subseteq n$。先把两条前缀在 n 以后延长为同一条足够高的公共尾巴。两前缀逐点取较小值得到一个严格增前缀。从任一前缀往此较小前缀走，按从左到右的顺序逐个坐标减一，始终严格递增，且从未改动 $I(x)$ 中的位置。上一步给出 (3)。

## 三　用支持识别值域

有

$$
            x\in\operatorname{ran}(J_f|X)
                   \quad\Longleftrightarrow\quad I(x)\subseteq\operatorname{ran}f .
\tag{4}
$$

一个方向由 (2)。反向先取与 f 的取值集在 $\max(I(x)\cup\{0\})$ 及以下相同、只漏去这些范围内遗漏的增映射 g。逐个按最小遗漏处将 g 分解为 $h_i\circ g'$。由 (1) 有 $x=q_i(y)$，再由 (2) 知 $I(y)\subseteq\operatorname{ran}g'$。有限归纳得 $x=J_g(z)$。因 $g[I(z)]=I(x)$，所有实际用到的位置在 f 和 g 上值相同，故由 (3) 也有 $x=J_f(z)$。空支持时也可直接用 (3)。

对任意一批增映射 $\mathcal F$，于是有

$$
     \bigcap_{f\in\mathcal F}\operatorname{ran}(J_f|X)
       =\{x\in X:I(x)\subseteq\bigcap_{f\in\mathcal F}\operatorname{ran}f\}.
$$

若下标交无限，这个交正是按其递增枚举得到的初等值域。若下标交有限，仍有右边的精确描述，本篇不主张它一定初等。特别地空支持的对象正是被 $q_0$ 固定的那些，因为各 $q_i(x)$ 最终等于 x。

## 四　应用到上一章的全部秩列

对 [84](84-a-perfect-set-of-rank-ladders-with-the-same-jumps.zh-CN.md) 的原标准列，由 [82](82-the-first-moved-rank-leaves-the-whole-range.zh-CN.md) 作用于每个 $q_i$，

$$
                 I(s_n)=\{i:k_i\le n\},\qquad
                 I(D_n)=\{i:k_i\le n+1\}.
$$

它们都是有限初段，长度趋于无穷。令 $s_n^f=J_f(s_n)$，$D_n^f=J_f(D_n)$。这里每张单独的测度都在 E 中。若 f、g 首次不同在 i，则

$$
              \operatorname{ran}(\vec s^{\,f})
                       \cap\operatorname{ran}(\vec s^{\,g})
                         =\{s_n^f:n<k_i\}.
\tag{5}
$$

确实设 $f(i)<g(i)$。当 $n\ge k_i$，$I(J_f(s_n))$ 含有 $f(i)$，此值不在 g 的值域，所以连整个 $J_g$ 的值域都不含 $s_n^f$。较早项则由 (3) 相同。反向大小时交换 f、g 即可。

因此 84 不必只用稀疏二进制选择。全部严格增映射都给出这样的秩列，且 (5) 精确控制首次分歧。由于 $I(s_n)$ 是长度趋于无穷的初段，各个 $f(i)$ 总能从某一有限段的秩值恢复。像集闭，证明同 84，若每个有限段可实现，就逐项恢复唯一相容的增映射。每个有界种子段均由有限遗漏的图实际实现。对无限遗漏的增映射，仍只断言有界段上的这个结论。
