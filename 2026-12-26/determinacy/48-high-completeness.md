# 重复同一个高完备超滤时的完备性和移位

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用 [43](43-ordered-products.md) 的有序积，假设 ZF、DC 和普遍弱准确定性。固定不可数弱 Löwenheim–Skolem 基数 $\kappa$，小性及所用初等子结构性质如 [46](46-full-boxes.md)。称一个真超滤有以下完备性，如果它对以在 $\kappa$ 处小的集合为指标的交封闭。下文不要求它的底集也小。

## 1. 保持全部的这类完备性

若 $\langle\mu_i:i<\alpha\rangle$ 为可数列，每项都有上述完备性，则 $\bigotimes_{i<\alpha}\mu_i$ 也有。这里尤其容许所有因子相同。

先证 $\alpha=\omega$。给定一个小族 $\mathcal A$，每项在博弈积中。只要证明其交非空即可。若交不大，把其补集放入同一个小族，便会得到空交反例。

取充分高的 $V_\theta$，使每个任务都有一份获胜弱准策略在其中，且检验正确。取在 $\kappa$ 处小的 $M_0\prec V_\theta$，逐个包含 $\mathcal A$ 的成员，另包含结构参数。第 $i$ 轮选

$$
                           y_i\in\bigcap(M_i\cap\mu_i).
$$

这可行，因为所交的族仍小。再取在 $\kappa$ 处小的 $M_{i+1}\prec V_\theta$，使 $M_i\cup\{y_i\}\subseteq M_{i+1}$。由 DC 可得全列。对每个 $A\in\mathcal A$，按 46 第 2 节在各 $M_i$ 中逐步补齐一份保证 $A$ 的相容历史，得到 $y\in A$。这完成了 $\omega$ 步。

这里新的 $M_{i+1}$ 只须包含已经选好的一个 $y_i$，不要求包含第 $i$ 个底集的全部点。所以得到的是完备性，并不推出 46 中全直积形式的齐性。对一般可数长度作归纳，后继步用 43 式 (1)，可数极限分成 $\omega$ 段用 43 第 2 节和刚证的 $\omega$ 步即可。

## 2. 严格低于某个坐标的值具有有限支持

令 $\mu$ 为 $\kappa$ 上正规一致真超滤，有第 1 节的完备性，令 $U=\mu^{[\omega]}$。在 $U$ 模下坐标 $x_n$ 严格增加。对任意集合值函数 $f$ 及 $n<\omega$，有

$$
 \begin{split}
   &\operatorname{rank}(f(x))<x_n\quad U\text{ 几乎处处}\\
   &\quad\Longleftrightarrow\quad
   \exists g:\kappa^n\to V_\kappa\
         \bigl(f(x)=g(x\upharpoonright n)\quad U\text{ 几乎处处}\bigr).
 \end{split}                                                       \tag{1}
$$

从右向左由 43 的切口等式和一致性。反过来，对几乎所有固定的前 $n$ 项 $p$，再对 $\mu$ 几乎所有 $\xi$，关于余下尾列 $z$ 的值 $f(p^\frown\langle \xi\rangle^\frown z)$ 几乎必属于 $V_\xi$。由第 1 节，存在唯一的几乎处处常值 $a(p,\xi)\in V_\xi$。在例外处填空集即可。其秩在 $\mu$ 模下退缩，故由正规性几乎必固定为某个 $\eta<\kappa$。再由 $V_{\eta+1}$ 小，$a(p,\xi)$ 本身在 $\mu$ 模下有唯一的常值，取为 $g(p)$。由切口等式得 (1)。此过程只取唯一的常值，无须从非空纤维中任选元素。

令 $d(x)=\sup_{n<\omega}x_n$。则 $\operatorname{rank}(f(x))<d(x)$ 几乎处处，等价于 $f$ 模 $U$ 只依赖某个固定有限前缀且取值于 $V_\kappa$。这是 (1) 和可数完备性的结果。以下讨论序数值函数时，秩就是其值。

## 3. 一个从临界点开始的具体结构

对 $\kappa$ 为底集、含通常良序和任意指定有限元关系及函数的结构 $\mathcal M$，作 $U$ 下的超幂。这里 Łoś 定理成立，因所需见证可以按底集良序取最小。序关系良基，故可以用序型作为超幂的底集，记为 $\Gamma$。令

$$
                   \kappa_n=[x\mapsto x_n]_U,\qquad
                   \Lambda=[d]_U .
$$

则

$$
            \kappa_0=\kappa,\qquad
            \kappa_n<\kappa_{n+1},\qquad
            \Lambda=\sup_{n<\omega}\kappa_n<\Gamma .                \tag{2}
$$

其中 $d$ 几乎处处小于 $\kappa$。事实上，$\kappa$ 上的一致 $\kappa$ 完备超滤排除了 $\kappa$ 的共尾性小于 $\kappa$。前两式由 (1) 和严格增长得到，最后一式由有限支持判据得到。

全超幂中以 $\Lambda$ 为右端点的初段 $\mathcal M^*$ 是初等子结构。任取有限多个参数，共同只依赖前 $n$ 项，取原结构按良序最小的见证仍只依赖这些项，故其类在 $\Lambda$ 内。对相应的常元和函数同样成立。

对任一严格递增 $e:\omega\to\omega$，公式

$$
       \sigma_e([f]_U)=
             [x\mapsto f(\langle x_{e(i)}:i<\omega\rangle)]_U        \tag{3}
$$

由 43 的抽列等式给出全超幂的初等自嵌入。它固定 $\Lambda$，并把 $\kappa_i$ 送至 $\kappa_{e(i)}$。限制至 $\mathcal M^*$ 仍初等，且

$$
                  \sigma_e\circ\sigma_b=\sigma_{e\circ b}.
$$

若 $m$ 为 $e$ 首次移动的下标，则由 (1)，$\operatorname{crit}(\sigma_e)=\kappa_m$。取 $e(i)=i+1$，其临界序列之上确界就是 $\Lambda$。

还可对任意 $A\subseteq\kappa^\omega$ 定义 $\Lambda^\omega$ 上的提升关系

$$
      \langle[f_n]_U:n<\omega\rangle\in A^*
      \quad\Longleftrightarrow\quad
      \{x:\langle f_n(x):n<\omega\rangle\in A\}\in U .             \tag{4}
$$

DC 允许取出一列代表，可数完备性保证定义无关代表。所有 $\sigma_e$ 都逐项保持 (4) 的真值。特别地 $\langle\kappa_{e(i)}:i<\omega\rangle\in A^*$ 当且仅当 $A\in U$。这里对可数元关系只说原子真值的保持，不声称可在 Łoś 定理中任意增加对可数元组的一次量化。

若 $\mathcal M$ 同时列出 $\kappa$ 上全部有限元关系的谓词，仍然得到同一族映射，保持每个谓词相应的提升。对 $\Lambda$ 上任意另给的新关系，并无它一定是提升关系的结论。也没有把 (1) 中任意集合值的支持判据误用成全宇宙超幂的 Łoś 定理。
