# I₀ 迭代的 Veblen 公式

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

将 [确定性 138](../determinacy/138-veblen.md) 的有限支撑计算用于 I₀ 标准种子。这里不使用正规性、强分拆假设或后继基数的幂商公式。取

$$
 X=V_{\lambda+1},\quad M=L(X),\quad H=L_\Theta(X),\quad
  J:M\longrightarrow M,\quad \kappa=\operatorname{crit}J,\quad N=M[J].
$$

$J$ 是真见证的 proper 延拓，$N$ 使用 $H$ 上的图作参数。记 $\mu$ 为 $J|V_\lambda$ 给出的 $X$ 上标准种子测度。令 $q_{\xi,\eta}$ 是 $N$ 的内部迭代，$P_\eta=q_{0,\eta}(M)$。用到的原文输入是 [Schlutzenberg，引理 3.12](https://arxiv.org/pdf/2006.01077#page=14) 及[第 4 节后半](https://arxiv.org/pdf/2006.01077#page=26)。扩张图限制到纯模型与原 proper 迭代一致，所有阶段良基且各步有完整 Łoś。特别在序数上 $q_{0,1}=J$，下文所有序数图均在 $N$ 中计算。

写 $D_\tau=q_{0,\tau}|\mathrm{Ord}$。设 $F_0=J|\mathrm{Ord}$，对正序数 $\nu<\kappa$，$F_\nu$ 为全部先前 $F_\rho$ 的共同不动点的严格递增枚举，首项下标为零。则

$$
 \boxed{\quad D_{\omega^\nu}=F_\nu,\qquad
            D_{\rho+\tau}=D_\rho\circ D_\tau
         \quad(\nu,\tau<\kappa,\ \rho\in\mathrm{Ord}).\quad}       \tag{1}
$$

所以 $\tau<\kappa$ 时，把 $\tau$ 的 Cantor 标准形展开成
$\omega^{\nu_0}+\cdots+\omega^{\nu_{m-1}}$，指数非增，有
$D_\tau=F_{\nu_0}\circ\cdots\circ F_{\nu_{m-1}}$。例如 $D_{\omega^2}$ 枚举同时满足 $J(\alpha)=\alpha$ 和 $D_\omega(\alpha)=\alpha$ 的序数。后一个条件不能由前一个删去。$D_\omega$ 的结论在 $\Theta$ 以下另见 [迭代 14 §3](../iterations/14-shifted-nonreflection.md)。

## 1　各长度的序数项

给定 $\alpha,\tau$，用有限集 $s\subseteq\tau$ 和函数 $f:X^{|s|}\to\alpha$ 作一项 $[s,f]$。只用 $N$ 中的函数。两项比较时，在两份位置的并上按顺序取相应变量，用有限 Fubini 积 $\mu^{\otimes m}$ 判断等式和小于。最左位置的量词在最外层。商序恰为 $D_\tau(\alpha)$。

理由是各步标准种子送到终点所得 $(b_i:i<\tau)$ 有这个有限分布判据，项的值为

$$
                   q_{0,\tau}(f)((b_i:i\in s)).
$$

只对每个给定有限支撑作求值。在末次使用的后继步取种子，测度为 $q_{0,i}(\mu)$，逐个消去末变量，得到上述积大性。各步的每个值均有这样的有限表示。后继时把上一阶段的代表函数本身作有限表示，再接上新变量。极限时每个值来自较早一步。若所代表的值低于 $D_\tau(\alpha)$，对于非零 $\alpha$，把原函数在值不低于 $\alpha$ 或非序数处改为零即可。零序数的商为空。

每个商点有唯一最小有限支撑。如果一份表示用到 $i$，另一份不用，在 $i$ 的紧后插入一个新变量 $i'$。把第一份表示中的 $i$ 换成 $i'$ 与原值几乎处处相等，因两者都几乎处处等于第二份表示。这个等式只用第一份表示的位置再加 $i'$。对第一份表示中几乎所有较早变量，同取一个 $i$ 位置的值，使换成 $i'$ 后对几乎所有 $i'$ 和后续变量仍成立。所用选择由完整 Łoś 对有限积的推论给出，见 [101 §1](101-infinite-permutations.md)。如此在原项中固定这个依赖于较早变量的值，再将 $i'$ 改名为 $i$，就消去了 $i$。逐个消去得到交支撑，因一份支撑有限可取最小者。

任一保序单射 $a:\tau\to\sigma$ 诱导商序嵌入 $[s,f]\mapsto[a[s],f]$，最小支撑精确按 $a$ 搬运。确实像的最小支撑包含在 $a[s]$ 里，可沿 $a$ 反读。故值域恰为最小支撑在 $a[\tau]$ 内的点。特别记 $K_{\rho,\tau}$ 为 $i\mapsto\rho+i$ 给出的嵌入，此处保留值域界 $\alpha$ 不变。

## 2　短尾段的叠加

有自然序嵌入

$$
           D_{\rho+\tau}(\alpha)\longrightarrow
                         D_\rho(D_\tau(\alpha)).                  \tag{2}
$$

每一项先固定前段变量，将尾段项化为商点，再把所得 $D_\tau(\alpha)$ 值函数作为前段的项。由于取的是分段相接的有序积，此操作保持且反映一切比较。

若 $\tau<\kappa$，(2) 满射。给定右边一项，其函数值在尾段的最小支撑只有少于 $\kappa$ 种可能。它们可良序，$\mu$ 对少于 $\kappa$ 个集合完备，有限积亦然，所以几乎处处取同一支撑。再对前段所用的有限积作几乎处处选择，为函数的各值同时取得这一支撑上的尾段代表。这样得到一张前后合并的函数，给出左侧的原像。这里不必在整个商上先给出选代表函数。

序数间的满序同构为恒等。若只把 $\tau$ 段的项右移到 $\rho+\tau$，(2) 将它送到前段常值项。因此

$$
  D_{\rho+\tau}(\alpha)=D_\rho(D_\tau(\alpha)),\qquad
  K_{\rho,\tau}(\xi)=D_\rho(\xi)\quad
                    (\xi<D_\tau(\alpha),\ \tau<\kappa).            \tag{3}
$$

常值项以下正好是值域界取为该常值的商，这给第二式。两式均未将后半步的内部超幂当成未经移动的原测度。

## 3　不动点识别

对 $\nu<\kappa$ 归纳。零步已知。若 $\nu>0$，记 $\tau=\omega^\nu<\kappa$。对每个 $\delta<\nu$ 有 $\omega^\delta+\tau=\tau$。以 (3) 和归纳假设得 $F_\delta(D_\tau(\alpha))=D_\tau(\alpha)$，在这个点以下，$F_\delta$ 的作用就是把有限支撑逐位置左加 $\omega^\delta$。

一个项被全部这些映射固定，等价于它的最小支撑中的每个 $i$ 都满足

$$
    i\ge\omega^{\delta+1}\quad(\delta<\nu).
$$

这是因为保序自映射若把一个有限集送回自身，必逐项固定。反过来固定所用位置便固定相应项。由 $\sup_{\delta<\nu}\omega^{\delta+1}=\tau$，这里只能是空支撑。空支撑项恰好按 $\alpha$ 排列，故 $D_\tau(\alpha)$ 是第 $\alpha$ 个共同不动点，完成 (1)。这一归纳同时证明所需枚举无界，无需另行假设类递归。

## 4　$\Theta$ 以下和同一扩张

当 $\tau,\alpha<\Theta$ 时，$D_\tau(\alpha)<\Theta$。一项可由某个有限位置集及相应有限积商中的序号编码，后者小于 $J^{\circ m}(\alpha)$。用最小支撑给每个点取唯一这样的码。因 $\Theta$ 在 $N$ 中正则且各个有限迭代固定 $\Theta$，码集大小小于 $\Theta$。同法，$\Theta$ 值项几乎处处有更小的值域界，因为每个有限积中 $\Theta$ 的常值项在整个商里共尾。因此 $D_\tau(\Theta)=\Theta$。

若同底两真见证 $J,U$ 满足 $M[J]=M[U]$，则由 [30](30-stationary-generation.md) 两者在 $\Theta$ 以下的 $F_1$ 相同。所有正层共同不动点枚举也相同，因为 $F_1$ 的每个不动点已经是 $F_0$ 的不动点。于是对共同临界点以下的每个非零极限 $\tau$，两者 $D_\tau|\Theta$ 完全相同。这一步只识别序数，不能据以认定极限模型相同，见 [27](27-incomparable-grounds.md)。
