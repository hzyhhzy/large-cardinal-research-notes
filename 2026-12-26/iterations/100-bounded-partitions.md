# I1 有界种子底集的非交叉分划及全部可数型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿把 [极限模型 65](../limit-models/65-noncrossing-partitions.md) 的普通值域运算换为 [99](99-general-bounded-crossing.md) 的 $B$ 运算。只取一张 I1 低图 $i$，$i_0=i$、$i_{n+1}=i_n\cdot i_n$，临界列为 $\kappa_n$，共尾于 $\lambda$。设 $X=V_{\lambda+1}$，

$$
        e_j^r=i_{j+1}^{\circ(r-j-1)}\cdot i_j \qquad (j<r).
$$

空次幂为恒等，故 $e_j^{j+1}=i_j$。在 $X$ 上省略自然延拓的正号。对于 $y\in X$，同时检验

$$
                     y\in B(e_j^r)\qquad (j<r<\omega).
$$

**定理。** 任意有限多个正检验的交为 $B(L)$，其中 $L$ 由 §1 的普通复合递归给出。全部正负检验型与如下数据一一对应，所有数据都能以 $X$ 中的单个点实现。

* 任意 $F\subseteq\omega$，允许无限。
* $F$ 的一个非交叉分划，每块都是有限集。

非交叉指不存在 $a<b<c<d$，使 $a,c$ 同属一块，$b,d$ 同属另一块。$F=\{j:y\notin B(i_j)\}$。若 $h(j)$ 为 $j\in F$ 所在块的最大元，则

$$
 y\in B(e_j^r)\iff
 \begin{cases}
     \text{真} & F\cap[j,r)=\varnothing,\\
     j\in F,\quad j<h(j)=\max(F\cap[j,r)) & F\cap[j,r)\ne\varnothing .
 \end{cases}                                                     \tag{1}
$$

式中 $j\notin F$ 时第二个条件自动假。下面实现可数型时只用有限高度图和低秩截段，不用 I2 迭代。

## 1. 有限交

普通复合的次序从左到右列，最左项在最外层。给有限非空约束族 $\mathcal T$，最大高度为 $r$，$T=\{j:(j,r)\in\mathcal T\}$。空族的 $L$ 约定恒等。用两条计算。

* $s<r$，$i\le j<s$ 时，由 99 式 (2) 有

$$
                B(e_i^s)\cap B(e_j^r)
                    \subseteq B(w),\qquad w=i_s^{\circ(r-s)}.
$$

* $i<s<r$，$j<i$ 或 $s\le j<r$ 时，

$$
                             e_j^r\in B(e_i^s).                   \tag{2}
$$

事实上普通值域就足够。若 $j\ge s$，$e_j^r$ 由 $i_s=e_i^s\cdot e_i^s$ 定义。若 $j<i$，在 $i_{r-1}\circ\cdots\circ i_{j+1}$ 中先把 $i_i$ 越过 $i_{i+1},\dots,i_{s-1}$ 移至这些因子的外侧，成为 $e_i^s$。它还要移过更高因子。用 $i_s\circ e_i^s=e_i^s\circ e_i^s$ 及 $i_t\circ e_i^s=e_i^s\circ i_{t-1}$（$t>s$），后者由 $e_i^s\cdot i_{t-1}=i_t$。故 $e_i^s$ 能作最外项，得到 (2)。同高度 $j<i<s=r$ 的情形用第一次移位即够。

若存在较低约束 $(i,s)$ 和 $j\in T$ 使 $i\le j<s$，先交 $B(w)$。把每个 $(a,t)$（$t>s$）改成 $(a,s)$ 若 $a<s$，否则删除。低于等于 $s$ 的各项保持。对新族递归得到 $L'$，取

$$
                         L=w\circ L'.                             \tag{3}
$$

