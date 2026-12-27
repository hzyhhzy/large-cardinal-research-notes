# 34　内部有一批全初等切点，其每个可定义性质都向下反射

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [31](31-two-external-actions.md) 与 [32](32-uniform-coding.md)。在 $W'$ 中取任意一张表 $P$，它可以是 $K$ 与 $X$ 上的有限元关系，也可取一族以自然数编号的这类关系。令

$$
          \mathfrak A=(K,X,\in,\Pi,P).
$$

以 $K,X$ 为两个论域，序数上用序关系，$X$ 上用成员关系。将 $\Pi$ 写成三元关系 $\beta\in\pi_\alpha(x)$。对 $b<K$，$\mathfrak A_b$ 只将序数论域缩至 $b$，保留整个 $X$，各关系都取限制。所有表可编码成 $\mathcal C$ 中的一个类。结构及其满足关系是 $W'$ 中的集合。

在 $V_L$ 中取 [31](31-two-external-actions.md) 的两张图，固定这些类。记

$$
             k=u(k)<v(k)=\ell<K,\qquad
              D_*=\{A\in\mathcal P(k)^{W'}: k\in v(A)\}.
$$

这里 $k$ 可任意大，并可另要求 $k>d$。由 [33](33-omitted-images.md)，$D_*\in H$。

## 一　全初等切点

**定理。** 有 $\mathfrak A_k\prec\mathfrak A$。

给定参数为有限组 $X$ 的成员及小于 $k$ 的序数，凡在 $\mathfrak A$ 中唯一定义出的序数 $\beta$ 皆小于 $k$。因为两张图保持整个结构，在参数上作用相同，故 $u(\beta)=v(\beta)$。由 31 的逐点分歧，必有 $\beta<k$。

若一个存在公式在 $\mathfrak A$ 为真，且量词要求一个序数见证，可取最小序数见证。它由原参数定义，故已在 $k$ 以下。若要求一个 $X$ 见证，它已经在较小的论域内。按公式归纳即得全初等性。这里没有在 $X$ 上全局挑选最小见证。

## 二　每个可定义的真性质都由同一张测度反射

任取一个公式 $\varphi$，和第一节允许的参数 $\vec a$，有

$$
     \mathfrak A\models\varphi(k,\vec a)
        \quad\Longleftrightarrow\quad
        \{\beta<k:\mathfrak A\models\varphi(\beta,\vec a)\}\in D_*.
     \tag{1}
$$

右边等价于 $\mathfrak A\models\varphi(k,v(\vec a))$，因 $k<v(k)$。用 $v(\vec a)=u(\vec a)$ 和 $u(k)=k$，即得 (1)。此等价并未要求 $u,v$ 逐点固定 $\vec a$。

另外，$D_*$ 包含 $W'$ 中每个 $k$ 上的闭无界集。若 $C$ 是这样的集合，则 $v[C]=u[C]$ 在 $k$ 中无界，而 $v(C)$ 在 $\ell$ 中闭。故 $k\in v(C)$。这与 [旧稿 106 第三节](../../2026-12-25/Rank-Berkeley-Mahlo.md) 是同一项论证。

## 三　可任取内部闭无界集作检验

在选两图前，任取 $B\subset K$ 属于 $W'$ 的闭无界集，把它也列在 $P$ 中。由第一节，对每个 $\alpha<k$，$B$ 在 $\alpha$ 之后的首项仍小于 $k$。从而 $k\in B$。

因此以下性质在 $W'$ 内成立。对每个 $P$，满足下列条件的 $k<K$ 构成平稳集。

1. $k$ 是大于 $d$ 的正则基数，且 $\mathfrak A_k\prec\mathfrak A$。
2. 有一个可数完备的超滤 $D$ 在 $k$ 上，包含全部闭无界集，且对每个公式和每组上述参数满足 (1)。

若还指定 $\xi<d$，可改要求该超滤对长度不超过 $\xi$ 的交封闭。因为 [31](31-two-external-actions.md) 可使 $v$ 的临界点大于 $\xi$。这些断言都能在 $W'$ 用集合满足关系表述。所需 $D=D_*$ 已经在 $H$ 中，无需两张原图在 $W'$ 中。

## 四　上界

对低参数的限制不能简单删去。以 $\pi_k$ 编码 $k$ 的全体子集时，$\pi_k$ 的下标 $k$ 已超出允许范围。(1) 中的参数若允许 $k$ 自己，取 $\varphi(\beta,k)$ 为 $\beta=k$，左边为真而右边的集合为空。这里也未能从 (1) 推出 $k$ 完备性或通常的正规性。
