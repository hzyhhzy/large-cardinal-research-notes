# 所有足够长前缀的一致固定

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [47](47-eventual-ordinal-stability.md)、[36](36-stationary-indices.md) 与 [28](28-seed-hulls.md)。以下所有见证和普通复合取 $H_*$ 上的作用。$g_S$ 为有限集 $S$ 的升序普通复合，$\ell=|S|$。$k_b$ 为从 $k$ 作 $b$ 次自应用的移位。

**定理。** 每个 $\xi<\Theta$ 均有一个 $n<\omega$，使得任意整数 $r$、任意 $S\subseteq r$ 且 $|S|\ge n$、任意 $w\in D_{[r,\omega)}$ 的真见证，若

$$
                         w\cdot k_b=k_{b+d}
                 \qquad\text{对某些 }b,d<\omega,                  \tag{1}
$$

则

$$
                           (g_S\cdot w)(\xi)=\xi.                 \tag{2}
$$

特别是 [23](23-iterated-root-support.md) 中每个充分大的长度的**所有** $z_S$ 都固定 $\xi$。$n$ 不依赖 $S,r,w,b,d$，但可以依赖 $\xi$。

## 1. 对固定 $B$ 的序列版本

取无限 $B\subseteq\omega$。设 $r_n$ 趋于无穷，$S_n=B\cap r_n$，$w_n\in D_{[r_n,\omega)}$ 满足 (1)。再假定

$$
       a_n=w_n|Y\in I_{t_n}[X],\qquad
       t_n\ge r_n,\qquad B\cap[r_n,t_n)=\varnothing.              \tag{3}
$$

不要求 $r_n$ 本身遗漏，当 $t_n=r_n$ 时区间为空。令 $z_n=g_{S_n}\cdot w_n$，则每个 $\xi<\Theta$ 均被充分晚的 $z_n$ 固定。

事实上令 $F=J_0^B$。$z_n$ 的低码 $g_{S_n}(a_n)$ 属于所有 $v_i$，$i\in B$ 的值域。在 $S_n$ 中的指标用前缀，其余 $i\ge t_n$ 用 (3) 和 $x_j\in I_{t_n}[X]$ 对 $j<r_n$ 成立。故按 [主 33 §4](../main/33-prefix-reading.md) 的稀疏版本，该低码在 $I_0^B[X_B]$ 中，逐个被 $F$ 固定。按 47 §2，每个 $z_n$ 的有界限制满足相应交换式。

取 $\eta\in Y_B$。对充分大的 $n$，$\eta$ 属于全部 $v_i$，$i\ge r_n$ 的值域。写 $\eta=g_{S_n}(\beta)$，则 $\beta\in Y_{[r_n,\omega)}$，用 $i$ 较大时 $x_j\in\operatorname{ran}v_i$，$j\in S_n$，及值域内唯一逆像。暂去下标写 $S=S_n$、$\ell=|S|$、$w=w_n$、$b,d$ 为 (1) 中的数。由 (1)，$(w\circ k^{\circ b})\cdot k=k_{b+d}$。在 $D_{[r_n,\omega)}$ 中对这张复合用 36 §2 最后一段，得

$$
                     w(k^{\circ b}(\beta))=k^{\circ(b+d)}(\beta).
$$

施 $g_S$，用 $g_S\cdot k=k_\ell$，得

$$
                     z_n(k_\ell^{\circ b}(\eta))
                             =k_\ell^{\circ(b+d)}(\eta).
$$

当 $\ell$ 充分大时 $k_\ell(\eta)=\eta$，无论 $b,d$ 多大均得 $z_n(\eta)=\eta$。现在应用 47 式 (4) 即得所有序数的断言。所用图列在 $N$ 中可同时取得。即使原来只在外部选定 $w_n$，各低码组成的列也属于 $M$，因为 $Y$ 在 $M$ 中有 $\lambda$ 枚举，外部的任何 $\omega$ 列下标子集都在 $X$ 中有一个平坦码。再用 $N$ 中的真图唯一性即可。

## 2. 保留见证存在性的重编号

固定 $\xi$，取 $a$ 使 $J_i(\xi)=\xi$ 对所有 $i\ge a$ 成立。对于非空 $S$，为检验是否有反例可把 $r$ 换成 $r(S)=\max S+1$，因为缩小 $r$ 仅将允许的 $D_{[r,\omega)}$ 放大。称 $S$ 为坏的，若存在 $w\in D_{[r(S),\omega)}$ 满足 (1) 但 $(g_S\cdot w)(\xi)\ne\xi$。

若 $a\le i\le\max S$，则

$$
                   S\text{ 坏}\iff \sigma_i[S]\text{ 坏}.         \tag{4}
$$

这里 $\sigma_i$ 跳过 $i$。由 [主 26](../main/26-independent-roots.md) 的 $h_i:N\to D_{\omega\setminus\{i\}}$，参数 $\xi$ 不变，$g_S$ 变成 $g_{\sigma_i[S]}$，相对化的尾模型变成 $D_{[r(S)+1,\omega)}$。最后的模型在目标和 $N$ 中完全相同，因为 $i<r(S)$，两处均含 $X$ 和该尾列的全部高图。因而存在性在目标和 $N$ 中也完全相同。这里没有从 $w$ 在目标模型中直接推断 $w$ 是逐点像。

由 (4)，当 $\max S\ge a$ 时，坏性只依赖 $S\cap a$ 和 $|S|$。事实上，把 $a$ 起所属的下标从连续初段依次插空，直到达到指定的形状，每个新插入的空位在最终最大项之前，故正好使用了 (4)。

## 3. 递归构造间隔

若有任意大基数的坏有限集，取 $L\subseteq a$ 使得对无界多 $\ell$，所有 $S\cap a=L$、$|S|=\ell$ 的有限集都坏。递归构造严格增长的坏集 $S_n$。选定 $S_n$ 后令 $r_n=\max S_n+1$，取一张反例 $w_n$。由首次极限的阶段并，存在 $t_n\ge r_n$ 使 $w_n|Y\in I_{t_n}[X]$。下次选更大的坏长度，把新项全部加在 $t_n$ 或以上。由上节该新集仍坏。此递归可在外部 ZFC 中进行。

令 $B=\bigcup_n S_n$，则 $S_n=B\cap r_n$，且 (3) 对全部 $n$ 成立。第 1 节给出 $z_n(\xi)=\xi$ 最终成立，矛盾。定理得证。
