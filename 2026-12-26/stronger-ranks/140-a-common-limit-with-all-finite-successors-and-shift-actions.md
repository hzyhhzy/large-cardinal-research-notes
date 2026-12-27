# 140　把有限行同时接到同一极限和它的所有有限后继

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [139](139-a-single-ambient-map-gives-a-compatible-array-of-rows.md) 的 $\mathsf{Row}^j$、$d_i,D_i,H_i,j_i,p_{i,k}$。本篇把所有有限行同时送入一座传递 ZF 模型 $W$。该模型保留了每个有限首段的真实秩，且有一批临界点不同、目标相同的全层图，包含这些图的**整张图作为集合**。所有自然数的严格增映射还同时作用在这一座模型和所有行上。

第一节给出这里所需的有界版本直证。它属于常用的首次极限构造，可参看 [incoming 64](../incoming/64-first-new-seed-breaks-extensionality.zh-CN.md) 第二节和那里所引 Schlutzenberg 的工作。下文不对一般的任意直极限作良基性假定。

## 一　所需的首次极限

考虑

$$
       V_\Lambda\xrightarrow{j_0}V_\Lambda
           \xrightarrow{j_1}V_\Lambda\xrightarrow{j_2}\cdots .
$$

取任意足够高的 $j$ 固定极限 $\Gamma<\Lambda$，各 $j_i$ 都固定 $\Gamma$。此时

$$
       j_i\big(\langle j_k\restriction V_\Gamma:k\ge i\rangle\big)
                 =\langle j_k\restriction V_\Gamma:k\ge i+1\rangle       \tag{1}
$$

按两端尾列都从 $0$ 编号。这样的 $\Gamma$ 无界，因从任意高度连续上取可数个 $j$ 像后取上确界即可，必要时先加 $\omega$。

先验证固定 $V_\Gamma$ 上直极限的序数部分良基。若不然，对各阶段 $i$ 记 $A_i$ 为使 $[i,\alpha]$ 的严格前段非良基的 $\alpha<\Gamma$。阶段 $0$ 的像在该序中共尾，故 $A_0$ 非空。删掉有限段不改直极限，定义 $A_i$ 只需 (1) 的尾列。由 (1)，$j_i(A_i)=A_{i+1}$。于是各 $\min A_i$ 在极限中代表同一个点。但这一点的严格前段若非良基，取其无极小项的非空子集，任一成员就有非良基的严格前段。这在表示该成员的阶段违背 $\min A_i$ 的最小性。这里不需要把非良基转成无穷下降列。

成员关系沿秩严格下降，故也良基。各阶段嵌入直极限是初等的，有限参数和一个待检验的存在见证总可比较到同一阶段，按公式归纳即可。外延性随之成立。坍缩及全部有限阶段到坍缩的图在 $V_\Lambda$ 中。具体地，序数直极限的域由 $\omega\times\Gamma$ 编号，其序型小于 $\Lambda$，用 $\Lambda$ 的封闭性。这给出了各项坍缩秩的共同界。

所有这样的 $V_\Gamma$ 直极限嵌在全高直极限中，像对成员向下封闭，因为各图固定 $\Gamma$，且不同阶段的表示可以移到公共的更晚阶段。故全高直极限也是良基外延的，坍缩为 $W\subseteq V_\Lambda$，其各图记作

$$
             p_i:V_\Lambda\prec W,\qquad p_k p_{i,k}=p_i\quad(i\le k).
                                                                        \tag{2}
$$

序数高度至少是 $\Lambda$，故恰为 $\Lambda$。任意有限组 $W$ 中的参数都在某个共同的 $p_i$ 的值域。特别 $W\models\mathrm{ZF}$。

由 (1) 与坍缩的唯一性，
$j_m(p_i\restriction V_\Gamma)=p_{i+1}\restriction V_\Gamma$
在 $m\le i$ 成立。于是

$$
 \begin{cases}
        j_m(p_i(x))=p_{i+1}(j_m(x)) & m\le i,\\
        j_m(p_i(x))=p_i(x) & m\ge i .
 \end{cases}                                                          \tag{3}
$$

