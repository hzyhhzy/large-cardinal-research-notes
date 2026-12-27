# 83　正集保持恰等于两种投影相同的一张真取样测度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[82](82-positive-return-and-well-founded-expressions.md) 的候选可以彻底去掉对正集运算的显式要求。对每个输入，只取一张由原外图导出的整图族测度，要求两个有不同定义的平均结果同为原来的 $D$。不需要增加超滤扩张公理。

## 一　四个等价条件

固定 $p,d,L,D$ 和给定输入的一族 $K$，用 82 的 $\lambda,U$。写 $\pi(i)=i(\lambda)$。在目标端令

$$
                 J_D=\bigcap_{Y\in D}p(Y)
                     =\{\beta<L:D^p_\beta=D\}.
$$

这里 $D^p_\beta=\{Y\subseteq d:\beta\in p(Y)\}$，等号因两边的超滤均已完整。这个集合是所有能再次代表 $D$ 的种子，最小者为 $d$。

以下等价。

1. 对所有 $Y\in D$，$\Phi_K(Y)\in D$。
2. 有 $g\in p(K)$，$b=g(\lambda)$，满足

$$
                         b\in J_D,\qquad J_D\cap b\in g(U).
                                                               \tag{1}
$$

3. 存在由同一个 $p$ 在某个 $g\in p(K)$ 处导出的 $K$ 上超滤

$$
                         W=\{Z\subseteq K:g\in p(Z)\}
$$

使对每个 $Y\subseteq d$，

$$
 Y\in D\ \Longleftrightarrow\ \{i:\pi(i)\in Y\}\in W
       \ \Longleftrightarrow\
          \{i:Y\cap\pi(i)\in i(U)\}\in W.
                                                               \tag{2}
$$

4. 存在任意一张 $K$ 上超滤 $W$ 使 (2) 成立。

由第 1 项得第 2 项。$D$ 对任一 $V_d$ 内的集合编号的既有大集族封闭取交，因编号集被 $p$ 逐点固定，直接在种子 $d$ 检验。沿 $p$ 搬运，$p(D)$ 具有相应的 $V_L$ 编号版本。外部表 $Y\mapsto p(Y)$ 对 $Y\in D$ 的限制属于 $V_{L+\omega\cdot2}$，而 $D$ 本身是 $V_L$ 的成员。故

$$
                                  J_D\in p(D).
$$

现在对 $J_D$ 用第 1 项沿 $p$ 搬运后的条件，得 $J_D\cap\Phi_{p(K)}(J_D)\in p(D)$。这其中任何一点都可作 (1) 的 $b$，按定义有相应的 $g$。甚至可以说满足 (1) 的 $b$ 组成 $p(D)$ 大集。注意这些 $b$ 都严格大于 $d$，因为 $J_D\cap d=\varnothing$。

由第 2 项取第 3 项的 $W$。第一种投影的等价式用 $b\in J_D$。对于第二种平均，若 $Y\in D$，则

$$
                    J_D\cap b\subseteq p(Y)\cap b\in g(U).
$$

此处的测度归属由 (1) 和向上封闭得到。若 $Y\notin D$，改用其补集即可。因此 (2) 全部成立。第 3 项显然给第 4 项。由第 4 项，若 $Y\in D$，则 $\{i:Y\cap\pi(i)\in i(U)\}$ 是 $W$ 大集，包含于 $\pi^{-1}(\Phi_K(Y))$，再用第一种投影即得第 1 项。

所以即使从不提完备性的第 4 项开始，也能重新取得第 3 项的真种子见证。所得 $W$ 对 $V_d$ 中的集合编号的既有大集族封闭取交，其序数函数商可经 $f\mapsto p(f)(g)$ 良序。不声称它等于原来的任意 $W$。

## 二　为什么不能把大跳点自动换成 $d$

在满足 (1) 的跳点中取最小的 $b$，以及该点的一张 $g$。记

$$
                 K_b=\{h\restriction V_b:h\in p(K),\ h<g\},
                 \qquad Y_*=J_D\cap b .
$$

则 $Y_*\in g(U)$，而

$$
                         \Phi_{K_b}(Y_*)\notin g(U).
$$

否则它与 $Y_*$ 有公共点 $\beta$，该点和一张相应的 $h$ 就给出更早的 (1)，矛盾。这里 $\Phi_{K_b}$ 仍用同一个 $U$，$Y_*$ 的非有界性保证低处有无界跳点，因 $J_D\subseteq p(S_K)$。

相形之下，若有 $g\in p(K)$ 满足 $g(\lambda)=d$ 且 $g(U)=D$，在 $V_L$ 中对每个 $X\subseteq V_\lambda$，原来的 $K$ 会给出保持 $g(X)$ 的正集保持见证。因为 $g(X)$ 与第一幂集上的相容截断之并相同，$K$ 的全部成员都保持它。具体对 $i\in K$，用 $p(i)<g$ 和第一式，再限制到 $V_d$。沿 $g$ 拉回，就得到 $\lambda$ 上的 $\mathsf{Trace}$，共同外图可用任一原族成员的限制。因而在最小的 $\mathsf{Trace}$ 高度不可能有这样的 $g$。原来第 2 项并未给出 $b=d$。

## 三　取样测度的多值正规性界线

再只用 (2)。若 $W$ 满足下面的额外要求，也会得到低处的 $\mathsf{Trace}(\lambda)$。

对几乎处处非空的表 $i\mapsto\mathcal B_i\subseteq\mathcal P(\pi(i))$，有 $Y\subseteq d$ 使

$$
                        \{i:Y\cap\pi(i)\in\mathcal B_i\}\in W .
                                                               \tag{3}
$$

事实上，按 $W$ 几乎处处，$b=\pi(i)$ 是 $S_K$ 的聚点。记 $H_i$ 为原族在 $b$ 的早期截断。若几乎处处不满足相对于 $i(U)$ 的正集保持，就取

$$
     \mathcal B_i=\{Z\subseteq b:Z\in i(U),\
                                         \Phi_{H_i}(Z)\notin i(U)\}.
$$

对 (3) 得到的 $Y$，由 (2) 得 $Y\in D$。但 $\Phi_K(Y)\cap b=\Phi_{H_i}(Y\cap b)$，再由 (2) 得 $\Phi_K(Y)\notin D$，矛盾。因此有一张 $i$ 使 $H_i$ 相对于 $i(U)$ 保持正集。它保持每个 $i(X)$，沿 $i$ 拉回就得所述结论。

若第 3 项由 $g(\lambda)=d$ 的种子给出，则 (3) 成立。直接选 $p(\vec{\mathcal B})(g)$ 的一个成员 $Y\subseteq d$，再用 $p(Y)\cap d=Y$。在第 1 项构造出的较大种子处，这一论证只能给出 $b$ 的子集，未必有形如 $p(Y)\cap b$ 的成员。
