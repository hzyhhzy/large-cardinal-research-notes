# 19　把一次判断拆成两次更局部的判断

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇提出一种不需要逐层写反射公式的加强。给定一项全局判断，把它写成沿某个测度汇总的地方判断。新的要求是，**凡是某个测度能汇总出来的判断，都能改由一个该测度本身能汇总出来的较低测度完成。**

## 19.1　定义

称 $L$ 上的非主正规测度 $U$ 合格，若以 $U$ 本身为族，满足[第 14 篇](14-just-a-chain.zh-CN.md)的两条图规则。这里正规测度包含 $L$ 完备性。每次配色只需找到一条链，端点集属于 $U$。如需端点都在某个 $A\in U$ 中，把链截到交集即可。

对一列 $z_d\subseteq\mathcal P(d)$ 定义

$$
\Sigma_U z=\{S\subseteq L:\{d<L:S\cap d\in z_d\}\in U\},
\qquad
\Gamma_U=\{\Sigma_Uz:z\text{ 如上}\}.
$$

$\Gamma_U$ 的成员都是 $L$ 的子集组成的族。因此一个测度 $D$ 也可以属于 $\Gamma_U$。下文说 $D$ 低于 $U$ 就指 $D\in\Gamma_U$。

**分解原则 $F(L)$。** 有一个合格的 $U$，满足

$$
\boxed{\quad
\Gamma_U=\bigcup\{\Gamma_D:D\text{ 合格且 }D\in\Gamma_U\}.
\quad}
$$

这里只要求每项判断各有一次分解，不要求同时选好分解。新定义没有用到第 16 篇的猜测原则。

## 19.2　每次分解都是真下降

若 $D=\Sigma_U c$ 而 $Z=\Sigma_Dz$，令

$$
b_d=\{T\subseteq d:\{\xi<d:T\cap\xi\in z_\xi\}\in c_d\}.
$$

直接代入得 $Z=\Sigma_U b$。所以右边包含于左边是自动的，真正要求是反向。

对任意表 $z$，按递归定义 $S$ 满足

$$
d\in S\quad\Longleftrightarrow\quad S\cap d\notin z_d .
$$

那么 $S\in U$ 与 $S\in\Sigma_U z$ 的判断相反。故 $U\notin\Gamma_U$。特别地，若 $D\in\Gamma_U$，则 $D$ 本身见证 $\Gamma_D\subsetneq\Gamma_U$。这里无需假定有序数秩。若讨论已给出的下降列，还可用[第 17 篇](17-no-loop.zh-CN.md)的最小首标号严格下降。

分解原则蕴涵 $U$ 以下的合格测度没有最高点。给任何这样一个 $D$，将 $D$ 本身作为 $\Gamma_U$ 中的输入，会得到另一个合格的 $D'$，满足 $D\in\Gamma_{D'}$、$D'\in\Gamma_U$。甚至任意有限多个这样的测度都有共同的严格上界，仍低于 $U$。只需先把各项判断用不同的有限标签并成一个再分解。标签合并与封闭高度的截断相容，合格测度集中在封闭高度上。没有在这里从逐步可行性推出实际的无穷列。

## 19.3　主要定理

记 $P_{\rm m}(L)$ 表示每个 $Z\subseteq\mathcal P(L)$ 都属于某个合格测度的 $\Gamma$。它是[第 16 篇](16-double-graph.zh-CN.md)原则中规定回答族必须是测度的版本。

$$
\boxed{
F(L)\quad\Longrightarrow\quad
\{d<L:V_L\models P_{\rm m}(d)\}\in U .
}
$$

首先记录两个传递事实。若 $Z=\Sigma_U z$，则 $(V_{L+1},\in,Z)$ 的普通一阶真值与 $(V_{d+1},\in,z_d)$ 的真值在 $U$ 大集上一致，对参数作截断。可同时处理有限多个这样的谓词。这恰是[第 16 篇第 2 节](16-double-graph.zh-CN.md)。若 $D=\Sigma_U c$ 还是一个合格测度，则 $c_d$ 在 $U$ 大集上为 $V_L$ 中合格测度。测度的完备性与正规性只要求检查可在 $V_{d+1}$ 编码的集合序列，第一条图规则同理。第二条图规则使用第 16 篇第 3 至 4 节的两次共同下界，第一套标记取自 $D$，第二套标记取自 $U$。该证明只要求 $D$ 本身有当前的预测，并不使用对其他族的预测。

反设坏位置集属于 $U$。对每个坏位置 $d$ 都有一项不能按要求得到的反例 $Z_d\subseteq\mathcal P(d)$。所有反例都是 $V_L$ 中的元素，故可把“在 $d$ 为反例”作检查图谓词，在链首点只选一次并随链搬运，在 $U$ 大集上得到一张反例表 $z$。其余位置填空。置 $Z=\Sigma_U z$。

按分解原则，有合格的 $D$ 和表 $c,w$ 满足

$$
D=\Sigma_Uc,\qquad Z=\Sigma_Dw .
$$

在 $V_{L+1}$ 中用两个谓词 $D,Z$ 及低处编码参数 $w$ 可以直接表达

$$
\forall S\subseteq L\quad
S\in Z\quad\Longleftrightarrow\quad
\{\xi<L:S\cap\xi\in w_\xi\}\in D .
$$

表编码用标签 $(\xi,w_\xi)$，因 $w_\xi$ 的秩只比 $\xi$ 高有限层，封闭高度 $d$ 处的截段恰好编码 $w|d$。

由真值传递，在 $U$ 大集上 $z_d=\Sigma_{c_d}(w|d)$，并且 $c_d$ 在 $V_L$ 中合格。这与局部反例矛盾。定理得证。

## 19.4　数量词的两个陷阱

若把左边换成**全部** $Z\subseteq\mathcal P(L)$，却坚持所有可用的 $D$ 都低于同一个 $U$，立即矛盾，因为所有结果仍在 $\Gamma_U$，偏偏 $U$ 不在其中。

若只假定 $P_{\rm m}(L)$，将某个 $Z\in\Gamma_U$ 交给 $P_{\rm m}$ 确能得到一个 $D$，却没有得到 $D\in\Gamma_U$。反过来，单个 $F(L)$ 给出的 $P_{\rm m}$ 在较低高度成立。不能将本文的模型箭头改写成同一高度上的等价。