在 $m=i$ 两式相容。第二式用 (2) 改到阶段 $m$ 再用第一式即可。每个 $j_m\restriction W$ 为初等自图，因为把所用参数都写成 $p_i(x)$ 且 $i\ge m$ 后，可直接用 (3) 和三张初等图检验。

## 二　遗传最终固定和真图的范围

令

$$
             E_*=\bigcup_i\operatorname{Fix}(j_i).
$$

不动元集合递增。由 (3) 和传递性，

$$
             W=\{x\in V_\Lambda:\operatorname{tc}(\{x\})\subseteq E_*\}.
                                                                        \tag{4}
$$

反方向可按秩归纳。设右边的 $x$ 所有成员都已在 $W$，且 $j_k(x)=x$ 对 $k\ge n$ 成立。取足够大的上述 $\Gamma$，使 $x\in V_\Gamma$。令

$$
          x_k=\{y\in V_\Gamma:p_k(y)\in x\}\qquad(k\ge n).
$$

每个 $y$ 的秩小于等于 $p_k(y)$ 的秩，故 $x_k\in V_\Gamma$。按 (3) 前的有界图等式，$j_k(x_k)=x_{k+1}$。则 $p_n(x_n)=x$。确实，每个候选成员都能移到某个 $k\ge n$ 用 $p_k$ 表示，当它属于 $x$ 或 $p_n(x_n)$ 时其表示元在 $V_\Gamma$ 中。取共同阶段即可逐项检验。

令 $\delta=\sup_{i<\omega}d_i$。有

$$
      V_\delta^W=V_\delta,\qquad p_i(d_i)=\delta,\qquad
      p_i\restriction V_\xi\in W \quad(\xi<\delta).                    \tag{5}
$$

第一式由所有低秩集合都最终逐点固定。第二式因 $p_i$ 逐点固定 $V_{d_i}$，而极限里低于 $p_i(d_i)$ 的序数全能在某个阶段表示成低于 $d_k$ 的序数，此后不再移动。最后，取 $k\ge i$ 使 $\xi<d_k$。由 (3)，$j_k$ 逐项固定这张限制图的值，也固定定义域且在其上逐点不动，故固定整张图。其元素遗传最终固定，应用 (4) 即得。

相反，

$$
                        p_i\restriction V_\delta\notin W.              \tag{6}
$$

否则足够晚的 $j_k$ 固定该图，且依 (3) 逐项固定其值。代入 $d_k\in V_\delta$，会有 $p_i(d_k)=p_i(d_{k+1})$，与单射性矛盾。(5) 给所有严格低段，并未把它们的总并作为一张图交给 $W$。

## 三　$\omega+\omega$ 的每个有限子阵都是实际数据

现在下标从自然数扩至所有 $a<\omega+\omega$。定义

$$
             d_{\omega+r}=p_i(d_{i+r}),\qquad
             D_{\omega+r}=p_i(D_{i+r})\qquad(r<\omega).
$$

由 139 第二节和 (2)，右端与 $i$ 无关。特别 $d_\omega=\delta$。对 $r<s<\omega$ 定义

$$
        H_{\omega+r,\omega+s}=p_i(H_{i+r,i+s}),\qquad
        q_{\omega+r,\omega+s}=p_i(q_{i+r,i+s}).
$$

这两式同样与 $i$ 无关。对于跨过 $\omega$ 的位置，先定义

$$
        H_{a,\omega}=p_{a+1}(H_a),\qquad
        q_{a,\omega}=p_a\restriction V_{d_a+2}\qquad(a<\omega),
$$

再令

$$
 \begin{aligned}
        H_{a,\omega+s}&=q_{\omega,\omega+s}(H_{a,\omega}),\\
        q_{a,\omega+s}&=q_{\omega,\omega+s}\circ q_{a,\omega}
                                         \qquad(0<s<\omega).
 \end{aligned}
$$

以上各项都在 $W$。对任意**有限**下标集合，取自然数 $n$ 大于其中每个有限下标。保留有限下标，把 $\omega+r$ 改为 $n+r$，在原来的有限行中取数据，然后整体用 $p_n$ 搬运，就得到相应的新数据。非平凡的一处是

$$
     p_n(H_{a,n})=p_{a+1}(H_a),\qquad
     p_n(q_{a,n})=p_a\restriction V_{d_a+2},
