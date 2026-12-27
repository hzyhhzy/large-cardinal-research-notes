# 37　同一奇异基数之后的第二点序列

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

延续[第 35 篇](35-stationary-cofinalities.zh-CN.md)与[第 36 篇](36-singular-ambient.zh-CN.md)，在 ZF 里假设有最小的 rank Berkeley $\delta$。取第 36 篇第二节的 AE 版本，固定任一正则 $\rho>\delta$。仍记 $b$ 为最小的 $i$ 使 $R_i^\rho$ 的成员有任意大的共尾性。写 $F_i=F_i^\rho$。

## 1　每一个充分高的 $F_b$ 点都落在特定区间

对充分高的 $\beta\in F_b$，记 $\ell$ 为 $\beta$ 以下正则基数的上确界，$\lambda$ 为 $\beta$ 以下 AE 的上确界。由第 36 篇第一节，真实预测图 $q$ 固定 $\ell$，$\operatorname{cf}\ell=\omega$，且 $\ell<\beta$。由第二节，$q$ 固定 $\lambda$。每一 AE 都是正则基数的极限，故 $\lambda\le\ell$。若严格小于，则这之间有正则基数，最小的一个被 $q$ 固定，与第 36 篇第一节冲突。于是两者相等。$\lambda$ 是 AE，因为 AE 在极限处封闭。

由 [Goldberg，Corollaries 2.18 与 2.19](https://arxiv.org/pdf/2106.05916#page=10)，$\operatorname{cf}(\lambda^+)\ge\lambda$，而 $\lambda$ 奇异，故 $\lambda^+$ 正则。于是

$$
\lambda<\beta<\lambda^+,\qquad \operatorname{cf}\lambda=\omega.
$$

因此只须从 $\beta$ 向下找最大的初始序数便能辨认 $\lambda$。

取 $\theta\in R_b^\rho$ 有充分大的共尾性。若 $\theta$ 是 AE 的极限，则诸 AE 极限点在 $\theta$ 中包含闭无界集。这与上面的严格不等式冲突。因而 $\theta$ 以下所有充分高的 $F_b$ 点对应同一个 $\lambda$。由第 36 篇第三节，$\operatorname{cf}\theta<\lambda$。在 $(\lambda,\theta)$ 内可以取得序型超过任意预定序数的 $F_b$ 集合，只需把 $\operatorname{cf}\theta$ 选得足够大。这项结论是对可变的 $\theta,\lambda$ 而言。

## 2　第二次预测

从此固定这样的 $\lambda,\theta$，令 $\langle\beta_i:i<\tau\rangle$ 为 $(\lambda,\theta)$ 内 $F_b$ 的递增枚举。取 $\lambda$ 足够大，使第一节的结论适用于其中所有点。

对每个 $\beta_i$，称 $d$ 合格，如果它是 $V_{\beta_i+\omega}$ 的初等自图，临界点为 $b$，固定 $\delta,\beta_i,f\restriction\beta_i$。由预测图限制到这个秩段可得合格图。固定 $\beta_i$ 也就固定 $\rho,\lambda$。令

$$
m(i)=\min\{d(b):d\text{ 在 }\beta_i\text{ 合格}\}.
$$

每个 $m(i)$ 都严格介于 $b,\delta$ 之间。所有这些值的计算在其定义高度以上再有 $\omega$ 层便绝对。尤其没有在 $V_{\beta_i+\omega}$ 内部使用它自己的初等自图总体。

给定 $j<i$，取在 $\beta_i$ 处的一张合格图 $e$，写 $a=e(b)$。由于

$$
f(e(\beta_j))=e(f(\beta_j))=a>b,
$$

有 $\beta_j<e(\beta_j)<\beta_i$。这些点的共尾性都为 $\rho$，故其间有充分的秩余量。另取 $\beta_j$ 处一张合格图 $t$，则

$$
r=e(t):V_{e(\beta_j)+\omega}\to V_{e(\beta_j)+\omega}
$$

的临界点是 $a$，它固定 $\delta,\lambda,b,\rho,e(\beta_j),f\restriction e(\beta_j)$。记

$$
k=\operatorname{otp}(F_b\cap(\lambda,e(\beta_j))).
$$

即 $j<k\le i$，而且 $r$ 固定 $k$ 和 $m\restriction k$。每个参与计算的 $\beta_s<e(\beta_j)$ 都有 $\beta_s+\omega\cdot 2<e(\beta_j)$，前面使用的低图和满足关系均可见，故这里没有用到对顶层自图的误读。

由最小 rank Berkeley 的性质，第 27 篇第三节的临界列论证表明 $r$ 移动 $[a,\delta)$ 中的全部序数。因此

$$
k<a\ \text{或}\ k\ge\delta,\qquad
s<k,\ r(s)=s\ \Longrightarrow\ m(s)<a.\tag{1}
$$

尤其 $m(s)<a$ 对一切 $s<\min\{i,a\}$ 均成立，因可直接取 $j=s$。

## 3　第一段的严格序和第一次回落

若 $0<i<\delta$，则必有 $a\ge i$。否则取 $j=a$，就与 (1) 冲突。当 $i$ 是后继序数时，$a$ 是不可数正则基数，不会等于 $i$。取 $e$ 实现 $m(i)$，于是

$$
i\le m(i),\qquad j<i<\delta\Longrightarrow m(j)<m(i).\tag{2}
$$

应注意这里没有排除正规极限 $i=m(i)$。若 $i=\delta$，则 (1) 对每个 $j\in[a,\delta)$ 都给出 $k=\delta$。此时 $r$ 固定 $m\restriction\delta$，且 $m[a]\subseteq a$，这里 $m[a]$ 表示 $a$ 以下各项的像集。

## 4　相同第二点再次出现的必要条件

若 $j<i$ 且 $m(j)=m(i)=a$，取实现这两个值的 $t,e$。由 (1) 可知 $j\ge a$ 且 $k\ge\delta$。令

$$
A=\{m(s):s<k\}.
$$

则 $r(A)=A$ 且 $a\in A$。令 $U$ 为在临界点由 $r$ 导出的正规测度，$U=\{C\subseteq a:a\in r(C)\}$。有

$$
A\cap a\in U.
$$

特别地 $A\cap a$ 在 $a$ 中平稳，因为 $r$ 逐点固定 $a$ 以下的每个序数，任意闭无界 $C\subseteq a$ 的像都含 $a$。如果 $t$ 在 $\beta_j$ 处导出 $W$，则 $U=e(W)$。

注意 $k=\delta$ 时，(2) 本身不保证 $A\cap a$ 非平稳。严格递增函数可以有正则不动点，不能只靠取它的闭点宣称此处已经矛盾。若 $i$ 是首次重复的下标，则 $m\restriction i$ 是到 $\delta$ 的单射，故 $i<\delta^+$。而在上述 $k$ 的初段中，$j$ 是值 $a$ 的唯一位置。令 $p(w)$ 为值 $w\in A$ 的唯一位置，则 $r(p)=p$，$p(a)=j$。所以 $j$ 在由 $U$ 及因子映射给出的像中。对 $w\in A\cap a$，$p(w)$ 是 $r$ 的不动点。并且

$$
\{w\in A\cap a:p(w)<j\}\in U,
$$

因为 $r(j)>j$（$p$ 单射且 $a$ 被移动）。

若 $p$ 在 $A\cap a$ 上的适当大子集上严格递增，并不自动说明 $p(w)<w$。因此这里仍缺排除高位置标签在正规测度意义下重复的方法。