为证，任何 $p=e_a^t$，$t\le s$，都满足 $w\in B(p)$，因 $i_t=p\cdot p$，故 $B(p)\cap B(w)=B(w\circ p)$。若 $s<t\le r$，写 $w_t=i_s^{\circ(t-s)}$。对 $a\ge s$，$B(w)\subseteq B(w_t)\subseteq B(e_a^t)$，用 $w_t=i_{t-1}\circ\cdots\circ i_s$ 移项。对 $a<s$，$e_a^t=w_t\cdot e_a^s$，故

$$
         B(e_a^t)\cap B(w_t)=B(w_t\circ e_a^s)
                            =B(e_a^s)\cap B(w_t).
$$

再交 $B(w)$ 就得到对应的替换。最后若 $\bigcap_p B(p)=B(L')$，则 $\bigcap_p B(w\circ p)=B(w\circ L')$，见 [98 式 (7)](98-bounded-crossing.md)，沿 $w$ 取像的证明适用于有限族。新族为空时只保留 $B(w)$。这给出 (3)。

若不存在上述交错或同位情形，令 $L'$ 递归处理低于 $r$ 的全部检验。则

$$
                    L=\left(\bigcirc_{j\in T}^{\uparrow} e_j^r\right)
                                             \circ L' .           \tag{4}
$$

