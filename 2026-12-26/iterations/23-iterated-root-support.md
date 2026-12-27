# 反复应用的根的精确支撑

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用 [17](17-ordinal-root-test.md)、[26](../main/26-independent-roots.md)、[28](../main/28-finite-support.md) 和 [30](../main/30-ordinal-support.md)。$P=M_\omega$，$k=k_0$，$k_{b+1}=k_b\cdot k_b$，$\lambda_b=k^{\circ b}(\lambda)$。$R(u)=u[\Theta]$，$B(\xi)=\{j<\omega:\xi\notin R(v_j)\}$。左侧指标较小的普通复合记为 $g_S$。本稿的应用和比较均在 $H_*$ 上。

对任意非空有限 $S\subset\omega$，令 $j=\max S$，$m=|S|$，

$$
          z_S=g_{S\setminus\{j\}}\cdot v_j,\qquad
          \rho_S=\operatorname{crit}(z_S)=g_{S\setminus\{j\}}(\kappa_j).
$$

特别 $z_{\{i,j\}}=v_i\cdot v_j$ 对 $i<j$ 成立。

**定理。**

$$
 \begin{aligned}
 z_S\cdot z_S&=k_{m-1},& z_S\cdot k&=k_{m-1}\cdot k,\\
 z_S\in O_F&\iff S\subseteq F \quad(F\text{ 有限}),&
 z_S\in D_A&\iff S\subseteq A \quad(A\subseteq\omega).
 \end{aligned}
$$

同样长度的各 $\rho_S$ 严格按 $S$ 的递增枚举的字典序排列，且在 $\lambda_{m-1}$ 中共尾。另有

$$
        B(\rho_S)=[0,j]\setminus(S\setminus\{j\}).
        \tag{1}
$$

因而这些临界点恰为每个非空有限遗漏集提供了一个代表。这并不说根自身的支撑是 $B(\rho_S)$。

## 1. 关于应用的等式

对任意相关提升 $u$，令 $u'=u\cdot u$。由 17 §1，

