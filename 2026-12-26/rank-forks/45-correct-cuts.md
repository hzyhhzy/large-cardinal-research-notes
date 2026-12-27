# 45　固定一个高度时可反复实现的临界点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇只用 ZF 和最小 rank Berkeley 基数 $\delta$。预先固定有限个序数标记 $p$，包括 $\delta$ 和 [35 §3](35-simultaneous-promotion.md) 的临界列反例表所需常元。取一个极限下界 $H$ 大到足以作这些计算。下文真图是高于 $H$ 的极限秩上的初等自图，固定全部标记且临界点低于 $\delta$。每张真图 $j$ 满足

$$
       \sup_{n<\omega} j^n(\operatorname{crit}j)=\delta,\qquad
       \operatorname{Fix}(j)\cap\delta=\operatorname{crit}j .
$$

本篇的 $K$ 是一个被图固定的序数，图的域高可以远高于它。

## 1　可在先前段上正确计算的表

对 $K>H$ 置

$$
 T_K=\{c<\delta:\text{任意高处都存在临界点为 }c
                            \text{ 且固定 }K\text{ 的真图}\}.
$$

由有限标记引理，$T_K$ 非空并且共尾于 $\delta$。否则超过任一界的临界点全都只有有界高度，可取各自最小界的上确界，违反 rank Berkeley 的有限标记形式。

以下采用一类闭无界的高度 $C$。若 $c\notin T_z$，令 $B(z,c)$ 是所有固定 $z$ 且临界点为 $c$ 的真图域高加一的上确界。若 $c\in T_z$，令 $N(z,c,\xi)$ 是严格高于 $\xi$ 的这类域高的最小值。$C$ 由充分高的极限 $K$ 组成，要求 $z\in(H,K)$、$c<\delta$ 以及 $\xi<K$ 时所有适用的 $B(z,c),N(z,c,\xi)$ 都小于 $K$。取下一个共同界再迭代可数次即得无界性，对极限点闭合直接由参数有界可见。

于是对每个 $K\in C$，

$$
 \boxed{V_K\text{ 正确计算 }(T_z:H<z<K)\text{ 以及 } C\cap K .}       \tag{1}
$$

事实上每个低于 $K$ 的极限域高及其图的初等性都可用集合满足关系查验。真反复的高度在 $K$ 以下共尾，不反复的全部见证和界都低于 $K$。故 $V_K$ 不仅算对 $T$，还算对每个适用的 $B,N$，这就逐个给出所有更早位置的闭合性。选固定下界时将其本身也列作标记并在更高的极限段使用。

特别地，一张真图若固定某个 $K\in C$，在 $V_K$ 上保持所有上述表。因此对它固定的 $z\in C\cap K$，必有

$$
                            \min T_z<\operatorname{crit}j .     \tag{2}
$$

因为该最小值也被它固定。这里用的是外界的 $T_z$，不只是在某个候选高度处的单次见证。

## 2　最小反复颜色的精确端点

记 $f(K)=\min T_K$，只看 $K\in C$。令 $c$ 是在无界多个 $K$ 上出现的最小 $f$ 值。对 $a<c$ 置

$$
       b_a=\sup\{K+1:K\in C,\ f(K)=a\},\qquad
       b=\sup_{a<c}b_a .
$$

这些都是集合序数。取任一充分高的 $K\in C$ 使 $f(K)=c$，再取任一固定 $K$、临界点为 $c$ 的真图 $j$。充分高只需使 $K>b$ 且在 $b$ 以上已有更早的 $C$ 成员。则

$$
 \begin{gathered}
      j(b_a)=b_a\quad(a<c),\qquad j[b]\subseteq b,\qquad
                      j(b)>b,\qquad b\in C,\quad\operatorname{cf}b=c,\\
      \forall\xi\in[b,K)\qquad
                  \sup_{n<\omega}j^n(\xi)=K,\qquad
                  \operatorname{cf}K=\omega .                     \tag{3}
 \end{gathered}
