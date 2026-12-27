# 132　有限次的样本投影都在共同核心里，任意可数完备的整份取样都被排除

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[另一组 76](../incoming/76-one-measure-on-all-responding-families.zh-CN.md) 在一个平稳两式族的共同临界点 $d$ 上构造了对低图族的取样超滤 $M$，[77](../incoming/77-every-prefix-splits-and-forbids-disintegration.zh-CN.md) 检验了它的有限前缀。这里说明 [119](119-the-model-pattern-from-one-stationary-family.md) 的模型在多弱的条件下仍会漏掉这种取样。只在第三节用到特定的 $M$。

## 一　只要有可数完备的局部检验取样

在 ZF 中设 $d$ 封闭。假定有一个样本集 $Z$，每个 $z\in Z$ 有一个 $a_z<d$ 和一列 $a_z$ 上超滤 $(C^z_n:n<\omega)$。要求

$$
 \begin{gathered}
     \text{对每张非平凡 }s:V_{a_z}\prec V_{a_z}\text{，都有某个 }n
                \text{ 使 }F_s\notin C_n^z .                         \tag{1}
 \end{gathered}
$$

这里各样本的数据须由一张已有的表给出。若存在 $Z$ 上可数完备的超滤 $M$，且 $z\mapsto a_z$ 的推前含 $d$ 上全部闭无界集，置

$$
         B_n=\{Y\subseteq d:\{z:Y\cap a_z\in C_n^z\}\in M\}.
                                                                    \tag{2}
$$

则每个 $B_n$ 是超滤，对任意非平凡 $t:V_d\prec V_d$ 均有

$$
                           (\exists n)\ F_t\notin B_n .                \tag{3}
$$

确实，$d$ 上有闭无界多个 $a$ 使 $a>\operatorname{crit}(t)$，且 $t\restriction V_a:V_a\prec V_a$。例如取 $t[a]\subseteq a$ 的极限闭点，再交上 $V_a\prec V_d$ 的闭无界集。后一闭无界集可由集合 $V_d$ 的满足关系，对全部公式及每个较低秩段中的全部有限参数，取最小见证秩界的闭点得到。$d$ 的封闭性保证这些界存在。取这样的 $a$ 时，$t[V_a]\subseteq V_a$，初等性沿实际包含限制。若 (3) 不成立，则由可数完备性，有同一 $z$ 使 $a_z$ 是这样的点且 $F_t\cap a_z\in C^z_n$ 对所有 $n$ 成立。这就违反 (1)。

取 $Z$ 为 $V_d$ 上共同临界点、无界首跳、满足 07 首式的各非空族 $R$，$a_R$ 为该族临界点。由旧稿 [63](../../2026-12-25/main/63-countable-test.zh-CN.md)，任一 $u\in R$ 在 $V_{a_R+1}$ 上的限制给出一列 $C_n^R$ 满足 (1)，用该篇的递归 $s_0=a_R,\ s_{n+1}=\rho_{a_R}(C_n^R)$。同一 $R$ 的首跳都封闭，且大于各次由低处完整比较关系计算得到的序数。首式保证 $u(X)$ 在较低首跳以下一致，遇到相等首跳可借任一更晚成员比较。所以整列唯一，不需要逐样本选图。也可直接把各 $a$ 处任一张真短图作为样本。这里没有要求 $M$ 保持任何预给的谓词，或样本自身有平稳的首跳集。

## 二　所有共同作用模型中的禁止

[117](117-a-power-set-of-transitive-models-with-common-actions.md)、[119](119-the-model-pattern-from-one-stationary-family.md) 的每个 $W_J$ 均不含满足 (3) 的超滤列。理由是 [114](114-regularity-with-additional-fixed-sequences.md) 的参数固定可以使一张低临界点的高图固定整列和 $d$，于是逐项固定，并在 $V_d$ 上诱导非平凡的 $t$。旧稿 63 第五节的对角论证给出 $F_t\in B_n$ 对全部 $n$ 成立。各 $B_n$ 是真正的 $d$ 上超滤，因为这些模型都含 $V_{d+1}$。这里没有从可数完备性推超幂良基，也没假定 $B_n$ 有任何完备性。