$$
                 \operatorname{Eq}(u,u')=\operatorname{ran} u.
$$

这个式子可在 $H_*$ 上对一般参数、在 $\Theta$ 上对序数使用。由 30 §1 的计算，$g_S[H_*]=\bigcap_{i\in S}v_i[H_*]$，因为剥掉最小项时同一计算对任意元素有效。由应用的基本等式，

$$
 g_S=z_S\circ g_{S\setminus\{j\}},\qquad
 z_S\cdot z_S=g_{S\setminus\{j\}}\cdot k=k_{m-1}.
$$

第二式用了 $v_i\cdot k=k_1$ 和左自分配律。特别 $z_S(\rho_S)=\lambda_{m-1}$，而 $R(z_S)$ 漏掉整个区间 $[\rho_S,\lambda_{m-1})$。

若 $h<\min S$，则 $x_h\in g_S[H_*]$。确实逐个 $i\in S$ 有 $x_h\in I_i[X]\subseteq v_i[H_*]$。故 $x_h\in z_S[H_*]$，从而

$$
    z_S\cdot v_h=k_{m-1}\cdot v_h,\qquad
    v_h(\eta)\in R(z_S)\ \longleftrightarrow\ \eta\in R(z_S).
    \tag{2}
$$

第一式用低图唯一性，第二式把左边写成 $z_S(v_h(\eta))=k_{m-1}(v_h(\eta))$ 后用第一式和单射性。

若 $m>1$，令 $i=\min S$，$T=S\setminus\{i\}$。由 $z_S=v_i\cdot z_T$ 和 (2)，

$$
 \begin{aligned}
 z_S\cdot k
    &=v_i\cdot(z_T\cdot v_i)=v_i\cdot(k_{m-2}\cdot v_i)
     =k_{m-1}\cdot k,\\
 v_i(\eta)\in R(z_S)&\iff \eta\in R(z_T).
 \tag{3}
 \end{aligned}
$$

第二式用 $z_S\circ v_i=v_i\circ z_T$ 和 $k_{m-1}\circ v_i=v_i\circ k_{m-2}$。单点情形 $z_S\cdot k=k_1=k\cdot k$。

## 2. 序数判据

对有限 $F$，

$$
               z_S\in O_F\quad\Longleftrightarrow\quad
                     R(g_F)\subseteq R(z_S).
                     \tag{4}
$$

反向按 17 §3，用 $g_F$ 支配 $z_S$，在 $O_F$ 内恢复图。正向取该节中 $q_F:O_F\to G$，并比较两条内部参数可定义的初等映射。

* 先过 $q_F$，再用 $k_{m-1}\in G$ 的混合超幂。
* 先用 $z_S$ 的混合超幂，再用 $q_F$ 在其中的像。

两目标分别为 $P[k_{m-1}\cdot k]$ 与 $P[z_S\cdot k]$，由第 1 节相同。可定义嵌入唯一性给出对 $\xi<\Theta$ 有 $k_{m-1}(g_F(\xi))=z_S(g_F(\xi))$。由等化子即得正向。这里只需序数上的唯一性。

## 3. 字典序和遗漏集

$m\ge2$ 时 $\lambda_{m-2}\le\rho_S<\lambda_{m-1}$，由临界点公式归纳。对 $h<\min S$，由 (2)，$v_h$ 把 $\lambda_{m-2}$ 下的序数送到 $R(z_S)$ 中。又 $v_h(\lambda_{m-2})=\lambda_{m-1}$，所以

$$
                 v_h[\lambda_{m-2}]\subseteq \rho_S .
                 \tag{5}
$$

这表明同长字典序中首项较小的整组临界点都严格较小。首项相同时剥掉共同的 $v_i$ 即可归纳。单点情形只是原临界列的递增性。

每个 $\beta<\lambda_{m-1}$ 最终在所有 $R(v_h)$ 中，由 30 §1 可知。因此 $m\ge2$ 时它在充分大 $h$ 的 $v_h[\lambda_{m-2}]$ 中。再用 (5) 即得共尾性。特别只要首项无界，任一固定长度的这类临界点就共尾。

最后，若 $h\in S\setminus\{j\}$ 或 $h>j$，则由 $R(g_{S\setminus\{j\}})$ 的公式或 30 §1 的剥项规则有 $\rho_S\in R(v_h)$。其余 $h$ 先剥掉所有小于 $h$ 的首项，这不改变所属 $R(v_h)$。剩下单点时因为 $\kappa_j\in[\kappa_h,\lambda)$ 而失败。剩下至少两项时 $h$ 严格小于最小项，由 (5) 及 $v_h(\lambda_{m-2})=\lambda_{m-1}$ 排除所属，这里 $m$ 用剥项后的长度。故有 (1)。

## 4. 支撑必要性

$S\subseteq F$ 蕴涵 $z_S\in O_F$。为证反向对 $m$ 归纳，单点情形见 26。设 $m>1$ 且 $z_S\in O_F$。由 (4) 及 (2) 可逐项剥去 $F$ 中小于 $i=\min S$ 的成员，仍有 $R(g_F)\subseteq R(z_S)$。若 $i\in F$，用 (3) 去掉 $i$，得到

$$
                   R(g_{F\setminus\{i\}})\subseteq R(z_{S\setminus\{i\}}).
$$

由 (4) 及归纳即得结论。

若 $i\notin F$，此时 $F$ 每项均大于 $i$。取一个 $m$ 元集 $W$ 使 $\min W>i$ 且 $\rho_W\in R(g_F)$，即可矛盾。因为按字典序 $\rho_S<\rho_W<\lambda_{m-1}$，这整个区间不交 $R(z_S)$。

构造 $W$ 时允许先在两个指标组中同时插空一位。精确说，若 $F$ 至少有 $m-1$ 项，取前 $m-1$ 项作 $W$ 的初段，最后一项为它们最大者的后继 $b$。若 $b\in F$，先对 $S,F$ 同时施 [26 §3](../main/26-independent-roots.md) 的 $h_b$。$\min S=i$ 不变，$F$ 前 $m-1$ 项不变，而现在 $b\notin F$。所用的值域包含仍成立，因为这些图及 $\Theta$ 被搬到相应的图和 $\Theta$，该断言在传递模型间绝对。若 $F$ 项数不足，先把 $F$ 向右延伸成 $m-1$ 项，再添上一个后继。两种构造均由 (1) 得 $B(\rho_W)\cap F=\varnothing$，即所需的所属。

最后若 $z_S\in D_A$，由 [17 §4](17-ordinal-root-test.md) 它属于某个 $O_{A\cap r}$，其中 $r$ 足够大使低图在 $I_r[X]$ 中。故 $S\subseteq A$。反向平凡。
