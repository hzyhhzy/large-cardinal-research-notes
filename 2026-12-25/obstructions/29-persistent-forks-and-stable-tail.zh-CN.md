# 29　任意高的同点跳跃和局部表的末平台

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本文假设 ZF 及 rank Berkeley。令 $\delta$ 为最小的 rank Berkeley。以下给出一个独立的必要条件。结尾的反射问题尚未解决，本篇没有证明 rank Berkeley 不存在。

## 一　固定落点反复出现

固定一个序数可定义的无界序数类 $\mathcal A$，以及一个序数可定义的类函数 $F$。对 $h\in\mathcal A$，记 $B_h$ 为所有满足下述性质的 $k\in\mathcal A$。任意高处都有秩段自图 $p:V_\nu\to V_\nu$，使

$$
p(\delta)=\delta,\quad \operatorname{crit}(p)<\delta,\quad
p(h)=k,\quad p(F(h))=F(k).
$$

这里任意高是说对每个 $\theta$ 都有某个 $\nu>\theta$。

**引理。** 存在 $h\in\mathcal A$ 使 $B_h$ 在全部序数中无界。

**证明。** 反设各 $B_h$ 有界。取长度 $\delta$ 的严格递增序列 $H$，各项在 $\mathcal A$ 中，每次取符合要求的最小序数，并保证

$$
H_{i+1}>\sup B_{H_i}.
$$

极限处只需高于所有早先项，不要求连续。于是 $H,F\circ H$ 都序数可定义。对 $i<j<\delta$，从 $H_i$ 跳到 $H_j$ 的上述自图高度均有界。对每一对取最小排除界，再取共同上界，使用替代公理。由 rank Berkeley 在更高处取固定 $\delta,H,F\circ H$ 的自图 $q$，写 $c=\operatorname{crit}(q)<\delta$。此处只需把各参数的定义反射到某个秩段，再点名该秩段高度和有限个序数参数，见[第 27 篇](27-rank-berkeley-finite-obstructions.zh-CN.md)。于是从 $H_c$ 跳到 $H_{q(c)}$，与共同上界矛盾。$\square$

这里的短证明由主线给出。原始思路还可用一个大正则构造共尾性大于 $\delta$ 的闭点，但没有必要。

对上述 $h$，可在无界多个 $k$ 处同时规定 $p\restriction\delta$ 取同一个值。先对固定 $k$ 用替代公理排除每个限制类型都只在有界多高度出现，再对所有 $k$ 用同样论证。也可规定 $p$ 固定任意额外的有限个序数，证明不变。

## 二　集合高度上的最小临界点表

称 $a$ 封闭，若为无限极限序数且没有任何 $V_\gamma$ 的子集在 $\gamma<a$ 时映满 $a$。后文只用大于 $\delta$ 的封闭高度。封闭性和局部比较秩的事实引用[单点稿](../proof-drafts/SingleDraft.md)。

对于每个高度 $\Lambda$，定义

$$
m^\Lambda(h)=\langle m_i^\Lambda(h):i\le\delta\rangle ,
\qquad \delta<h<\Lambda .
$$

非法或高度不足时各值填 $\delta$。先对 $\Lambda$ 递归，再对单个 $h$ 用 $i$ 递归。因此所有必要的下层表都是集合。

在第 $i$ 步，取符合下列条件的 $k,L,d,e,t$。

* $h<k<L<\Lambda$ 均封闭，$L+\omega+\omega<\Lambda$。
* $d:V_{h+\omega}\to V_{k+\omega}$ 和 $e:V_{h+\omega}\to V_{L+\omega}$ 都是初等嵌入，固定 $\delta$，在 $\delta$ 以下的全部序数上相同，且 $d(h)=k,e(h)=L$。
* $t:V_h\to V_h$ 是初等自图，固定 $\delta$，临界点小于 $\delta$，并满足 $e(t)(k)=k$。
* 要求前缀转移和临界列共尾

$$
d(m^\Lambda(h)\restriction i)=m^L(k)\restriction d(i).
\tag{1}
$$

$$
\sup_{n<\omega}t^n(\operatorname{crit}(t))=\delta.
\tag{2}
$$

令 $m_i^\Lambda(h)$ 为这些 $t$ 的最小临界点，无候选时填 $\delta$。(2) 自动传给 $r=e(t)$。

