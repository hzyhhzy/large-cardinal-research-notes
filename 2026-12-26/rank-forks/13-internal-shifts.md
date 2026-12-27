# 13　低尾模型内的移位与固定点塔

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [06](06-cofinal-indiscernibles.md) 到 [09](09-same-height.md)，特别是

$$
 S=\mathrm{HOD}_x,\quad T(\gamma)=V_\gamma^S,\quad
 P=J(T(\kappa))\subseteq T(\theta),\quad
 i=I\restriction T(\theta):T(\theta)\to P.
$$

以下全部图都可在 $S$ 中同时计算。无需加入 [12](12-high-tail.md) 的高尾参数 $y$，也无需给出低图的首项 $a_0$。

## 1　移位图

对 $n<\omega$ 令

$$
   l_n=J(q_n\restriction T(\kappa)),\qquad d_n=J(c_n).
$$

事前取一个固定的 $\zeta$，$\theta+\omega<\zeta<Z$，下文对图取像时只用它在 $V_\zeta$ 上的限制。于是

$$
 l_n:P\to P\text{ 初等},\qquad
 \operatorname{crit}(l_n)=d_n,\qquad
 \delta=d_0<d_1<\cdots,\qquad
 \sup_n d_n=I(\delta).
 \tag{1}
$$

事实上 $q_n$ 是 $T(\theta)$ 的初等自图。$T(\kappa)\prec T(\theta)$，且 $q_n[T(\kappa)]\subseteq T(\kappa)$。$n>0$ 时因为 $q_n$ 固定 $\kappa$。$n=0$ 时因为 $q_0[\kappa]\subseteq\kappa$，虽有 $q_0(\kappa)=\kappa_1$，其点像仍落在原来的秩段。因而 $q_n\restriction T(\kappa)$ 对该秩段自身初等，沿 $J$ 取像即得前两项。后两项来自 $J(c_0)=\delta$、$J(\delta)=I(\delta)$ 以及原来的可数共尾列 $\langle c_n\rangle$。

对每个 $m$ 有

$$
 l_n=J_m(q_{m+n}\restriction T(\kappa_m)).
 \tag{2}
$$

这是因为 $q_m$ 把 $u^{m+n}(Q\restriction V_\zeta)$ 送到 $u^{m+n+1}(Q\restriction V_\zeta)$，也把 $\kappa_m$ 送到 $\kappa_{m+1}$。因此给定 $\eta<\theta$，充分晚就有

$$
 l_n\restriction I(T(\eta))=J_m(q_{m+n}\restriction T(\eta)).
 \tag{3}
$$

这里要求 $\eta<\kappa_m$，以后各 $q_k$ 全固定 $\eta$。右端是移动的一条相容记录，不是以一张固定集合图求最终常值。

按 [08 §2](08-tail-model.md) 的计算，利用 $\eta$ 处的规范双射、其宽度 $\lambda<\theta$ 和 $\pi_\lambda$，从 $x$ 的任一条代表可在忽略有限个初项后恢复整个 $q_m\restriction T(\eta)$ 序列，允许重新编号。于是可在这个系统的传递塌缩上计算 (3)。具体地，以 $(m,z)$ 表示一个位置，送到 $(m,q_{m+n}(z))$ 所代表的位置，选 $m$ 足够晚即可。相容性由 (2) 的逐层等式给出。换一条代表或再去掉有限项都不改变结果。取所有 $\eta<\theta$ 的并得出

$$
          \langle l_n:n<\omega\rangle\in S .
$$

因为 $P$ 是 $S$ 的传递成员，图与序列的遗传性也成立。特别 $\langle d_n:n<\omega\rangle\in S$，所以 $I(\delta)$ 在 $S$ 中共尾性为 $\omega$。在 $P$ 中它却正则，这是因为 $\delta$ 在 $S$ 中正则。后一项可用 $q_m$ 最终固定 $T(\theta)$ 每个成员、临界点趋于 $\delta$ 直接证明。

## 2　固定点塔

令 $Y_n=\{z\in P:l_n(z)=z\}$。有

$$
  \boxed{ Y_0=i[T(\theta)],\qquad
          Y_n\subsetneq Y_{n+1},\qquad \bigcup_{n<\omega}Y_n=P. } \tag{4}
$$

任意 $z\in P$ 可写成 $J_m(v)$，$v\in T(\kappa_m)$。由 (2)，

$$
 z\in Y_n\quad\Longleftrightarrow\quad q_{m+n}(v)=v .
