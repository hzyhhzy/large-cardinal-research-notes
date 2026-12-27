# 120　把共同初段取得任意高，并另用一位切换真实外图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[117](117-a-power-set-of-transitive-models-with-common-actions.md) 通过各张子表控制共尾性。这里同时得到两种低处行为。第一批模型在任意指定的高初段都彼此相同。第二批模型拥有外界的真实初段，因而可以全部保留完整的 $10^+$ 和 [111](111-height-spectra-and-a-unique-critical-limit.md) 的 $\mathsf Z_{\rm cof}$。两批嵌入到同一包含偏序，仍由相同的外部图同时作用。

## 一　预留共同高度

设 $\mathsf{Span}(d_0,L,H_0)$。给定 $\tau,\alpha<L$。在 118 的构造中先使 $d>\tau$。若要把外图高度或预留高度放得更高，可在这一步再换起点。

此时存在 $V_L$ 中的真实 $\mathsf Z_{\rm cof}(d,b,p)$，见 111 第四节，且 $p$ 可取为某个原首跳图的适当限制。同一张图截到 $V_{d+\omega\cdot2+1}$ 就见证 $10^+(d)$，临界点测度为原共同测度 $D$。选一个极限高度

$$
                   \delta>\alpha,\quad \delta>K_d+\omega,\qquad
                   \delta<L
$$

使这些图和完整的有界秩检验都在 $V_\delta$ 内。可将 $\delta$ 取为更晚的一处原首跳，故它本身封闭。若另有任意预先给定的有界秩数据，亦可一并要求其秩低于 $\delta$。

在 118 选更高的自聚点，并把 116 的全部区间取在 $\delta+\omega$ 以上。因为推前测度含尾段，这不影响统一化。记 $\chi_i=K_{\gamma_i}$ 及 $F_J,F_{>i}$ 如 117。继续先在 $V_L$ 内作内模型构造，保留

$$
           W=L(V_{d+1},\mathscr U_d,F),\qquad
           B_i=L(V_{\gamma_i+1},\mathscr U_{\gamma_i},F_{>i}).
$$

$W$ 是 117 的全部开关都取可数共尾的那座模型，但其中 $K_d$ 仍正则。各 $B_i$ 则在 $\chi_i$ 处正则。

## 二　由同一初段生成的两批模型

取 $Y=V_\delta^W$，对 $J\subseteq\tau$ 令

$$
                 M_{0,J}=L(Y,F_J),\qquad
                 M_{1,J}=L(V_{\delta+1},F_J).                         \tag{1}
$$

每个模型都从所列资料的传递闭包开始逐层定义，均为传递 ZF 内模型。两项分别有

$$
                  V_\delta^{M_{0,J}}=Y,\qquad
                  V_{\delta+1}^{M_{1,J}}=V_{\delta+1}.
$$

第一式用 $Y\in W$ 以及 $M_{0,J}\subseteq W$。这里 $F_J$ 可由 $F,J$ 截取，$J$ 属于真实 $V_{d+1}$，因而也在 $W$ 中。由于 $Y$ 的秩为 $\delta$，$Y\in V_{\delta+1}$，同一列下标还给

$$
                                M_{0,J}\subseteq M_{1,J}.
$$

第一批模型保留 $V_{d+1},\mathscr U_d$ 及 09 编码的 $P(d,D)$。其中 $K_d$ 正则，因为每个模型包含于 $W$。内部短图 $s:V_{d+1}\prec V_{B+1}$ 且临界点为 $d$ 也不可能。为避免目标秩段在嵌套模型间变化的问题，这里直接用第三节的共同作用，对任意这样的 $s$ 另行要求固定它，再用 114 第四节的内部检验。

第二批拥有真实的 $V_{\delta+1}$，所以都包含第一节的同一 $\mathsf Z_{\rm cof}$ 和 $10^+$ 见证，且正确判断它们。它们也保留 $K_d$ 在外部的一条可数共尾列。

现在若 $j\notin J$，则两批都包含于 $B_j$。因为整座 $V_{\delta+1}$ 及 $Y$ 都是 $V_{\gamma_j+1}$ 的元素，表 $F_J$ 又如 117 第三节在 $B_j$ 内。故有

$$
 \operatorname{cf}^{M_{\epsilon,J}}(K_d)
       =\begin{cases}K_d&\epsilon=0,\\\omega&\epsilon=1,\end{cases}
 \qquad
 \operatorname{cf}^{M_{\epsilon,J}}(\chi_j)
       =\begin{cases}\chi_j&j\notin J,\\\omega&j\in J.\end{cases}      \tag{2}
$$

同一初段内的全部模型共享相同的真实图见证，或同时没有相应的内部短图，取决于 $\epsilon$。式 (2) 连同低处参数和表的包含给出

$$
     M_{\epsilon,J}\subseteq M_{\epsilon',J'}
          \quad\Longleftrightarrow\quad
                       \epsilon\le\epsilon'\ \text{且}\ J\subseteq J'.
$$

和 117 同理，两个模型生成的最小同高传递 ZF 模型由下标逐位取并得到。

## 三　同时使用同一批嵌入

取 116 第四节的共同作用 $Q_n$。使其同时固定 $\delta$，并按需固定 $W$ 中任给的有限组元素。后一项由 114 第二节，对 $W$ 的参数采用整表 $F$，用一个低谓词合并所需的 $V_{d+1}$ 资料即可。其临界点仍可在 $d$ 下任意高。

于是该图保持 $W$ 的定义和整个 $Y$，还固定 $V_{\delta+1}$ 及每张 $F_J$。逐公式相对化得到同一张图同时初等作用在 (1) 的全部模型上。若第一批中出现内部短图，则它也是 $W$ 的一个元素，故可以额外要求固定它，完成第二节的排除。这里并未要求共同作用固定第二批所保留的外图本身。

最后取足够高的原首跳 $T$，如 117 第四节同时截成高度 $T$ 的模型。所有结论包括 (2) 均保留。故在 $V_L$ 内，任何给定的序数长度与预定初段下界都允许这样一批传递集合模型。特别是单看 $\epsilon=1$ 的子族，已经是一整套共享任意高真实初段、全部满足 $10^+$ 及 $\mathsf Z_{\rm cof}$ 的模型。理论强度来自共同初段中的实际见证，模型之间的差别则由更高处各 $\chi_j$ 的不同共尾性见证。