全宇宙的表 $m(h)$ 也用相同的 $i$ 递归定义，只将上方的 $\Lambda$ 限制去掉。右侧只使用已经定义的集合表 $m^L$。这是 ZF 中一个固定公式，不使用类递归公理。对每一张表，随着 $i$ 增加，候选条件变严，故各值单调非降。

如果 $L$ 封闭，那么 $V_L$ 内所算的全局表就是这里的 $m^L$。较低高度的全部递归图及相应嵌入和真值表都在 $V_L$ 中，在 $L$ 外部对较低高度归纳即可。把公式复杂度的上界取为一个足够大的固定自然数 $N$。若 $L$ 还对 $\Sigma_N$ 公式正确，则

$$
m^L(k)=m(k)\qquad(\delta<k<L).
$$

## 三　最终全局表必有终点见证

在所有大到足够应用[第 27 篇](27-rank-berkeley-finite-obstructions.zh-CN.md)末段的封闭且 $\Sigma_N$ 正确的 $h$ 中，只有有界多处会有 $m_\delta(h)=\delta$。

否则将这些坏高度作为 $\mathcal A$，取 $F(h)=m(h)$，用第一节得到 $h<k<L$ 全在其中及两张有共同低限制的高图。限制到 $V_{h+\omega}$，得到所需的 $d,e$。因为 $d(m(h))=m(k)=m^L(k)$，(1) 对 $i=\delta$ 成立。取

$$
U=\{X\subseteq h:k\in e(X)\}.
$$

用第 27 篇的有限参数步骤，取固定 $\delta,h,\rho_h(U)$ 的高图，令 $t$ 为它在 $V_h$ 上的限制。于是 $e(t)(k)=k$。此图临界列上确界是 $\delta$，因为 $h$ 超过各 $\lambda<\delta$ 不满足 rank Berkeley 的最早反例的统一检验高度。因而 $m_\delta(h)<\delta$，矛盾。

## 四　重复值必跳到一张非正常的局部表

任取 $m_\delta(h)<\delta$ 的 $h$。单调的 $\langle m_i(h):i<\delta\rangle$ 在 $\delta$ 前最终恒定。确实它有界于 $m_\delta(h)<\delta$，若没有末平台，取每个不同值第一次出现的位置，就产生一条长度小于 $\delta$ 的序数可定义共尾列。这不可能。取临界点超过该长度、固定 $\delta$ 和列定义所用序数参数的足够高自图，这张图将逐点固定共尾列，与临界列共尾于 $\delta$ 矛盾。这只使用 $\delta$ 在 HOD 意义下正则，不要求其在宇宙中正则。

若 $j<i<\delta$ 且 $m_j(h)=m_i(h)=c$，取实现 $m_i(h)$ 的见证。令 $r=e(t)$。在 $V_L$ 里，$m^L(k)$ 由 $\delta,k$ 定义，故 $r$ 保持整个局部表。由 (1)，

$$
m^L_{d(j)}(k)=d(c)=e(c)=\operatorname{crit}(r).
$$

所以

$$
m^L_{r^n(d(j))}(k)=r^n(\operatorname{crit}(r))
\quad(n<\omega).
$$

各下标仍小于 $\delta$，右侧在 $\delta$ 中共尾。得到

$$
\boxed{\quad
\forall a<\delta\quad m^L_a(k)<\delta,\qquad
\sup_{a<\delta}m^L_a(k)=m^L_\delta(k)=\delta.
\quad}
$$

第一部分用到下标本身共尾。若 $j<c$，则 $r$ 固定 $d(j)$，已矛盾。于是 $j\ge c$，故 $r^n(d(j))$ 在 $\delta$ 共尾。

还得 $t(j)\ge i$。否则 $j\le t(j)<i$，由单调性及 (1)，

$$
r(d(c))=m^L_{d(t(j))}(k)=d(c),
$$

也矛盾。

## 五　缺口

全局中所有充分高且正确的 $k$ 都有界，不能代替第四节中任意候选的 $V_L$ 局部表有界。若给候选强加 $m_\delta^L(k)<\delta$，第三节的反设将使选作靶的 $k$ 也坏，H 论证的启动资格就消失。

若改成要求 $V_k\prec_{\Sigma_N}V_L$，虽然可以从 $V_L$ 里坏点 $k$ 反射出任意高的普通坏点，若要反射出任意高的同一 $\Sigma_N$ 正确层次的坏点，直接的公式还要多一层。两种混用都会错。
