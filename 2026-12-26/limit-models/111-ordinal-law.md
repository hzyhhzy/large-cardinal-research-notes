# 早期有限推前对所有秩段的精确公式

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [110](110-full-prefix-law.md)，高度列 $\vec d,\vec e$ 非降无界，固定该稿 (6) 所用的 $r,l,s,W_s$。不假定 $W_s$ 在其指数集上容许几乎处处选择。下文只在 $G$ 内计算，且 $W=V_{\lambda_*}^P$，$P=L(X_*)$。

## 1　按有限个非降高度取序数商

对任意有限非降串 $\vec h$ 写

$$
     \mu_{\vec h}=\bigotimes_{i<m}Q_{h_i},\quad
     c_i=i+h_i,\quad D_{\vec h}=k_{c_{m-1}}\circ\cdots\circ k_{c_0}.
$$

对 $\alpha<\lambda_*$ 写 $\mathrm{Ord}_{\mu}(\alpha)$ 为到 $\alpha$ 的全体函数按 $\mu$ 几乎处处小于关系取商的序型。域为单点时取通常序型。则

$$
 \begin{split}
       \mathrm{Ord}_{\mu_{\vec h}}(\alpha)&=D_{\vec h}(\alpha),\\
       \mathrm{Ord}_{\mu_{\vec h}}(\lambda_n)
                &=\lambda_{n+|\{i<m:h_i\le n\}|}.
 \end{split}                                                       \tag{1}
$$

更强的是，第一行有在 $G$ 中对一切序数值统一给出的代表函数。

确实，按 [104 §1](104-sparse-comparison.md) 令 $b_i$ 是有限迭代中的第 $i$ 个终点种子。对 $f:X_*^m\to\alpha$，按 $D_{\vec h}(f)(\vec b)$ 计算其序数值即可。图可用 $X_*$ 子集编码，故 $f\in P$。任一 $\beta<D_{\vec h}(\alpha)$ 可用下列函数代表

$$
       f_\beta(\vec y)=(y_0^+\circ\cdots\circ y_{m-1}^+)^{-1}(\beta)
$$

在结果存在且小于 $\alpha$ 时按式取值，其他情形取零。这里用 $\alpha>0$，零高度序数的情形单独平凡处理。因为 $b_0\circ\cdots\circ b_{m-1}=D_{\vec h}$ 在 $W$ 上成立，逐次用应用与复合的恒等式即可，故在种子处求 $D_{\vec h}(\beta)$ 的原像恰得 $\beta$。这样避免为每个 $\beta$ 从整个函数类中任择代表。后一个等式由逐步计算 $k_{c_i}$ 在 $\lambda_j$ 上的作用得出。

对更早的可数完备超滤子 $U$ 有

$$
            \mathrm{Ord}_{U\otimes\mu_{\vec h}}(\alpha)
                  = \mathrm{Ord}_U(D_{\vec h}(\alpha)).              \tag{2}
$$

每个截面用 (1) 取其序数值，次序比较按 Fubini 公式成立。反向给定一张 $U$ 的序数值代表，把每个输入处的值 $\beta$ 换成上面的 $f_\beta$ 即可。下文 $U=W_s$ 是某个有限积的推前，所以右边商的良基性也直接由拉回和 (1) 得到。

## 2　双向读名的全部序数值

对非降无界列 $\vec h$，写 $T_{\vec h}=\Pi_{A(\vec h)}$，沿用 104 §1。在 $\lambda_*$ 以下的每个序数上，$T_{\vec h}$ 等于 $D_{\vec h|m}$ 的最终值。取 $m$ 使 $h_m$ 严格大于任一满足 $\alpha\le\lambda_n$ 的指定 $n$ 即可。以后所有 $k_{c_i}$ 的临界点都严格大于此前的像，这也适用于从该阶段去稀疏极限的尾图。

令

$$
         w_s(\alpha)=\mathrm{Ord}_{W_s}(\alpha)
                            \qquad(\alpha<\lambda_*).
$$

则

$$
 \boxed{\quad
    w_s\big(T_{\vec e^{\,l}}(\alpha)\big)
                       =T_{\vec d^{\,r}}(\alpha)
                     \qquad(\alpha<\lambda_*).
       \quad}                                                       \tag{3}
$$

事实上分别按 110 式 (6) 的两族分布比较所有读有限前缀的 $\alpha$ 值函数的序数商。比较两张函数时，取更长的一段，并把短函数视为忽略后续变量。左、右两族的商由 $F,H$ 给出反向同构。另一方面，添加足够晚的后续变量并没有改变任何商，因为它们的测度均 $\lambda_{n+1}$ 完备而 $\alpha\le\lambda_n$，对已给前缀几乎处处常值，且常值唯一。所以用 (1)、(2) 计算即得 (3)。

特别，设 $D(n),E(n)$ 是两列原计数函数，$D_r=(D-r)^+$，$E_l=(E-l)^+$。有

$$
                 w_s(\lambda_{n+E_l(n)})=\lambda_{n+D_r(n)}.         \tag{4}
$$

这把 [104 式 (4)](104-sparse-comparison.md) 中的序数比较写成了一个**固定有限前缀的推前**。两者的下标均按当前删头 $r,l$ 计算。没有用 $W_s$ 是哪一类高层见证的测度。

## 3　足以给出平移的特例

若 $W_s$ 在 $G$ 中与某个有限非降高度串 $\vec h$ 的积 RK 等价，则由 (1) 在所有充分大的 $j$ 上

$$
                        w_s(\lambda_j)=\lambda_{j+|\vec h|}.
$$

因为互相推前给两个方向的有序商嵌入。按 (4) 便得

$$
                       D(n)-E(n)=r-l+|\vec h|
                                         \quad\text{最终成立}.
$$

因此两列删去各自有限开头后逐项相同。此条件包括 $W_s$ 主的情形。任意有限高度串亦可先按 [100](100-permuting-products.md) 排序。

更弱地，只要 $w_s(\lambda_j)=\lambda_{j+c}$ 对充分大的 $j$ 成立即可。110 只保证 $W_s$ 为有限积的推前，并未证明其与某个这样的积等价。一般的推前会遗失信息，不能把前述双向商比较直接用于一个单向推前。