$$

由 (1) 和 $K>b$，每个 $b_a$ 可在 $V_K$ 内由固定的 $a$ 恢复，故都固定。由 (2)，不存在位于 $[b,K)$ 的固定 $C$ 成员。若 $C\cap K$ 有末项，末项在 $b$ 以上且被固定，矛盾。若无末项，则由 $C$ 的闭性，$C\cap K$ 在 $K$ 内无界。于是 $[b,K)$ 内没有任何固定序数，否则其后的第一个 $C$ 成员也被固定。

因此 $b$ 不是任何一个 $b_a$，这些界在 $b$ 内共尾，给出 $j[b]\subseteq b$，且更早的 $C$ 成员在 $b$ 共尾，故 $b\in C$。还得到 $\operatorname{cf}b\le c$。若严格小于 $c$，沿 $j$ 搬运一条最短共尾列再用 $j[b]\subseteq b$，会使 $j(b)=b$。最后，$[b,K)$ 中任一点的迭代若在 $K$ 中有界，其可数上确界就在同一段中固定，矛盾。这证明 (3)。

还有

$$
               f(b)\ge c,\qquad
               f(j^n(b))=j^n(f(b))\quad(n<\omega).
$$

更强地，$f$ 在 $C\cap K$ 上最终超过每个给定的 $\delta$ 以下的界。因为在 $V_K$ 中，$C$ 上从 $b$ 开始的每个值都至少为 $c$，遂在每个 $j^n(b)$ 以上都至少为 $j^n(c)$。后者共尾于 $\delta$。因此任意充分高的这种 $K$ 都不是任何固定有界颜色集合在此前诸点的聚点。

## 3　改用任意大共尾数

以 $K(t)$ 记 $C$ 的递增枚举。令 $d$ 是使得 $f(K(t))=d$ 时 $\operatorname{cf}t$ 可以任意大的最小颜色。由任意大正则基数的存在可以这样取。对极限 $t$，$\operatorname{cf}K(t)=\operatorname{cf}t$，故 (3) 保证 $d>c$。有一个固定的界 $\mu>\delta$，使

$$
              \operatorname{cf}t'>\mu
                 \quad\Longrightarrow\quad f(K(t'))\ge d.
$$

取 $K=K(t)$ 使 $f(K)=d$ 且 $\tau=\operatorname{cf}t$ 充分大，固定真图 $j$ 使其临界点为 $d$ 且固定 $K$。在 $V_K$ 中由 $C\cap K$ 的序型读到 $t$，前提是 $t<K$。若 $t=K$ 则 $t$ 已经固定。因此 $j$ 固定 $t,\tau$，并且

$$
          \text{不存在 }j\text{ 固定的正则基数 }\nu\in(\mu,\tau).   \tag{4}
$$

若有这样的 $\nu$，在 $t$ 内取一个共尾数为 $\nu$、对 $j$ 闭合的极限点 $t'$。可以取 $j$ 的闭点 club 中一条严格递增的 $\nu$ 长列的上确界。由 $j(\nu)=\nu$，$j[\nu]$ 在 $\nu$ 中共尾，沿 $j$ 搬运原共尾列就有 $j(t')=t'$。于是 $K(t')<K$ 固定，且 $\operatorname{cf}K(t')=\nu$，与 (2) 矛盾。

令 $\sigma=\sup\{\nu<\tau:\nu\text{ 为不可数正则基数}\}$，取 $\tau$ 足够大使得 $\sigma>\mu$。则 $\sigma$ 固定而非正则，特别小于 $\tau$。在 $[\mu,\sigma)$ 上没有不动点，否则其后第一个正则基数将违反 (4)。故

$$
                   \operatorname{cf}\sigma=\omega,\qquad
            \forall\xi\in[\mu,\sigma)\quad\sup_n j^n(\xi)=\sigma .
$$

这两种最小颜色目前都允许完整的可数逃逸区间，尚无矛盾。