故每座 $W_J$ 都在内部排除第一节的取样，连仅有 (1) 的抽象样本系统也一样。共同截段 $N_J\prec W_J$ 仍保留该断言。在 [130](130-pairseg-reflects-segact-and-follows-from-one-outer-map.md) 的空表模型也同样成立。另一方面，$P^\circ(d,D)$ 保证每个谓词都有这样的低处族，且可把首式升级到两式和逐图支撑。缺口出现在用一张可数完备的超滤把这些族集中到共同临界点的闭无界滤子上。

一个直接推论是，任何本模型内 $d$ 上含全部闭无界集的可数完备超滤 $U$，都不容许在 $U$ 大集上按 $a$ 指定满足 (1) 的列。否则直接以 $a$ 为样本，作 (2)。甚至不能逐 $a$ 指定第一节那样的一整族 $R_a$，不需要在各族内选定一张图。

## 三　真实取样的每个有限前缀已有，任意无穷子列都没有

现在专取 [另一组 76](../incoming/76-one-measure-on-all-responding-families.zh-CN.md) 中的实际 $M$。可在 [119](119-the-model-pattern-from-one-stationary-family.md) 的原始起点，或换过起点后使用该处的同类平稳族。相应外图为 $h$，共同临界点 $d$，$b=h(d)$。记真实的标准种子和有限记录为

$$
          s_0=d,\quad D_n=\{X\subseteq d:s_n\in h(X)\},\quad
          s_{n+1}=\rho_d(D_n),\qquad p_n=(s_0,\dots,s_n).
$$

对低处样本 $R$，以 $p_n(R)$ 表示相应的有限记录。令 $M_n$ 为 $M$ 在 $p_n(R)$ 下的推前。定义在 $d^{n+1}$ 上，无效记录的集合取零。则

$$
          M_n=\{Y\subseteq d^{n+1}:p_n\in h(Y)\},\qquad
             B_n\text{ 按 (2) 取时恰是 }D_n .                        \tag{4}
$$

第一式用样本种子 $R_b$ 处的记录确为 $p_n$。第二式使用在该处局部列等于 $(D_n:n<\omega)$ 和 $h(X)\cap d=X$。

每个 $M_n$ 及 $D_n$ 均在全部 $W_J$ 中，且在 [122](122-high-cofinal-sequences-add-no-hereditarily-small-sets.md) 的共同 $H$ 内。$M_n$ 经 $d^{n+1}$ 到 $d$ 的规范单射搬运后是 $d$ 完备超滤，故在初始参数的传递闭包中。单射可按有限序数元组的最大坐标、再按字典序排列得到。每个超滤的成员都是可由 $X=V_{d+1}$ 编号的对象，整个传递闭包小。有限多项可同时放入。

更强地，从单项 $M_n$ 可读出 $s_n$。比较所有 $f:d^{n+1}\to d$ 的 $M_n$ 等价类，按几乎处处的序数顺序取序号。由 (4)，映射

$$
                            [f]\longmapsto h(f)(p_n)
$$

单射保序。其像包含 $s_n$ 以下的全部序数，因为最后一项可作唯一输入，且 [另一组 77 第一节](../incoming/77-every-prefix-splits-and-forbids-disintegration.zh-CN.md) 已得

$$
      \{h(g)(s_n):g:d\to V_d\}\cap K_d=s_{n+1}.
$$

对小于 $s_n$ 的输出，将 $g$ 的非序数值改为零即可。故最后坐标函数在该商中的序号正是 $s_n$。这项计算在每个模型中绝对，所有函数都由 $V_{d+1}$ 里的码给出。

于是没有任一 $W_J$ 含有任意无穷 $I\subseteq\omega$ 上的 $(M_n:n\in I)$，否则便在其中读出了共尾于 $K_d$ 的可数序列，违反 $K_d$ 的正则性。这也排除了相同下标上的任何其他超滤列，只要那些最后坐标的商序号也共尾于 $K_d$。在有初始表 $R_d$ 的版本中，对 $(D_n:n\in I)$ 可直接读出 $s_{n+1}$，结论相同。

第一、二节禁止的是**任意**合格的整份取样，并不依赖 (4) 的计算。第三节则说明，对真实取样，甚至不能把由有限记录得到的超滤沿一条无穷子列带进共同作用模型。
