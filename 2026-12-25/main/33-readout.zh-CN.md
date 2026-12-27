# 33　只统一一个测度就能读出任意参数

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

[上一稿](32-range.zh-CN.md)的 $Y$ 并没有越过统一回应。连加上任意参数读出的版本，也能由较早的原则在低处给出。

设 $N(h,U)$ 表示 $h$ 是封闭高度，$U$ 是 $h$ 上的正规测度，每个 $P\subseteq V_h$ 都有一行保持它的吸收嵌入，其端点集属于 $U$。不预设同时选出所有行的函数。[第 3 篇](03-one-lift.zh-CN.md)和[局部捕获反射](../obstructions/06-absorption-no.zh-CN.md)只需这个较弱假设。每次把已有数据编成一个谓词，取一行，然后才再取下一行，有限多次即可。

给 $Y(d)$ 增加以下要求，记 $Y_{\rm read}(d)$。每次指定 $\theta>d+\omega$ 时，还可指定 $x\in V_\theta$。所给的外图 $e$ 还须满足

$$
\exists f:d\longrightarrow V_d\quad e(f)(d)=x .
$$

$f,e$ 都允许依赖这次挑战。

**定理。** 若 $N(h,U)$，则

$$
\boxed{\{\alpha<h: V_h\models Y_{\rm read}(\alpha)\}\in U.}
$$

在同一大集上可保证 $V_h$ 认为 $\alpha$ 为 club Berkeley，原宇宙满足 $\mathrm{LCP}(\alpha)$ 和 $\neg\mathrm{UR}(\alpha)$。后一结论见[吸收行反证](../obstructions/06-absorption-no.zh-CN.md)。关于 $Y_{\rm read}$ 的任意高目标在这里**限于 $V_h$ 内部**。

## 端点集向下反射

若 $S\in U$，则 $U$ 几乎所有 $\lambda$ 都有 $S\cap\lambda$ 平稳。否则由[局部取值](03-one-lift.zh-CN.md)可在 $U$ 大集上选出避开 $S\cap\lambda$ 的闭无界集，甚至可用单个 $C\subseteq h$ 的截段作这些集。$C$ 的无界性和闭性都由任意高的截段得到。于是 $C$ 是与 $S$ 不交的闭无界集，矛盾。

## 把第一行当作需要保存的记录

取一行 $K=(k_i)_{i<h}$，公共临界点 $d$，端点集 $S\in U$。任给 $d+\omega<\theta<h$ 和 $x\in V_\theta$。再取一行 $L=(\ell_i)_{i<h}$ 保持第一行的图、$S$ 以及 $\theta$，端点集 $T\in U$。设公共临界点为 $\lambda$。由跳跃共尾有 $\lambda>\theta$，由 $T\cap S\ne\varnothing$ 并保持 $S$ 知 $\lambda\in S$。故

$$
a=k_\lambda:V_h\to V_h,\qquad a(d)=\lambda .
$$

在 $T$ 内选 $\tau>a(\theta)+\omega$，使 $T\cap\tau$ 平稳。设 $v=\ell_\tau$，于是 $v(\lambda)=\tau$。按前稿的截断方法，取

$$
e'=v\restriction V_{a(\theta)+\omega},\qquad
k'_i=\ell_i\restriction V_{v(a(\theta))}\quad(i<\tau).
$$

这些都是 $V_h$ 内的集合，满足 $D(\lambda,a(\theta))$，端点集为 $T\cap\tau$。

## 读出

在 $V_h$ 内定义 $f:\lambda\to V_\lambda$，$f(i)=k_i(x)$。这合法，因为每个 $i<\lambda$ 都有 $k_i(\lambda)=\lambda$ 且 $x\in V_\lambda$。$v$ 保持第一行的图并固定 $x$，所以

$$
e'(f)(\lambda)=v(f)(\lambda)=k_\lambda(x)=a(x).
$$

这里 $f$ 是从大结构中按第一行谓词和参数 $x,\lambda$ 定义的函数。它属于 $V_{a(\theta)+\omega}$。即使 $x$ 的秩高于 $d$，$v$ 仍然逐点固定它，因为第二行临界点可按要求超过 $\theta$。

现在 $V_h$ 见到关于 $\lambda,a(\theta),a(x)$ 的带读出结论。沿 $a$ 拉回这个一阶存在断言，便得到关于 $d,\theta,x$ 的带读出结论。可随目标重新选择第二行，故 $V_h\models Y_{\rm read}(d)$。把这个一阶事实沿第一行搬到各个 $k_i(d)$ 即得测度一结论。

## 备注

同一张 $e'$ 对所有 $x\in V_\theta$ 同时适用，因为 $\lambda>\theta$。但沿 $a$ 拉回的是对每个给定 $x$ 的断言。$a[V_\theta]$ 未必是 $V_{a(\theta)}$。因此没有给出单张外图从一个点读回任意大秩段全部元素的结论。
