# 有限 Fubini 商与普通迭代，怎样同时给 $\kappa$ 列商点取代表

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿为 [138](138-veblen.md) 的超限计算处理无选择时的基例。只知道两个商的序型相同还不足以识别它们之间某一张指定的序嵌入。为得到后面的平移公式，需要证明按截面取商的自然映射确实满射。

## 1. 假设和下标

在 ZF 加 DC 中取不可数基数 $\kappa$ 和其上的正规一致 $\kappa$ 完备测度 $D$。对每个序数 $\lambda$ 定义

$$
           J(\lambda)=\operatorname{otp}({}^\kappa\lambda/D),\qquad
           \lambda_0=\kappa,\qquad \lambda_{n+1}=J(\lambda_n).
$$

商序按 $D$ 几乎处处的小于定义。可数完备性和 DC 保证良序。下文将商点同它在此良序中的序号认同。假定

$$
        \lambda_{n+1}=\lambda_n^+,\qquad
        \operatorname{cf}(\lambda_{n+1})=\kappa^+,\qquad n<\omega.    \tag{1}
$$

因而 $\lambda_1=\kappa^+$。注意这里从 $0$ 开始编号。

(1) 是已知结果的输入。若 $\kappa$ 为强分拆基数、$D$ 为正规测度且 $J(\kappa)=\kappa^+$，由 Kleinberg 定理得到。可参照 [Bold 与 Löwe，Theorem 1，第 2 页](https://eprints.illc.uva.nl/id/eprint/133/1/PP-2004-22.text.pdf#page=2)，该文从 $\kappa_1^D=\kappa$ 开始，故此处 $\lambda_n=\kappa_{n+1}^D$。特别是 ZF、DC、AD 下取 $\kappa=\omega_1$、$D$ 为闭无界测度，就有 $\lambda_n=\aleph_{n+1}$，见该文第 1 页。有关有限测度之和与迭代的比较及序型计算，另见 [Bold 与 Löwe，Proposition 13、Corollary 17 及 Theorem 23 的有限归纳](https://eprints.illc.uva.nl/id/eprint/164/1/PP-2005-19.text.pdf#page=10)。

## 2. 单步商的一致取代表引理

**引理。** 对每个 $n<\omega$，若给定一列 $(a_i:i<\kappa)$，$a_i<\lambda_{n+1}$，则存在同一张表 $p:\kappa\times\kappa\to\lambda_n$，使

$$
                     [\xi\mapsto p(i,\xi)]_D=a_i
                                      \quad\text{对所有 }i<\kappa.   \tag{2}
$$

每次是给定一列后找到一张表，没有在整个 $\lambda_{n+1}$ 上预先指定代表。

**基例 $n=0$。** 由共尾性，取 $\eta<\kappa^+$ 严格大于所有 $a_i$。取一份单射 $e:\eta\to\kappa$。对每个 $\zeta<\eta$ 令

$$
              p_\zeta(\xi)=
                \operatorname{otp}\{v<\zeta:e(v)<\xi\}<\kappa .
$$

最后一个不等式因集合可单射入 $\xi<\kappa$。若 $u<v<\eta$，则在 $\xi>e(u)$ 时 $p_u(\xi)<p_v(\xi)$。还需验证这份递增列不漏掉任何更小的商点。

若 $[h]_D<[p_\zeta]_D$，在大集上令 $v_\xi$ 是 $\{v<\zeta:e(v)<\xi\}$ 中从零开始编号第 $h(\xi)$ 个元素。则 $e(v_\xi)<\xi$。由正规性及 $e$ 的单射性，$v_\xi$ 几乎处处等于同一个 $v<\zeta$，从而 $[h]_D=[p_v]_D$。故逐 $\zeta$ 归纳有 $[p_\zeta]_D=\zeta$。取 $p(i,\xi)=p_{a_i}(\xi)$ 即可。

**归纳步骤 $n>0$。** 假设已证明 $n-1$ 的结论。先取 $\eta<\lambda_{n+1}$ 严格超过全部 $a_i$，再取一份代表 $b:\kappa\to\lambda_n$，$[b]_D=\eta$。因 $\operatorname{cf}(\lambda_n)=\kappa^+>\kappa$，有 $0<\tau<\lambda_n$ 使 $b$ 的所有值都小于 $\tau$。由 $\lambda_n=\lambda_{n-1}^+$ 取一份单射 $e:\tau\to\lambda_{n-1}$，这里不要求保序。

每个 $a_i$ 都有取值小于 $\tau$ 的代表，只须将任一代表在不小于 $b$ 的例外点上改为 $0$。故有唯一商点

$$
          c_i=[e\circ h]_D<\lambda_n,\quad
          h:\kappa\to\tau,\quad [h]_D=a_i .
$$

存在性逐个成立，而无论选哪一个这样的 $h$ 都有同一 $c_i$。所以可由替换得到整列 $c_i$，没有同时选择原来的 $h$。

用归纳假设同时为全部 $c_i$ 取 $\lambda_{n-1}$ 值的代表。逐点沿 $e$ 的像取逆，像外补 $0$。所得第 $i$ 行必代表 $a_i$，因为它逐行与上式中某个 $h$ 几乎处处相等。这就证明了 (2)。

## 3. 真正的有限积

令 $U_n=D^{[n]}$ 是先第 $0$ 个坐标、最后第 $n-1$ 个坐标的有序 Fubini 积。$U_0$ 的底集只有空元组一个元素。设

$$
                   Q_n=\operatorname{otp}
                     \bigl(\{h:{}^n\kappa\to\kappa\}/U_n\bigr).
$$

所以 $Q_0=\kappa$。断言对每个 $n$ 有

* $Q_n=\lambda_n$。
* 给定任何 $\kappa$ 列 $Q_n$ 中的点，可以同时为之取一列实在的 $n$ 元函数代表。
* 按首坐标取截面的图

$$
       [h]_{U_{n+1}}\longmapsto
              [y\mapsto[z\mapsto h(y^\frown z)]_{U_n}]_D            \tag{3}
$$

是从 $Q_{n+1}$ 到 $J(Q_n)$ 的满序同构。式中 $y^\frown z$ 表示将单个 $y$ 放在元组 $z$ 前。

前两项在 $n=0$ 时显然。若它们在 $n$ 成立，则 (3) 由 Fubini 定义是序嵌入。给定右边任何一个点，只取一份代表 $p:\kappa\to Q_n$，由第二项为 $p(y)$ 同时取 $n$ 元代表，合成 $h$ 即得 (3) 的满射性。因此 $Q_{n+1}=J(\lambda_n)=\lambda_{n+1}$。

还有第二项要向前推进。给定 $\kappa$ 列 $Q_{n+1}$ 的点，依 (3) 及第 2 节，得到一张 $\kappa\times\kappa$ 的表，每项属于 $Q_n$。将 $\kappa\times\kappa$ 用 $\kappa$ 编号，只使用良序无限基数的配对。由第 $n$ 步第二项，整张表能同时取 $n$ 元函数代表。合并得到所需的一列 $n+1$ 元函数，归纳完成。

## 4. 常值在商中的位置

以下事实对任意序数都成立，不使用 (1)。若 $\xi<\lambda$，则在 $J(\lambda)$ 中

$$
                           [y\mapsto \xi]_D=J(\xi).                 \tag{4}
$$

因为这一常值类以下恰好是值域限制到 $\xi$ 的商序，任意在大集上小于 $\xi$ 的代表可在例外集上修改。$\xi=0$ 时下方为空。故 $J$ 严格递增，且 $J(\xi)\ge\xi$。它在可数共尾的极限处连续，由可数完备性，每个取值于这类极限的函数都在大集上有严格较小的界。

由 (3)、(4)，在真正的有限积中，给 $n$ 元代表最前面添一个不用的自变量，恰把它的序号 $\xi$ 送到 $J(\xi)$。后稿需要的正是这张具体的图。全过程仅处理序数值函数商，没有使用一般无选择超积的 Łoś 定理。