$$

因 $p_n$ 在 $V_{d_a+2}$ 上逐点不动，所以第二式也保持整个定义域。其余用 139 的三角形复合式。

因此，139 的 (3)、(4)、(5) 对任意 $a<k<\ell<\omega+\omega$ 全部在 $W$ 中成立。特别

$$
 \begin{gathered}
       W\models\mathsf{Row}(d_a,d_k,H_{a,k},q_{a,k}),\qquad
       q_{a,k}(D_a)=D_k,\\
       H_{a,\ell}=q_{k,\ell}(H_{a,k}),\quad
       q_{a,\ell}=q_{k,\ell}\circ q_{a,k},\qquad
       d_k\in S_{a,\ell}.
 \end{gathered}                                                       \tag{7}
$$

$S_{a,\ell}$ 仍表示对应首跳集。所有早期行与后期行的三角形内，139 式 (5) 的整图固定、普通复合交换都成立。固定一个 $a<\omega$，还同时有

$$
       P_a^r=p_a\restriction V_{d_{a+r}}\in W,\qquad
       W\models P_a^r:V_{d_{a+r}}\prec V_{d_{\omega+r}}
                                       \qquad(0<r<\omega).             \tag{8}
$$

所用定义域是外部真实秩，目标是 $W$ 的完整内部秩，二者都是封闭高度。图 $P_a^r$ 一并搬运其定义域里的后续行，特别延长 $q_{a,\omega}$。不同 $r$ 时它们逐段相容。

序列 $(d_{\omega+r},D_{\omega+r}:r<\omega)$ 和整个只含无穷下标的部分都在 $W$，即取 $p_0$ 对原有限表的像。前半部整列不在 $W$，因为 $\delta=d_\omega$ 在 $W$ 中封闭，而它在外部有可数共尾列。故 (7) 是所有有限子阵共存，并不宣称整个双重序列属于 $W$。

## 四　同一批图同时搬运全部行

对每个有限 $i$，$j_i\restriction W$ 在下标上漏去 $i$ 而保留次序，并固定每个 $\omega+r$。具体地，令

$$
       h_i(a)=
         \begin{cases}
             a & a<i\text{ 或 }a\ge\omega,\\
             a+1 & i\le a<\omega .
         \end{cases}
$$

则

$$
       j_i(H_{a,k})=H_{h_i(a),h_i(k)},\qquad
       j_i(q_{a,k})=q_{h_i(a),h_i(k)}.                                 \tag{9}
$$

先看 $k=\omega$。若 $i\le a$，由 (1)、(3) 及尾列的搬运有 $j_i(H_{a,\omega})=H_{a+1,\omega}$，对 $q$ 由有界的 $p_a$ 图等式即可。若 $i>a$，由 (3) 逐项固定 $H_{a,\omega}$ 这一对象，又固定 $q_{a,\omega}$ 的定义域每一项和所有值。对于 $k<\omega$，由 (7) 可唯一恢复 $H_{a,k}$ 和 $q_{a,k}$，因为 $q_{k,\omega}$ 单射。无穷下标部分全由 $p_0$ 搬入，被所有 $j_i$ 固定。再用 (7) 的复合即得 (9)。各 $D_a,d_a$ 的下标搬运亦同。

于是 [incoming 83](../incoming/83-all-increasing-maps-act-on-the-stable-model.zh-CN.md) 的任意自然数严格增映射 $f\mapsto J_f$ 在 $W$ 上同时搬运这整片数据。它对有限下标作用为 $f$，对所有 $\omega+r$ 都不动。这里仅需把 $f$ 分成有限遗漏的逐次逼近，每个给定对象都被足够晚的 $j_i$ 固定，故逐项取值稳定。由 (9)，这些图在同一座 $W$ 上同时作用于所有不同临界点和所有包含、复合、交换方块。

(9) 对更长的 (8) 不可逐字套用。若 $a<i<a+r$，则 $j_i$ 固定 $p_a$ 的每个值，却把输入 $d_i$ 移到 $d_{i+1}$。所以 $j_i(P_a^r)$ 不能是 $p_a$ 的另一个限制。下篇保留各固定长度 $r$，使用间隔足够大的有限元组。
