# 72　普通 Berkeley 已足以推出直积有界性

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

第 71 篇最后一节使用的 club Berkeley 可以换成普通 Berkeley。只需用一条临界列的三个有限迭代提供各张不同的图。

设 $\delta$ 是 Berkeley，令 $\Gamma=\delta+\omega\cdot 4$。取一张固定 $\delta$ 的高处自图 $v$，其临界点 $d$ 以上有一个被它固定的序数 $\lambda<\delta$。正则情形取临界列极限，奇异情形要求自图保持一条共尾列且 $d>\operatorname{cf}(\delta)$。见[小选择失败](../obstructions/21-ordinal-choice.zh-CN.md)。自图的高度取得足以容纳 $V_\Gamma$ 及以下所需的限制图。

再在更高的秩段选取一张固定 $\delta$ 的自图 $r$，使其临界点 $\kappa$ 在 $\lambda$ 之上、$\delta$ 之下，可任意高。它固定 $\Gamma$，且

$$
\kappa<h=r(\kappa)<L=r(h)<r(L)<\delta .
$$

令

$$
p=r(r\restriction V_\Gamma),\qquad
u=(r\restriction V_\Gamma)^{\circ 3}.
$$

第一张图是把图当作集合取像，第二张图是三次通常复合。两张都是 $V_\Gamma$ 的初等自图。前者的临界点是 $h$，且 $p(h)=L$。后者的临界点是 $\kappa$，且 $u(\kappa)=r(L)>L$。

对 $v$ 取应用尾项 $v^i(v\restriction V_\Gamma)$，只要 $i$ 充分大就固定 $h$，见[第 24 篇](../obstructions/24-first-gap.zh-CN.md)。每项的临界点小于 $\lambda$，故得到低图 $q$。至此高图 $p$、低图 $q$、辅助图 $u$ 全部齐备。辅助图不需要固定 $h$。

因此第 71 篇的分型法对每个 $\gamma<L$ 都适用。同一张 $u$ 给出了全部所需的完备滤子延伸与超滤良序。对 $\delta$ 下无界多个 $h$，相应的 $K_h$ 可数共尾且为正则基数极限。对任一严格递增的正则基数列 $(\lambda_n:n<\omega)$ 共尾于 $K_h$，每个可良序的 $A\subseteq\prod_n\lambda_n$ 均有严格最终上界，略去初始的有限项不成问题。

此结论用到的只有三次迭代与通常的 Berkeley 参数化。并未使用驻留在更高处的一批 Berkeley 基数。
