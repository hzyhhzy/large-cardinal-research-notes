# 起点与比较尺度

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

本研究中的所有新名字均为本文记号。除非另行说明，背景为一阶 ZF，不加选择公理。任何新的存在断言都需要单独进行一致性研究。没有找到矛盾不能当作一致性证明。

## 怎样比较

对于一个性质 $A(h)$，用 $T_A$ 表示 $\mathrm{ZF}+\exists h\, A(h)$。以下尽量证明在新理论中有一个具体集合 $V_h\models T_A$，或一整个低层模型族。这给出一致性和逐个算术定理的反射下界。若两个递归公理化的理论相容且较强者蕴涵较弱者，按第二不完全性定理，较弱者不能反过来推出会给出其自身一致性的较强者。不把这种比较自动换算成某个具体的证明论序数，也不把语法嵌套的长度当作强度。

称 $h$ 为**封闭高度**，如果它是不可数正则基数，且不存在从某个 $V_\rho$ 的子集到 $h$ 的共尾映射，其中 $\rho<h$。于是 $V_h$ 满足 ZF，甚至允许任意 $V_h$ 的子集作谓词的分离和替代。替代的证明是对给定函数的各输出取秩，其定义域落在某个 $V_\rho$ 内，故所有输出的秩有统一上界。全篇的 $V_h$ 均为真实秩段。

## 统一回应 UR

在封闭高度 $h$ 上，存在单个函数，给每个 $P\subseteq V_h$ 指定一行初等自嵌入

$$
k_i^P:(V_h,\in,P)\longrightarrow(V_h,\in,P)\quad (i<h).
$$

同行临界点相同，记为 $d_P$。要求

$$
k_i^P\circ k_t^P=k_t^P\quad(i<t),\qquad
S_P\cap S_Q\ne\varnothing\quad(\text{任意 }P,Q),
\qquad S_P=\{i<h:k_i^P(d_P)=i\}.
$$

省去上标时，写 $b_i=k_i(d)$。吸收给出 $k_i(b_t)=b_t$ 对 $i<t$ 成立，所以 $b_i<b_t$。$d$ 是封闭高度，否则把一张违反封闭性的映射沿任一 $k_i$ 搬运，定义域和值均逐点不动却须在更高处共尾。若行保持一个指定序数 $\xi<h$，必有 $d>\xi$，因为跳跃无界。

以下使用的结论和证明见[原稿](../early/uniform-responses.zh-CN.md)及[反证检验](../early/uniform-responses-obstruction.zh-CN.md)。

* $U=\{X\subseteq h:\exists P\ S_P\subseteq X\}$ 是包含所有 $S_P$ 的唯一超滤，非主、正规、$h$ 完备。$X\in U$ 当且仅当 $d_X\in X$。特别地所有端点集的给定长度 $h$ 的对角交都平稳。
* 同一行中 $(V_d,\in,P\cap V_d)\prec(V_{b_i},\in,P\cap V_{b_i})\prec(V_h,\in,P)$。对 $X\subseteq V_d$ 及 $s<t$，有 $k_t(X)\cap V_{b_s}=k_s(X)$。后一式也可由 $k_s(k_t(X)\cap V_d)=k_s(X)$ 直接得到。
* 若 $w_\alpha\subseteq\mathcal P(\alpha)$，则 $\{X\subseteq h:\{\alpha:X\cap\alpha\in w_\alpha\}\in U\}\ne U$。递归取 $D$ 满足 $\alpha\in D\iff D\cap\alpha\notin w_\alpha$ 即可。故逐点近似不能随便合并。
* 临界点不能由一个固定的低阶谓词 $Z$ 在 $(V_h,\in,Z,P)$ 中对全体 $P$ 统一一阶定义。取 $P=Z$ 就会迫使它被自己的见证固定。

## 约定

满足关系只针对集合结构。论及真类版本时需要明确给出公理模式或采用集合高度模拟。数学中的「选择一行」如果要对所有输入同时使用，必须由假设中的同一个函数或明确的唯一性提供，不使用隐含的选择公理。
