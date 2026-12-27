# 41　一张外图与目标内部的整塔

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

目标是从一个高处图的结构条件推出旧的任意参数回应，且不出现[被排除的统一选择函数](36-UR-no.zh-CN.md)。本篇各结论均为条件推导，未证明新原则一致。

## 一　一个目标

写 $\mathsf B(h,\theta)$ 表示如下单份记录。

1. $h$ 是封闭高度，$\theta>h+\omega\cdot 3$。有初等嵌入

   $$
   e:V_{\theta+\omega}\longrightarrow V_\tau,\qquad
   \operatorname{crit}(e)=h,\quad H=e(h)>\theta+\omega.
   $$

2. 有一座[吸收塔](38-tower-point.zh-CN.md)，层号与列号均小于 $H$，第一行的临界点就是 $h$。每张图是 $V_{e(\theta)}$ 的初等自图，在带有前面整段塔的语言中初等。每层临界点 $d_\xi$ 介于 $\xi$ 与 $H$ 之间。**全部图逐点固定 $e[V_\theta]$。**
3. 记 $U=\{X\subseteq h:h\in e(X)\}$，$A$ 为塔的共同端点集，要求 $A\in e(U)$。

这里 $H$ 是封闭高度，目标秩段足够判断此事。所有图固定 $H$。全部塔资料可视为 $V_\tau$ 的元素。给出的共同测度位于外图的终点。这并没有要求在某个内部共同端点上由早层导出的测度支持整座塔，那种要求已由[第 39 篇](39-no-early-support.zh-CN.md)排除。

## 二　从一份记录到低处分开响应

写 $\mathsf T(h,U)$ 表示[第 38 篇](38-tower-point.zh-CN.md)的共同测度塔原则。则

$$
\mathsf B(h,\theta)\Longrightarrow
\mathsf T(h,U)\quad\text{且}\quad
V_h\models\mathrm{ZF}+\exists d,D\ \mathsf T(d,D).
$$

给定 $P\subseteq V_h$，将全部图限制到 $V_H$，都保持 $e(P)$。前层记录的限制由各图保持 $H$ 得到，层间临界点、端点和吸收等式不变。于是 $V_\tau$ 看到对 $e(P)$ 的一座塔，其共同端点集在 $e(U)$ 中。沿 $e$ 拉回这个存在断言即得对 $P$ 的回应。$P$ 是任给的，因此 $\mathsf T(h,U)$。对不同 $P$ 是不同的存在断言，不能把外侧同一座塔当作原像内的选择函数。

现在 $V_H$ 已看到 $\mathsf T(h,U)$，因为其检验只超过 $h$ 有限多个秩。沿 $e$ 拉回关于 $V_H$ 的一阶断言即可得第二项。特别地，$V_h$ 内存在一个满类秩模型满足早先的[平稳回应塔](../early/stationary-response-tower.zh-CN.md)。

同一反射给出更高的回应。若 $h<\gamma$，$\gamma+\omega<\theta$，则对每个 $P\subseteq V_\gamma$ 都能在 $V_\gamma$ 上找一座层号与列号小于 $h$ 的塔，每张图都保持 $P,h$，共同端点集属于 $U$。其首临界点必小于 $h$，不再规定等于 $h$。把上面 $V_H$ 换成 $V_{e(\gamma)}$ 即可。

## 三　同一高度上，两个能回应的测度可相隔整条长链

事实上能给出更强的结论。在 $h$ 上有一列正规测度

$$
D_0\prec D_1\prec\cdots\prec D_\xi\prec\cdots\prec U
\quad(\xi<h),\qquad \mathsf T(h,D_0),\quad \mathsf T(h,U).
$$

这里 $D\prec W$ 的具体含义是 $D=\Sigma_W F$，而 $F$ 在 $W$ 几乎处处是当地正规测度。任意两项均有这种直接关系，每一项由同一份地方数据从所有后来项还原。严格不同由[第 40 篇](40-measure-chain.zh-CN.md)的对角线给出。下标 $0$ 及最上面的 $U$ 均能处理任意输入。这不声称每个中间项也能这样做。

先在 $H$ 上工作，写 $W=e(U)$。因 $\mathsf T(h,U)$ 已成立，沿 $e$ 得 $\mathsf T(H,W)$，只涉及有限层秩，在外面也成立。对塔在 $V_H$ 的截断应用第 40 篇，得到

$$
C_\xi=\Sigma_W F_\xi,\qquad C_\xi=\Sigma_{C_\eta}F_\xi\quad(\xi<\eta<H).
$$

对 $\alpha\in S_0$，第一行把 $\mathsf T(h,U)$ 搬成 $\mathsf T(\alpha,F_0(\alpha))$。这里用**未截断**的 $K^0_\alpha$，高度 $e(\theta)$ 足够，且 $F_0(\alpha)=K^0_\alpha(U)$。

现证 $\mathsf T(H,C_0)$。任给 $P\subseteq V_H$。对 $W$ 几乎所有 $\alpha$，有一座对 $P\cap V_\alpha$ 的塔，其共同端点属于 $F_0(\alpha)$。编码这些塔只用 $V_\alpha$ 的子集。由 $\mathsf T(H,W)$ 的单行后果 $N(H,W)$，用[第 3 篇的局部取值](03-one-lift.zh-CN.md)，可取得一个统一的 $B\subseteq V_H$，使其截段在 $W$ 几乎处处是所需塔。再用同篇真值转移知 $B$ 在 $H$ 上确为回应塔。其端点集 $A_B$ 的判断逐点与截段一致，因此

$$
\{\alpha<H:A_B\cap\alpha\in F_0(\alpha)\}\in W,
\qquad A_B\in C_0 .
$$

本次拼接只为一个已给出的 $P$ 服务。

全部长链和两个回应性质在 $V_\tau$ 中可见。将关于 $H,W$ 的存在判断沿 $e$ 拉回，结论成立。特别地，见证外图的测度绝不可能是所有能回应的测度中的最小者。在这种比较有秩的前提下，其秩与某个较低的同类测度的秩至少相隔 $h$。

## 四　任意高目标版

若每个 $\theta$ 都有记录，可取同一个 $U$ 用于全部目标。否则每个可出现的测度的适用目标都有上界，对这些最小上界取上确界即得矛盾。可无界高使用的记录一律能缩到较小目标，只须把各图限制到相应像秩段。因此存在固定 $U$，使第二节所述的高处塔对每个 $\gamma>h$ 都可用。

这里只从一张目标内的塔得到较低处不同参数的分别存在。没有让外图在 $H$ 的各个内部层当作该层的第 $H$ 张图，也没有沿某个 $K^\xi_\lambda$ 把它所不保持的塔尾当成不动参数。若要以最小性反证本候选，仍须把第三节较低的 $D_0$ 再实现成带完整目标塔的外图测度，单有 $\mathsf T(h,D_0)$ 不够。
