# 20　不先假设有向图下界也能得到分解模型

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇从一个只涉及有限层集合和一张外来图的判准，推出[第 19 篇](19-factorisation.zh-CN.md)的完整分解原则在低处成立。第二种图仍可任意大。这里不需要所有参数同时用同一张表。

## 20.1　有界条件

在封闭高度 $h$ 上，记 $N(h,U)$ 表示 $U$ 为非主正规测度，且满足[第 14 篇](14-just-a-chain.zh-CN.md)的第一条。它就是[第 33 篇](../main/33-readout.zh-CN.md)的不预选行的版本。若只给 $B\in U$ 编号的链，按递增顺序重新编号为长度 $h$。重新编号表的不动点集包含 $B$ 与其闭包点集的交，所以仍在 $U$ 中。反向只需保留原行的端点。初等版本与公式真值配色版本等价。

用 $P^-(h)$ 表示每个 $Z\subseteq\mathcal P(h)$ 都可写成 $\Sigma_D z$，其中 $N(h,D)$。用 $F^-(h,U)$ 表示 $N(h,U)$ 且

$$
\Gamma_U=\bigcup\{\Gamma_D:N(h,D),\ D\in\Gamma_U\}.
$$

它们和第 19 篇的区别只是去掉了任意有向图条件，因而在 $V_{h+\omega}$ 中绝对。这里固定 $U$ 只用作外层判准，并不要求它汇总出每个 $Z$。

## 20.2　图规则在较低处自动出现

若 $N(h,U)$，则对 $U$ 几乎所有 $d$，在 $V_h$ 中有

$$
\forall\tau\ \exists j:V_{\bar\theta}\longrightarrow V_\eta
\quad\left(
\operatorname{crit}(j)=d,\quad
\bar\theta>\max\{d,\tau\}+\omega,\quad j(d)>\bar\theta
\right),
$$

其中 $\tau$ 为序数，图要求初等。证明只需取一条检查图链。设首标号为 $b$，端点集为 $B\in U$。对任意 $\tau<h$ 选取 $\bar\theta<h$ 足够高，再取 $i\in B$ 高于 $\bar\theta$，用 $k_i|V_{\bar\theta}$，目标为 $V_{k_i(\bar\theta)}$。这些图均在 $V_h$ 中，故所需判断对 $b$ 成立。沿每个 $k_i$ 搬运，就对全部 $i\in B$ 成立。

在有上述任意高的图的宇宙中，对 $d$ 上**每个** $d$ 完备测度 $D$ 都有第 14 篇第二条。任给[第 12 篇第 2 节](12-serial-graphs.zh-CN.md)的 $\tau$，取相应的 $j$。按[第 11 篇](11-one-seed.zh-CN.md)的分块证明，$Y_D=\bigcap_{S\in D}j(S)$ 属于 $j(D)$。每对 $(A,a)$ 赋秩 $j(a)(Y_D)$，任意合法一步都会严格降低它。这里不要求 $D$ 由 $j$ 导出。

因此，在 $U$ 几乎所有 $d$ 处，$V_h$ 内的 $N(d,D)$ 对所有 $D$ 自动升级成第 19 篇的合格测度。特别地，当地的 $F^-$ 与完整 $F$ 等价。

## 20.3　一个准确的平均判准

只假设 $N(h,U)$，则

$$
\boxed{
F^-(h,U)\quad\Longleftrightarrow\quad
\{d<h:V_h\models P^-(d)\}\in U.
}
$$

从左到右按第 19 篇的证明，去掉第二条图规则即可。特别地，谓词的公式真值只要第一条就能传递。

反向任取 $Z=\Sigma_U z$。对所给大集中的每个 $d$，有地方见证 $D_d$ 和 $w_d$，满足 $N(d,D_d)$ 及 $z_d=\Sigma_{D_d}w_d$。把全部可行见证对作检查图谓词，在链首标号只选一次，再沿该链搬运。这样在一个 $U$ 大集上同时取得一整列见证对。其余位置分别填空集和全空表。

令 $D=\Sigma_U\langle D_d:d<h\rangle$。因局部普通一阶真值能在 $U$ 上传递，$N(h,D)$ 成立。各 $w_d$ 可用 $V_d$ 子集编码。用[第 13 篇的拼接](13-automatic-reflection.zh-CN.md)或直接在链上取并，得到全局表 $w$，其截段在 $U$ 大集上正是 $w_d$。沿 $U$ 传递 $z_d=\Sigma_{D_d}w_d$，得到 $Z=\Sigma_D w$，所求分解成立。

## 20.4　只要一张真实外来图

假设 $P^-(h)$，又有

$$
e:V_\theta\longrightarrow V_\eta,\qquad
\operatorname{crit}(e)=h,\quad\theta>h+\omega,
\qquad N(h,U_e)
$$

且 $U_e=\{A\subseteq h:h\in e(A)\}$。则

$$
\boxed{V_h\models\mathrm{ZF}+\exists d\ F(d).}
$$

事实上，$P^-(h)$ 在目标秩段仍为真。按 $U_e$ 定义，$V_h$ 的 $P^-(d)$ 成立处属于 $U_e$。于是第 3 节给出 $F^-(h,U_e)$。这个新结论同样在目标中绝对，故再次沿 $e$ 得

$$
\{d<h:V_h\models\exists D\ F^-(d,D)\}\in U_e .
$$

结合第 2 节，所需的完整 $F(d)$ 在 $V_h$ 内几乎处处成立。

一项直接充分条件是在 $h$ 上对每个 $Z\subseteq\mathcal P(h)$ 都能找到这样的外来图，并额外有一个 $f:h\to V_h$ 满足 $e(f)(h)=Z$。图和 $f$ 可随 $Z$ 改变。此时以 $f(d)\cap\mathcal P(d)$ 为地方表，经 $e$ 在 $h$ 取值即可给出 $P^-(h)$。但 $P^-(h)$ 和一张满足 $N(h,U_e)$ 的外来图是两个要求。不能从单次 $N(h,U_e)$ 就认为能读出任意 $Z$。
