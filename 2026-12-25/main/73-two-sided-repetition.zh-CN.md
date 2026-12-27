# 73　外图给出的正规测度在上下两边都反复出现

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

这里把单个 Berkeley 的一个局部现象分离出来。它与经典的 weak repeat、up-repeat measure 有关。经典定义见 [Sean D. Cox，定义 11 和 12，第 6–7 页](https://skolemhull.wordpress.com/wp-content/uploads/2012/11/changsconjecture_paper.pdf#page=6)。本文全程在 ZF 中使用第 63 篇的局部超滤求和关系，局部的初等图有满的秩段作目标。无需假设按全宇宙超幂计算的 Mitchell 序与之相同。

## 一　局部关系

取第 25 篇的 $p$ 和 $q$，$h=\operatorname{crit}(p)$，$L=p(h)$。设 $K=K_h$，令

$$
U=\{A\subseteq h:h\in p(A)\},\qquad
B=\{p(f)(h):f:h\to V_h\},\qquad
\sigma=\rho(U).
$$

已知 $B\cap K=\sigma$，$V_{h+1}\subseteq B$，$U$ 是 $h$ 上正规非主测度，且 $h<\sigma<K$，$\sigma$ 正则。

如果 $D$ 是 $h$ 上任意 $h$ 完备超滤且 $\rho(D)<\sigma$，则 $D\in B$，因为秩层里只需一个 $h$ 的子集就能唯一指出 $D$。取 $w:h\to V_h$ 使 $p(w)(h)=D$，则

$$
D\lhd U,\qquad
A\in D\ \Longleftrightarrow\ \{\alpha<h:A\cap\alpha\in w(\alpha)\}\in U.
$$

若 $D$ 正规非主，可令 $w$ 在 $U$ 几乎处处的 $\alpha$ 都给出正规非主测度。这种测度的序数函数商在第 63 篇所需的意义下良序，要注意这里的高度参数。

具体地，取 $a>L+\omega$。由第 25 篇，存在 $\eta<L$ 使 $D=D_\eta$。于是 $h\to L$ 的函数在 $D$ 下的商经 $[g]\mapsto p(g)(\eta)$ 保序嵌入 $p(L)$。商关系良序这条断言在目标中成立，沿 $p$ 反射就知道 $w(\alpha)\in\mathcal W_\alpha^h$ 在 $U$ 下几乎处处成立。

综上，对一切 $D\in\mathscr U_h$ 有

$$
D\lhd U\quad\Longleftrightarrow\quad \rho(D)<\rho(U).
$$

以下也可把此等价式用于别的由同样配置导出的正规测度。每次只要求在对应像高度之上有足够的源高度。

## 二　反复出现的准确含义

设 $E\in B$ 是一族 $h$ 上正规非主测度，满足 $U\in E$。对每个 $A\in U$，令

$$
Z_A=\{\rho(D):D\in E,\ A\in D\}.
$$

则

$$
\sup(Z_A\cap\sigma)=\sigma,\qquad \sup Z_A=K .
$$

证明。$Z_A\in B$，而且 $\sigma\in Z_A$。如果 $\sup Z_A<K$，它属于 $B\cap K=\sigma$，不可能。对每个 $\xi<\sigma$，$Z_A$ 中严格大于 $\xi$ 的第一项存在，且由 $Z_A,\xi$ 唯一定义，所以该项属于 $B\cap K$。证毕。

在下方遇到的 $D$ 都满足 $D\lhd U$。如果 $E$ 中各项都是相应外图给出的测度，则上方遇到的 $D$ 也都满足 $U\lhd D$。

## 三　可以坚持同一项外部要求

设 $\delta$ 是普通 Berkeley。固定一个高于 $\delta+\omega\cdot 2$ 的极限高度 $\Gamma$，任给 $a\in V_\Gamma$。将所有固定 $a,\delta$ 的 $V_\Gamma$ 自图按临界点 $h<\delta$ 分类，定义

$$
E(h)=\{U^r_h:r\text{ 属于该类且临界点为 }h\},
\qquad U_h^r=\{A\subseteq h:h\in r(A)\}.
$$

在更高处取一张保持 $\Gamma,\delta,a,E$ 的自图 $p$，其临界点 $h<\delta$ 可随意靠近 $\delta$。如果假设 club Berkeley，还可以让 $h$ 落在任意给定的闭无界子集中。像第 72 篇那样，先有一张低处自图的临界列上确界小于 $\delta$，再把 $h$ 取在它上方，便有低图的某个应用尾项固定 $h$。这张尾项可作用在 $V_{\delta+\omega\cdot 2}$，所以足以支持同一 $h$ 的所有外图。

设 $U=U_h^p$，显然 $U\in E(h)$。又 $E\restriction h$ 以 $V_h$ 为值域，因为其中每个位置 $\alpha$ 只用到 $\alpha$ 的有限层幂集。故

$$
E(h)=p(E\restriction h)(h)\in B.
$$

因此第二节可取此处的 $E(h)$。所有找到的高低两侧见证都满足先前给定的外部要求。这特别说明，单个 Berkeley 已经给出下方无界多个 $h$，仅同一个高秩段上的自图导出的正规测度，其秩就在 $K_h$ 中共尾。

## 四　一个能算到精确高度的迭代

对 $E=E(h)$ 令 $E^0=E$，极限时交。保留 $D\in E^\alpha$ 到 $E^{\alpha+1}$ 的条件为，对每个 $A\in D$ 和 $\beta<\rho(D)$ 都存在 $W\in E^\alpha$ 满足

$$
A\in W,\qquad \beta\le\rho(W)<\rho(D).
$$

并且要求对每个 $A\in D$，含有它的 $E^\alpha$ 成员的秩在 $K$ 共尾。另要求 $\rho(D)>0$，避免零层空真。

则

$$
U\in E^\sigma\setminus E^{\sigma+1}.
$$

实际上 $E^\alpha$ 中的成员秩至少为 $\alpha$，对 $\alpha$ 归纳即可，后继时需要能找到至少一项比自己的秩低的成员。另一方面对 $\alpha<\sigma$，有 $E^\alpha\in B$，因为可用 $h,E,\alpha$ 在 $V_L$ 里面唯一算出。只要 $U\in E^\alpha$，再用第二节就有 $U\in E^{\alpha+1}$。极限时取交，得到所需等式。

同理，在每层 $\alpha<\sigma$ 可以同时匹配任意给定的 $h$ 长度的 $U$ 取值表，只要表是对 $h$ 的子集的成员资格测试。先对负回答取补，再把整张表取正规对角交。匹配这个交的正规非主测度必然逐项匹配。

该证明给出长迭代，不给出在所有阶段后仍保留一个固定点。保留到 $\sigma$ 与保留到 $\sigma+1$ 的差别恰是首个遗漏序数。