$$

若某个 $q_j$ 固定 $v$，则 $q_{j+1}$ 也固定 $v$，因为在 $V_\zeta$ 上 $q_{j+1}\circ q_j=q_j\circ q_j$。于是 $Y_n\subseteq Y_{n+1}$，并且 $z\in Y_0$ 时 $z=I(v)$。反之 $i(v)$ 可在所有充分晚的层用固定的 $v$ 表示，且 $v\in T(\kappa_m)$ 最终成立，故属于 $Y_0$。又每个 $v\in T(\theta)$ 最终被 $q_j$ 固定，故所有 $Y_n$ 的并为 $P$。严格性由 $d_n\in Y_{n+1}\setminus Y_n$ 得出。

这些固定点集都是 $P$ 的初等子结构。$Y_0$ 的情形由 $i$ 给出。对其余各 $n$，预先点名按定义代码良序各低尾模型秩段的统一 OD 表。$q_n$ 固定 $x,\kappa$，故在 $T(\kappa)$ 上保留这张良序。沿 $J$ 得 $P$ 的一张外部良序，$l_n$ 对扩充了该良序的结构仍初等。因此对来自 $Y_n$ 的有限参数，若存在见证，最小见证也在 $Y_n$ 中。这里未把整张良序当作 $P$ 的元素。

另有

$$
  l_r\circ l_s=l_{s+1}\circ l_r\quad(r\le s),\qquad
  l_r[P]\cap Y_{s+1}=l_r[Y_s]\quad(r\le s).
$$

第一式在原层的有界图上成立，沿 $J$ 得到。第二式由第一式和单射性得到。尤其 $l_n[P]\cap Y_{n+1}=Y_n$。

## 3　反射的界

令 $H=\mathrm{HOD}$，$P_H=J(V_\kappa^H)$。和 $P$ 相同的计算给出 $P_H\in S$。也可由 $I$ 在 $T(\theta)$ 上的图直接取

$$
      P_H=\bigcup_{\eta<\theta} I(V_\eta^H).
$$

$P_H$ 认为 $I(\delta)$ 正则，而 $\theta$ 是它的高度。考虑

$$
     A'=\{\alpha<\theta:\operatorname{cf}^{P_H}(\alpha)=I(\delta)\}.
$$

这个集合在 $S$ 中非平稳。事实上 $l_0$ 在 $P_H$ 上是初等自图，固定 $I(\delta)$，其临界点序列为 $\langle d_n:n<\omega\rangle$。$l_0$ 保留 $P_H$ 上的规范共尾序列表，这是因为该表的每个有界部分来自较高结构的规范 HOD 表，预先要求固定整张表，并限制到 $\kappa$ 以下再沿 $J$ 搬运。对 $n>0$ 则可直接用 $q_n(\kappa)=\kappa$。

为避免首项的域高问题，取 $n=1$。在 $S$ 中形成 $l_1$ 在 $\theta$ 上的极限封闭点 club $C$。若 $\alpha\in A'\cap C$，则 $l_1(\alpha)$ 可能高于 $\alpha$，因为 $P_H$ 本身未必有 $\alpha$ 的可数共尾列。须在更大的传递模型中检查连续性。$q_1\restriction V_\kappa$ 是 $V_\kappa$ 的自图，沿 $J$ 得 $M$ 中 $V_\theta^M$ 的自图，且在序数上的作用就是 $l_1$。$M$ 包含 $\langle d_n:n<\omega\rangle$ 以及 $P_H$，对任何 $\alpha\in A'$，由 $P_H$ 中的共尾列在 $M$ 中可构造可数共尾列。因此 $l_1(\alpha)=\alpha$。

令 $f_\alpha$ 为 $P_H$ 的规范共尾列。现在 $l_1$ 固定它，且

$$
       l_1(f_\alpha(d_k))=f_\alpha(d_{k+1})\quad(k\ge1).
$$

因此 $(f_\alpha(d_1),\alpha)$ 中没有 $C$ 的点，故 $\alpha\notin\operatorname{acc} C$。这在 $S$ 中给出不平稳性。

这与[第 20 篇](../main/20-single-nonreflection.md)不冲突。该篇的集合按 $H$ 计算共尾性 $\delta$，本节的集合按 $P_H$ 计算共尾性 $I(\delta)$。此外 $l_n\circ i=i$，故把这些图接在 $i$ 后方并不会给出第二张不同的同域同靶嵌入。
