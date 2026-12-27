# 11　虚拟实现的共同反射，递增加入谓词的临界点代价

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇给出一种使真正的自图同时保持低标签名单的办法，并精确计算反复加入这些名单后何处失效。工作在 ZF，令 $\delta$ 为最小 rank Berkeley，固定 $b>\delta$ 极限，$B=V_b$，$X=V_{b+1}$。取一张高处反例表，列出每个小于 $\delta$ 的不可数基数不满足 rank Berkeley 的一组序数反例，固定此表为常元。还可另给有限个 OD 常元。所有结构都取在充分高处并要求固定这些资料及 $b,\delta$。

## 1　低标签的虚拟实现

取外界正则基数 $\Omega>\Theta(X)$，远高于预定常元及所有计算需要的起始界。这样的 $\Omega$ 任意高，见 [03](03-outer-reflection.md)。选一个固定的极限序数 $\tau<\Omega$ 使 $\tau$ 严格超过上述起始界。要求下面的图固定 $\tau$。对任一集合 $\mathcal F$ 的低秩谓词，各项都是 $X$ 的子集，令 $A_\Omega(\mathcal F)\subseteq X$ 包含下列标签 $z$。

对每个 $\beta<\Omega$，存在极限序数 $\max(\tau,\beta)<\sigma\le\nu<\Omega$ 和一张初等嵌入

$$
 p:V_\sigma\longrightarrow V_\nu
$$

固定全部公共常元及 $\mathcal F$ 的每个成员，临界点小于 $\delta$，并有 $p\restriction B=z$。不要求 $\sigma=\nu$，也不要求 $p(\mathcal F)=\mathcal F$。任意给定的 $\alpha$ 处用 $\alpha$ 代替 $\Omega$ 作相同定义，记 $A_\alpha(\mathcal F)$。

对每个固定的 $\mathcal F$ 都有外界 club 多的 $\alpha<\Omega$ 满足

$$
 A_\alpha(\mathcal F)=A_\Omega(\mathcal F).
 \tag{1}
$$

事实上对每个不合格标签取一个首个失败的 $\beta$，全部失败界的上确界严格小于 $\Omega$，因为没有 $X$ 上部分函数可共尾映入 $\Omega$。对每个 $\beta<\Omega$，对所有合格标签取首个成功的目标高度，仍以一个 $f(\beta)<\Omega$ 严格界住。取 $f$ 的极限封闭点且超过失败界即足。这里给出的是由原始数据统一确定的 club，故可同时对任意已给定的少于 $\Omega$ 长的谓词族序列取交。对 $\alpha<\Omega$，在 $V_\Omega$ 内可以准确计算 $A_\alpha(\mathcal F)$。

假设 $t:V_\Omega\to V_\Omega$ 初等，临界点小于 $\delta$，固定公共常元。若 $t(\mathcal F)=\mathcal F$，则

$$
 t(A_\Omega(\mathcal F))=A_\Omega(\mathcal F).
$$

取 (1) 中一个被 $t$ 固定的高点即可。这样的点无界，只需在该 club 中逐次超过前一个值及其 $t$ 像，取可数极限。若 $t$ 逐点固定 $\mathcal F$，则 $t\restriction B\in A_\Omega(\mathcal F)$，只需沿无界多被 $t$ 固定的极限高度限制。一般虚拟实现 $p$ 并没有这样的共同固定点保证。

## 2　迭代名单

在外界递归到 $\delta$，令

$$
 \mathcal F_i=\{A_j:j<i\},\qquad A_i=A_\Omega(\mathcal F_i).
$$

这些集合递减，极限步仍要检验全部先前条件的同时实现。不能用简单交集代替。对每张上一节的真实自图 $t$，有

$$
 t(\langle A_i:i\le\delta\rangle)
       =\langle A_i:i\le\delta\rangle,\qquad t(A_i)=A_{t(i)} .
 \tag{2}
$$

为此取一个被 $t$ 固定的 $\alpha<\Omega$，使 (1) 对所有 $\mathcal F_i$ 同时成立。于是以 $\alpha$ 代替 $\Omega$ 在 $V_\Omega$ 里做相同的递归，就得到外界原来那张表。按阶段归纳即知没有一项变化。由 $\alpha,\delta$ 及常元被固定，整表被固定。

若 $c=\operatorname{crit}(t)$，则 $t$ 逐个固定 $A_i$，$i<c$，从而

$$
 t\restriction B\in A_c.
 \tag{3}
$$

这里没有把 $A_c$ 本身算入要逐项固定的名单。

## 3　每一层均严格下降

对于 $i<\delta$，$A_i$ 非空。的确，有限序数标记可同时要求一张高图固定 $\Omega$、预定常元、$\tau$ 且临界点在 $(i,\delta)$，再限制到 $V_\Omega$ 并用 (3)。令

$$
 m_i=\min\{\operatorname{crit}(z):z\in A_i\}\qquad(i<\delta).
$$

这里 $z$ 编码的是在 $B$ 上的限制，临界点小于 $\delta$，由该限制已能判定。

每个合格的虚拟实现 $p$ 在其临界点和 $\delta$ 之间没有不动点。证明与 [06 §5](06-cofinal-indiscernibles.md) 相同，$\delta$ 被固定，故临界点可反复代入。若临界序列的上确界 $\gamma<\delta$，由可数连续性固定 $\gamma$，再固定反例表给出的反例，限制到其被固定的高度就矛盾。

若 $z\in A_j$，$i<j\le\delta$，任一相应实现都固定 $A_i$，因而固定由它确定的 $m_i$。于是 $\operatorname{crit}(z)>m_i$。由此得到

$$
 \forall i<j<\delta\quad m_i<m_j,\qquad
 \forall i<\delta\quad m_i\ge i,\qquad A_\delta=\varnothing .
$$

再由 (3) 得

$$
 m_c=c,\qquad t\restriction B\in A_c\setminus A_{c+1}.
$$

所以对真实自图，通过 (1) 让它看见并固定整列并不难。在恰好等于其临界点的下标处，单项已经被送往严格更小的名单。对 [10 §3](10-root-neighbourhood.md) 的用途而言，这种“固定整列”没有代替固定正在检验的那一项。上述证明也说明不能指望在达到 $\delta$ 前通过递增加入**整个旧名单**而得到一个非空不再变化的名单。