对每个 $j\in T$，由 (2) 有 $e_j^r\in B(L')$，同时它在所有更大下标的同高度项的底集中。从最大下标起逐个用 [80 式 (3)](80-bounded-mutual-obstruction.md) 取交，即得 (4)。两种递归中最大高度均严格减小。

## 2. 型的限制

取 $y\in X$ 和 $F$ 如上。对 $d\in F$ 写

$$
                         D_d=\{i<d:y\in B(e_i^{d+1})\}.
$$

若 $i\in D_d$，则 $i\in F$，否则 $B(i_i)$ 与 $B(e_i^{d+1})$ 的交迫使 $y\in B(i_d)$，由 99 的同位情形。

若 $F\cap[j,r)=\varnothing$，则 $y\in\bigcap_{j\le t<r}B(i_t)=B(i_j^{\circ(r-j)})$，故通过 $e_j^r$ 的检验。若 $d=\max(F\cap[j,r))$ 存在，全部 $[d+1,r)$ 的空位通过，故 $y\in B(i_{d+1}^{\circ(r-d-1)})$。按 §1 的替换，此时 $e_j^r$ 的检验等价于 $e_j^{d+1}$ 的检验，亦即 $j\in D_d$，其中 $j=d$ 时必然不通过。

若 $d<e$ 同在 $F$，$i\in D_d$、$j\in D_e$，则

$$
                              j<i\quad\text{或}\quad j>d.         \tag{5}
$$

因为否则由 (3) 的前提，$y\in B(i_{d+1}^{\circ(e-d)})$，排除 $e\in F$。于是不同的 $D_d$ 不交，有非空 $D_d$ 的右端点 $d$ 不能属于更晚的 $D_e$。所以全部

$$
                       D_d\cup\{d\}
                  \quad(d\in F\setminus\bigcup_eD_e)
$$

构成 $F$ 的非交叉分划，由 (5) 判非交叉。每块有限。前面的检验即为 (1)。

## 3. 单个有限块的见证

给非空有限 $S$，$b=\max S$，$s=b+1$，置

$$
          p_S=\left(\bigcirc_{a\in S\setminus\{b\}}^\uparrow
                                    e_a^s\right)\cdot i_b .
$$

这是低图，用空积时 $p_{\{b\}}=i_b$。对每个 $a\in S\setminus\{b\}$，$p_S\in B(e_a^s)$，因同高度的前项在后项普通值域内，见 §1，故上式中各前项均可推过 $e_a^s$，使它成为最外因子。若 $j<s$ 且 $j\notin S$，各因子及 $i_b$ 都在 $B(i_j)$，由 (2) 和同高度的情形，故 $p_S\in B(i_j)$。

有 $p_S\notin B(i_b)$。若属于，则全部所用的 $e_a^s$（$a<b$）也在 $B(i_b)$，故由正延拓的唯一原像可反读 $i_b$，违反 [57 式 (2)](57-i1-bounded-ultrapower.md)。于是对于 $a\in S\setminus\{b\}$，亦有 $p_S\notin B(i_a)$，因为 $B(i_a)\cap B(e_a^s)$ 会迫使通过 $i_b$。所以 $p_S$ 的首种支撑在 $[0,s)$ 上恰为 $S$。

还要消去 $s$ 以上的全部活动位置。把下列序列平坦编码为 $y_S\in X$，

$$
                 \left\langle
                  (i_s^{\circ(n-s)}\cdot p_S)|V_{\kappa_{2n}}
                                                    :n\ge s\right\rangle.
                                                                    \tag{6}
$$

各项都在 $V_\lambda$，因为输入秩有界且所用是秩入秩图。给定 $i_s$，$p_S$ 与 $y_S$ 可以相互恢复。正向由公式，反向对 $\xi\in V_{\kappa_{s+n}}$，令 $a_n=i_s^{\circ(n-s)}$，则 $a_n(\xi)\in V_{\kappa_{2n}}$，且

$$
                     (a_n\cdot p_S)(a_n(\xi))=a_n(p_S(\xi)).
$$

沿 $a_n$ 反读即可。这些定义可在有相应参数的模型 $L(B(q))$ 内作，所得秩段一致，因为在每个有界秩段上的运算实际相同，$V_{\lambda+1}^{L(B(q))}=B(q)$。

因此对 $j<s$，$y_S\in B(i_j)\iff p_S\in B(i_j)$，因 $i_s\in B(i_j)$。对 $a\in S\setminus\{b\}$，同样 $y_S\in B(e_a^s)$，因 $i_s=e_a^s\cdot e_a^s$。若 $j\ge s$，则

$$
                   i_s^{\circ(j+1-s)}\cdot p_S
                               = i_j\cdot(i_s^{\circ(j-s)}\cdot p_S)
                                        \in B(i_j).
$$

由此图及 $i_{j+1}\in B(i_j)$ 在 $L(B(i_j))$ 内统一算出 (6) 从 $j+1$ 起的各项。缺失的有限首段在 $V_\lambda$。故 $y_S\in B(i_j)$。综上，$F(y_S)=S$，且 $D_b(y_S)=S\setminus\{b\}$。由 (5)，这实现单块 $S$ 的全部检验。

## 4. 任意有限或无限的型

给定非交叉分划，记 $B_0$ 为各块最大元的集合。每个 $b\in B_0$ 取

$$
                S_b=\{i\in F:i\le b\le h(i)\}.
$$

同 [极限模型 65 §4](../limit-models/65-noncrossing-partitions.md) 的方式，将各个 $y_{S_b}$ 按 $b$ 递增编成单个 $y\in X$。任一固定检验 $B(e_j^r)$ 在 $y$ 上等价于各分量分别通过。向下由解码。向上需核对整列能取到。每个固定的 $i<r$ 最多出现于有限多个 $S_b$，因 $h(i)$ 有限。故从某处起所有 $S_b$ 都包含于 $[r,\infty)$。由 $i_r\in B(e_j^r)$ 及分划的实数码，可在 $L(B(e_j^r))$ 内统一算出后面的 $p_{S_b}$ 与 (6)。再补有限多个已通过的分量即可。

所以 $F(y)=\bigcup_b S_b=F$。给 $i\in F$ 非块最大元，置 $d=h(i)$。对任意 $b\in B_0$ 检查 $y_{S_b}$ 是否通过 $e_i^{d+1}$。若 $b<i$，支撑与 $[i,d]$ 不交。若 $i\le b\le d$，实际 $b>i$，且 $i\in S_b$，由单块检验得通过。若 $b>d$，则 $S_b\cap[i,d]=\varnothing$，否则有 $i<j<d<h(j)$，违反非交叉。故 $y$ 通过所需各项。对每个 $b\in B_0$，它本身的分量迫使所有 $e_b^t$（$t>b$）都不通过。结合 (5) 就排除额外的正检验。空型取空集。由此实现全部型。
