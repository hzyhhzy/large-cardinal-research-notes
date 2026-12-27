# 93　用一个变宽乘积代替整个超滤比较秩

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

本文给出[单个 proto-Berkeley 反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)第 3 节的短替代。这里在 ZF 中，后面再说明需要多少幂集。无需超滤求和的传递性、良基关系的秩归纳或全部小超滤组成的集合。

## 一　乘积

写 $\Theta(Y)$ 为不能成为 $Y$ 子集的函数像的最小序数。递归定义

$$
P_i=\prod_{\xi<i}\theta_\xi,\qquad
\theta_i=\Theta(P_i).
$$

因此 $\theta_i\ge 2$，任何 $P_i$ 子集上预良序的长度都严格小于 $\theta_i$。假设 $k$ 是对此递归封闭的极限高度，即 $i<k$ 时 $\theta_i<k$。对 $k$ 上超滤 $D$，当逐点模 $D$ 的序

$$
[f]_D<[g]_D\ \Longleftrightarrow\ \{\xi<k:f(\xi)<g(\xi)\}\in D
$$

在 $P_k/D$ 上为良序时，记其序型为 $R(D)$。

## 二　严格移动

设 $r:V_L\to V_L$ 初等，固定 $k$，并且 $L$ 足够高使乘积、商和序型都在 $V_L$ 内正确计算。于是 $r(\theta\upharpoonright k)=\theta\upharpoonright k$ 且 $R(r(D))=r(R(D))$。

**引理。** 若 $r(D)\ne D$，则 $R(D)<R(r(D))$。

令 $S=\{i<k:r(i)>i\}$，则 $S\in r(D)$，否则对每个 $A\subseteq k$ 有 $r(A)$ 与 $A$ 在其补集上一致，得 $A\in D\iff r(A)\in r(D)\iff A\in r(D)$。

对每个 $i\in S$ 取实际的序数集

$$
B_i=\{r(g)(i):g\in P_i\},\qquad \ell(i)=\operatorname{otp}(B_i).
$$

$i<r(i)$ 保证可求值。$P_i$ 满射到 $B_i$，故 $\ell(i)<\theta_i$。给 $f\in P_k$ 定义

$$
F_f(i)=\operatorname{otp}\big(B_i\cap r(f)(i)\big).
$$

因为 $r(f)(i)=r(f\upharpoonright i)(i)\in B_i$，故 $F_f(i)<\ell(i)$。在 $i\notin S$ 时统一把 $F_f(i),\ell(i)$ 置零。因此 $F_f,\ell\in P_k$。

对 $i\in S$ 有

$$
F_f(i)<F_g(i)\quad\Longleftrightarrow\quad
i\in r(\{\xi<k:f(\xi)<g(\xi)\}).
$$

相等也一样。这就使 $[f]_D\mapsto [F_f]_{r(D)}$ 成为保序单射，且所有像都严格低于 $[\ell]_{r(D)}$。证毕。

这一证明只使用 $r$ 在有界输入上的求值，没有选择商代表。

## 三　代回原证明

在原文第 2 节选取 $h$ 时，把封闭高度的闭无界类与递归 $i\mapsto\theta_i$ 的极限封闭点类相交。从任意起点交替提高两种界，做 $\omega$ 步取上确界即可。因而原来的失败高度递归可以不变。取 $h<k=d(h)<L=e(h)$ 后，$k$ 也对这项递归封闭。具体而言，截到 $h$ 的序列及全部所需的预良序、满射、乘积计算都只用 $h$ 上加有限层的集合。将断言沿 $d$ 搬运即可。$V_L$ 里 $\theta\upharpoonright k$ 是唯一的递归解。有关商的序型也全都小于 $L$，因为 $P_k$ 本身秩在 $k+\omega$ 以下，$L$ 在原证明的意义下封闭。

对 $\beta<L$，$D_\beta=\{A\subseteq h:\beta\in e(A)\}$。$P_h/D_\beta$ 的良序性由 $[f]\mapsto e(f)(\beta)$ 给出，故 $P_k/d(D_\beta)$ 良序。把原来的递归换成

$$
\beta_0=k,\qquad \beta_{n+1}=R(d(D_{\beta_n})).
$$

后续原封不动。$r=e(t)$ 固定每个 $\beta_n$，所以上面引理迫使其固定每个 $d(D_{\beta_n})$。由此它既固定又移动同一个最小临界点。

## 四　对去掉幂集的意义

这一统计量只要存在各个序数的幂集，且每个这样的幂集都有 $\Theta$ 界即可定义。因为 $P_i$ 的元素都是从 $i$ 到某个固定序数的函数，可以用一个序数的子集编码。$\Theta(P_i)$ 只要有上界就能用分离求得。第二节甚至不要求全体超滤或全体预良序是集合。不过把**整个**反证搬过去，仍要处理外图能否作用到临界点测试所需的对象。单凭这篇引理还不能说较弱的理论已排除 Berkeley。
