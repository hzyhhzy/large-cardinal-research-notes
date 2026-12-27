# 122　自由加入后段共尾列，所有遗传小集合仍与空表时完全相同

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[117](117-a-power-set-of-transitive-models-with-common-actions.md) 的构造容许在所有模型里一开始就放入同一张秩函数。这时还可以算出一个共同部分。它包含 $V_{d+2}$ 及 $K_d$ 以下各个序数的内部幂集，且无需先取最大的模型再从它抄录公共初段。

## 一　模型与结论

使用 [114](114-regularity-with-additional-fixed-sequences.md) 的假设，$K=K_d,\ X=V_{d+1},\ \mathscr U=\mathscr U_d$。令

$$
                 R=\rho_d\restriction\mathscr U,\qquad
                 W_F=L(X,\mathscr U,R,F),\qquad
                 W_0=L(X,\mathscr U,R).
$$

$R$ 在 $V_L$ 中计算。这里特意将它放入初始参数，不要求内模型由自身的全部比较对象恢复外部秩。每一张固定 $d$ 的外部图都固定 $R$。$R$ 的一项用序数及一个隔离集来读。因此 114 中逐项固定、正则性、无短图、保留低处检验的证明仍成立。特别是两模型都有 $\Theta(X)=K$ 正则。

在任一模型 $W$ 内，写

$$
             H^W=\{a:\operatorname{tc}(\{a\})\text{ 是 }X
                              \text{ 的某个子集的满射像}\}.
$$

**定理。** 有

$$
                     \boxed{\quad H^{W_F}=H^{W_0}.\quad}               \tag{1}
$$

故对共同部分中任意 $a$ 都有

$$
                     \mathcal P(a)^{W_F}=\mathcal P(a)^{W_0}.
$$

特别可取 $a=X$ 或任意 $\alpha<K$。这里没有断言两个模型有相同的 $\mathcal P(H)$ 或 $\mathcal P(K)$。

## 二　任意低秩下标的有界序数表已经在空表模型内

取 $I\in V_d,\ \beta<K$，令 $z:I\to\beta$ 为外部的任意一张表。则

$$
                                  z\in W_0 .                            \tag{2}
$$

确实，固定 $W_0$ 中一张部分满射 $\pi:X\rightharpoonup\beta$。对于每个 $i\in I$ 取非空纤维 $A_i=\pi^{-1}(\{z(i)\})$。用 114 中的真图 $e$，因为它逐项固定 $I$，在目标由 $e[X]$ 命中每个 $e(A_i)$。拉回有 $J\in V_d$ 和 $g:J\to X$，其值域与每个 $A_i$ 相交。这一步只搬运纤维表本身，其秩小于 $d+\omega$。

表 $g$ 可编码在 $X$，而关系

$$
                       B=\{(i,j):g(j)\in A_i\}
$$

本身就在 $V_d$。在 $W_0$ 中由 $B,g,\pi$ 取每个 $i$ 对应的唯一值 $\pi(g(j))$，恢复 $z$。这里额外记录了命中关系 $B$，不要求空表模型事先知道各纤维。

## 三　对带有高序数参数的初始集作坍缩

在 $W_F$ 内，按 [30 第一节](30-hereditary-small-model.md) 有带固定参数的可定义部分满射

$$
                         \mathrm{Ord}\times X\rightharpoonup W_F .
$$

初始参数新添的 $F$ 及其传递闭包用下标和有限个序数即可编号。因而小集的小并仍小，且可按 [35 第一节](35-condensation.md) 在任意集合结构中把一批小的指定对象扩张成小的初等子结构。这里“小”指由 $X$ 的某个子集满射可及。所有这些步骤都在 $W_F$ 内进行。

取 $a\in H^{W_F}$，记 $B_F=\operatorname{tc}(\{X,\mathscr U,R,F\})$。采用从传递集起步的逐层可定义构造。取足够大的 $\delta$ 使 $a\in L_\delta(B_F)$。在更高的 $W_F$ 秩段中取小的初等子结构 $N$，使

* $X$ 和 $\operatorname{tc}(\{a\})$ 的每个成员都在 $N$；
* 上述初始参数、$B_F,d,K,\delta$，以及直到 $\delta$ 的层表和所需满足关系都是 $N$ 的元素。

设 $\sigma$ 是 $N$ 的传递坍缩。因每个 $\beta\in N\cap K$ 在 $N$ 中有以 $X$ 的子集为域的满射，而 $X\subseteq N$，故 $N\cap K=\alpha$ 是初段，且 $\alpha<K$。另外 $\operatorname{otp}(N\cap\mathrm{Ord})=\eta<K$，因为 $N$ 小。按同层隔离，正如 35 第二节，

$$
            \sigma(\mathscr U)=\{B\in\mathscr U:R(B)<\alpha\},\qquad
            \sigma(R)=R\restriction\sigma(\mathscr U),\qquad
            \sigma(X)=X .
$$

这些都在 $W_0$ 内。

还需处理 $\sigma(F)$。表的下标、标签位置及自然数均逐点在 $N$ 中且不受坍缩改变。每一项的序数值都在 $N$ 中，坍缩后全部小于 $\eta$。因此 $\sigma(F)$ 可由 $V_d$ 内的一批下标到 $\eta$ 的函数恢复。按 (2)，即使 $F$ 的原值高于 $K$，$\sigma(F)$ 仍在 $W_0$ 内。故 $\sigma(B_F)\in W_0$，因为取传递闭包与坍缩交换。有限步可达性所需的存在见证在 $N$ 内仍有。

按照 35 第二节的逐层证明，后继层用集合满足关系，极限层按出现层号取并，得到

$$
                   a=\sigma(a)\in
                   L_{\sigma(\delta)}(\sigma(B_F))\subset W_0 .
$$

这先给出 $H^{W_F}\subset W_0$。对 $a$ 的传递闭包取 $W_F$ 内的一张见证满射，其图本身属于 $H^{W_F}$。再用刚才的包含，使这张图也属于 $W_0$，从而 $a\in H^{W_0}$。反向包含由 $W_0\subset W_F$ 直接得到。这证明 (1)。

## 四　全部坐标共用的部分

在 117 中改用

$$
 \begin{aligned}
       W_J&=L(V_{d+1},\mathscr U_d,R_d,F_J),\\
       B_i&=L(V_{\gamma_i+1},\mathscr U_{\gamma_i},R_{\gamma_i},F_{>i}).
 \end{aligned}
$$

$R_d$ 的秩低于 $A_i$，故 $i\notin J$ 时 $W_J\subset B_i$ 仍成立。联合最小性、相同高度截段、[118](118-uniformization-below-a-single-accumulation-point.md) 和 [119](119-the-model-pattern-from-one-stationary-family.md) 的削弱上界也都保留。以 $H$ 表示由 $W_\varnothing$ 算出的遗传小集合，则

$$
                 H^{W_J}=H,\qquad
                 V_{d+2}^{W_J}=V_{d+2}^{W_\varnothing}
                                      \qquad(J\subseteq\tau).
$$

用一个足够高的共同首跳作截段时，把 $H$ 也包含在截段内即可。这个 $V_{d+2}$ 是共同的内部秩段，只有 $V_{d+1}$ 要求和外部完全相同。

每处 $B_i$ 也有相应结论，只把下标 $d$ 改成 $\gamma_i$，空表模型改成该处自己的空表模型。这里比较的是同一个底高度。不同 $\gamma_i$ 之间并未共用同一个遗传小结构。
